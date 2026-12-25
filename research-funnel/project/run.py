"""Build one self-contained deterministic run. No network, credentials or paid adapters."""
import argparse, csv, json, sqlite3, sys, hashlib, tempfile, time, platform, shutil
from datetime import datetime, timezone
from pathlib import Path
from engine import ROOT, MODE, require, load, evaluate, digest, strict, decimal
from notes import NOTES
from report import render

FILES=['approved.json','engine.py','evaluation.py','run.py','notes.py','report.py','queries.sql']
NUMERIC={'fy','rank','stage','n','passed','failed','unresolved','missing_slots','de_x','roe_pct','margin_pct','prior_pct','trend_pp','cash_x','amount'}
def clean(v):
    if isinstance(v,str) and v.lstrip().startswith(('=','+','-','@')):
        return "'"+v
    return v

def markdown(v):
    return str(v).replace('|',r'\|').replace('\n',' ')

def export(folder,name,records):
    if not records:
        return
    with (folder/(name+'.csv')).open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(records[0].keys())
        for row in records:
            w.writerow([v if (k in NUMERIC or (k=='value' and row.get('unit')!='class')) and v is not None and decimal(str(v)).is_finite() else clean(v) for k,v in row.items()])

def sql_rows(db,sql):
    cur=db.execute(sql)
    return [dict(zip([c[0] for c in cur.description],r)) for r in cur.fetchall()]

def add(db,name,rows,constraints,columns=None):
    names=list(rows[0]) if rows else columns
    cols=','.join('"'+k+'" '+('INTEGER' if k in ('rank','stage','fy') else 'TEXT') for k in names)
    db.execute(f'CREATE TABLE {name} ({cols},{constraints}) STRICT')
    db.executemany(f'INSERT INTO {name} VALUES ('+','.join('?' for _ in names)+')',[[r[k] for k in names] for r in rows])

def summ(r):
    v={q['rule']:q['value'] for q in r['rules']}
    return dict(issuer=r['issuer'],outcome=r['outcome'],reason=r['reason'],other=r['other'],
                de_x=v.get('DE'),roe_pct=v.get('ROE'),margin_pct=v.get('Margin'),prior_pct=r['previous'],
                trend_pp=v.get('Trend'),cash_x=v.get('Cash'))

def assemble(inputs,run):
    issuers,rows,docs,p=inputs
    results=evaluate(inputs)
    tables={'evaluation_runs':[run],'documents':docs,'issuers':issuers,
            'facts':[dict(r,amount=str(decimal(r['raw'])) if r['metric']!='control' else None) for r in rows],
            'decisions':[summ(r) for r in results]}
    rules,links,gaps,events,queue,claims,changes=[],[],[],[],[],[],[]
    facts={r['fact_id']:r for r in rows}
    for x,r in zip(issuers,results,strict=True):
        i,out=x['id'],r['outcome']
        def event(n,value,why):
            events.append(dict(issuer=i,stage=n,outcome=value,reason=why))
        event(1,'OUT_OF_SCOPE' if not r['rules'] else 'ELIGIBLE',x['identity'])
        if r['rules']:
            event(2,out,r['reason'])
        if out=='ADVANCE':
            event(3,'BRIEF_PREPARED',i)
            event(4,'QUESTIONS_OPEN','No meeting')
            event(5,'AWAITING_ANALYST','No allocation')
        for q in r['rules']:
            rules.append({k:v for k,v in q.items() if k!='refs'})
            for ref in q['refs']:
                if ref in facts:
                    links.append(dict(issuer=i,rule=q['rule'],fact_id=ref))
                if ref not in facts or facts[ref]['state']=='unverified':
                    gaps.append(dict(issuer=i,rule=q['rule'],metric=ref.split('.')[-1],slot=ref))
        title,thesis,contra,asks,trigger,cite=NOTES[i]
        refs=' '.join(n for n in facts if n.startswith(i+'.')) or x['identity']
        for polarity,body in [('hypothesis',thesis),('challenge',contra)]:
            claims.append(dict(issuer=i,polarity=polarity,note=body,locator=cite,case_refs=refs))
        for rank,ask in enumerate(asks.split('|'),1):
            kind={'ADVANCE':'diligence','REJECT':'diagnostic only','HOLD_REVIEW':'resolve evidence','OUT_OF_SCOPE':'specialist'}[out]
            queue.append(dict(issuer=i,rank=rank,purpose=kind,request=ask,trigger=r['reason'],source=cite,
                              risk=contra,next_action=trigger,owner='Sector analyst',status='OPEN'))
    for variant in ('no_leases','ten_bp','three_year','adjusted'):
        for r,s in zip(results,evaluate(inputs,variant),strict=True):
            if not r['rules']:
                continue
            b=summ(s)
            changes.append(dict(scenario='1.0+'+variant,issuer=s['issuer'],base=r['outcome'],alternative=s['outcome'],
                                trend_pp=b['trend_pp'],de_x=b['de_x'],reason=s['reason'],prior_pct=b['prior_pct'],
                                trend_state=s['rules'][3]['status'],de_state=s['rules'][0]['status']))
    tables.update(rule_results=rules,evidence=links,gaps=gaps,stage_events=events,review_queue=queue,
                  evidence_claims=claims,sensitivity=changes)
    return results,tables

def persist(folder,tables):
    fk='FOREIGN KEY(issuer) REFERENCES issuers(id)'
    constraints={
      'evaluation_runs':'PRIMARY KEY(run_id)',
      'documents':'PRIMARY KEY(id)',
      'issuers':'PRIMARY KEY(id), UNIQUE(isin), FOREIGN KEY(identity) REFERENCES documents(id), FOREIGN KEY(statement) REFERENCES documents(id)',
      'facts':'PRIMARY KEY(fact_id), UNIQUE(issuer,fy,metric), UNIQUE(issuer,fact_id), FOREIGN KEY(source) REFERENCES documents(id),'+fk,
      'decisions':"PRIMARY KEY(issuer), CHECK(outcome IN ('ADVANCE','REJECT','HOLD_REVIEW','OUT_OF_SCOPE')),"+fk,
      'rule_results':"PRIMARY KEY(issuer,rule), CHECK(status IN ('PASS','FAIL','REVIEW')),"+fk,
      'evidence':'PRIMARY KEY(issuer,rule,fact_id), FOREIGN KEY(issuer,fact_id) REFERENCES facts(issuer,fact_id), FOREIGN KEY(issuer,rule) REFERENCES rule_results(issuer,rule)',
      'gaps':'PRIMARY KEY(issuer,rule,slot), FOREIGN KEY(issuer,rule) REFERENCES rule_results(issuer,rule)',
      'stage_events':'PRIMARY KEY(issuer,stage),'+fk,
      'review_queue':'PRIMARY KEY(issuer,rank),'+fk,
      'evidence_claims':'PRIMARY KEY(issuer,polarity),'+fk,
      'sensitivity':'PRIMARY KEY(scenario,issuer),'+fk}
    db=sqlite3.connect(folder/'research.sqlite')
    try:
        db.execute('PRAGMA foreign_keys=ON')
        db.execute('BEGIN')
        for name,rows in tables.items():
            add(db,name,rows,constraints[name])
        db.execute('CREATE VIEW derived_metrics AS SELECT issuer,rule,exact,value,unit,formula FROM rule_results')
        query={}
        for part in (ROOT/'queries.sql').read_text().split('-- ')[1:]:
            name,sql=part.strip().split('\n',1)
            query[name]=sql_rows(db,sql)
        require(not query['contradictions'] and not query['duplicated_identities'],'broken invariants')
        require(len(tables['issuers'])==sum(row['n'] for row in query['outcome_counts']),'rollup')
        require(not db.execute('pragma foreign_key_check').fetchall(),'broken references')
        require(db.execute('pragma integrity_check').fetchone()[0]=='ok','database integrity')
        db.commit()
    finally:
        db.close()
    for name,records in tables.items():
        export(folder,name,records)
    (folder/'reconciliation.json').write_text(json.dumps(query,indent=2),encoding='utf8')
    return query

def verify(folder,signature):
    m=strict((folder/'manifest.json').read_text(encoding='utf8'))
    require(m['run']==signature and m['result']=='complete','wrong run')
    require(set(m['outputs'])=={f.name for f in folder.iterdir()}-{'manifest.json'},'output inventory')
    require({'research.sqlite','decisions.csv','facts.csv','Research_Funnel.html','reconciliation.json','stage_events.csv',
             'evidence.csv','documents.csv','issuers.csv','evaluation_runs.csv','rule_results.csv','gaps.csv','sensitivity.csv',
             'review_queue.csv','evidence_claims.csv'}==set(m['outputs']),'incomplete manifest')
    for name,h in m['outputs'].items():
        require(digest(folder/name)==h,'corrupt output '+name)
    return m

def build(parent):
    start=time.perf_counter()
    inputs=load()
    sig=dict(mode=MODE,cutoff=inputs[3]['cutoff'],policy='1.0',schema='1',model=None,prompt=None,
             code={f:digest(ROOT/f) for f in FILES},data=strict((ROOT/'approved.json').read_text()))
    rid=hashlib.sha256(json.dumps(sig,sort_keys=True).encode()).hexdigest()[:16]
    path=parent/rid
    if path.exists():
        require(verify(path,sig)['id']==rid,'wrong identifier')
        return path
    parent.mkdir(parents=True,exist_ok=True)
    tmp=Path(tempfile.mkdtemp(dir=parent,prefix='.build-'))
    try:
        run=dict(run_id=rid,mode=MODE,cutoff=sig['cutoff'],version=sig['policy'])
        results,tables=assemble(inputs,run)
        query=persist(tmp,tables)
        (tmp/'Research_Funnel.html').write_text(render(inputs,results,tables,query,rid),encoding='utf8',newline='\n')
        meta=dict(run=sig,id=rid,created_utc=datetime.now(timezone.utc).isoformat(),python=platform.python_version(),
                  sqlite=sqlite3.sqlite_version,elapsed_us=round(1000000*(time.perf_counter()-start)),result='complete',
                  outputs={p.name:digest(p) for p in sorted(tmp.iterdir())})
        (tmp/'manifest.json').write_text(json.dumps(meta,indent=2),encoding='utf8')
        verify(tmp,sig)
        tmp.rename(path)
    finally:
        if tmp.exists():
            shutil.rmtree(tmp)
    return path

def main():
    parser=argparse.ArgumentParser(description=__doc__,allow_abbrev=False)
    parser.add_argument('--inspect',metavar='SYMBOL')
    parser.add_argument('--validate',action='store_true')
    opt=parser.parse_args()
    if opt.validate:
        load()
        print('Locked inputs valid')
        return
    path=build(ROOT/'results')
    db=sqlite3.connect(path/'research.sqlite')
    try:
        if opt.inspect:
            symbol=opt.inspect.upper()
            require(db.execute('SELECT 1 FROM issuers WHERE id=?',(symbol,)).fetchone(),'no such symbol')
            for table in ('decisions','rule_results','facts','gaps'):
                rows=db.execute('SELECT * FROM '+table+' WHERE issuer=?',(symbol,)).fetchall()
                for row in rows:
                    print(table,*row)
        else:
            for s,n in db.execute('SELECT outcome,count(*) FROM decisions GROUP BY outcome'):
                print(s,n)
            print(path/'Research_Funnel.html')
    finally:
        db.close()
if __name__=='__main__':
    main()
