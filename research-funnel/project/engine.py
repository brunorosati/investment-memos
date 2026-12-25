"""Annual inputs are immutable, grouped by issuer and never rounded before comparison."""
import csv, hashlib, json, re
from datetime import date
from urllib.parse import urlsplit
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INPUTS = ['data/issuers.csv','data/facts.csv','data/source_register.csv','policy/public_pms_v1.json']
MODE = 'deterministic-real-data'
DEBT = ['short','long','lease_s','lease_l']
PARTS = {'direct':['sales','op'], 'before_da':['sales','expense','da'], 'expenses':['sales','expense','finance']}
METRICS = set(DEBT + 'sales op expense da finance owner equity cfo adj control exception combined_s combined_l taxpaid loans'.split())

def require(test, why):
    if not test:
        raise ValueError(why)

def unique(pairs):
    out = {}
    for k,v in pairs:
        require(k not in out, 'duplicate key '+str(k))
        out[k] = v
    return out

def strict(text):
    def bad(x):
        raise ValueError('invalid number '+x)
    obj = json.loads(text, object_pairs_hook=unique, parse_constant=bad, parse_float=bad)
    require(type(obj) is dict, 'object required')
    return obj

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def decimal(raw):
    require(type(raw) is str and re.fullmatch(r'(?:-?\d{1,18}(?:\.\d{1,6})?|\(\d{1,18}(?:\.\d{1,6})?\))',raw),'invalid money')
    return D('-'+raw[1:-1] if raw.startswith('(') else raw)

def rupees(raw, unit):
    scales={'INR':1,'INR lakh':100000,'INR million':1000000,'INR crore':10000000}
    require(unit in scales,'unsupported conversion')
    with localcontext() as ctx:
        ctx.prec=40
        return decimal(raw)*scales[unit]

def read_csv(p):
    with p.open(encoding='utf-8',newline='') as handle:
        reader=csv.DictReader(handle,strict=True)
        require(len(set(reader.fieldnames))==len(reader.fieldnames),'duplicate header')
        rows=list(reader)
        require(rows and all(None not in r and None not in r.values() for r in rows),'bad csv')
        return rows

def active(doc,cutoff):
    day=doc['available']
    return (doc['status']=='opened' and doc['role'] in ('issuer','identity')
            and bool(day) and date(2025,3,31)<=date.fromisoformat(day)<=date.fromisoformat(cutoff[:10]))

def load(root=ROOT):
    locked=strict((root/'approved.json').read_text())
    require(set(locked)==set(INPUTS),'missing manifest')
    for name in INPUTS:
        require(digest(root/name)==locked[name],'unreviewed input '+name)
    p=strict((root/INPUTS[-1]).read_text())
    issuers,rows,docs=[read_csv(root/f) for f in INPUTS[:3]]
    validate(issuers,rows,docs,p)
    return issuers,rows,docs,p

def validate(issuers,rows,docs,p):
    require(p['mode']==MODE and p['version']=='1.0','unsupported mode/version')
    date.fromisoformat(p['cutoff'][:10])
    company=unique((x['id'],x) for x in issuers)
    documents=unique((d['id'],d) for d in docs)
    unique((x['isin'],x) for x in issuers)
    unique((r['fact_id'],r) for r in rows)
    unique((d['url'],d) for d in docs)
    for d in docs:
        url=urlsplit(d['url'])
        if d['publisher']=='Green Portfolio':
            require(url.hostname in ('greenportfolio.co','admin.greenportfolio.co'),'publisher mismatch')
        if d['role']=='identity':
            require(url.hostname=='nsearchives.nseindia.com','wrong venue')
        require(d['url'].startswith('https://') and d['locator'].strip(),'bad source')
    for i,x in company.items():
        require(re.fullmatch('INE[A-Z0-9]{9}',x['isin']) and x['method'] in [*PARTS,'bank'],'bad identity')
        for k in ('identity','statement'):
            d=documents.get(x[k])
            require(d and d['publisher']==i and active(d,p['cutoff']),'unavailable issuer source')
        require(x['identity']=='N_'+i and documents[x['identity']]['role']=='identity','wrong listing')
    for r in rows:
        i,fy,m=r['issuer'],r['fy'],r['metric']
        d=documents.get(r['source'])
        require(i in company and d and d['publisher']==i and d['role'] in ('issuer','undated'),'wrong issuer or document')
        require(m in METRICS and fy in ('2023','2024','2025') and r['fact_id']==f'{i}.{fy}.{m}','fact mismatch')
        require(r['locator'].strip() and r['label'].strip() and r['state'] in ('reported','derived','unverified'),'incomplete evidence')
        if m in ('short','long','lease_s','lease_l') and r['state']!='unverified':
            require(decimal(r['raw'])>=0,'negative debt')
        if r['state']!='unverified':
            require(active(d,p['cutoff']),'late, unavailable or undated source')
        if m=='control':
            require(r['raw'] in ('PRIVATE','STATE','UNKNOWN') and r['unit']=='category' and r['scope']=='issuer','bad control')
        else:
            require(r['scope']=='consolidated' and r['unit']==company[i]['unit'] and r['unit'] in ('INR million','INR crore','USD million'),'mixed scope/unit')
            decimal(r['raw'])
    for x in issuers:
        vals={r['metric']:decimal(r['raw']) for r in rows if r['issuer']==x['id'] and r['fy']=='2025' and r['state']!='unverified' and r['metric']!='control'}
        for a,b,c in [('combined_s','short','lease_s'),('combined_l','long','lease_l')]:
            if a in vals:
                require(b in vals and c in vals and vals[b]+vals[c]==vals[a],'inconsistent debt bridge')
    return True

def display(q, scale=100, places=2):
    if q is None:
        return None
    with localcontext() as ctx:
        ctx.prec=46
        return f'{D(q.numerator)*scale/D(q.denominator):.{places}f}'

def margin(v,method,y):
    vals=[v.get((y,k)) for k in PARTS[method]]
    if None in vals or vals[0]<=0:
        return None
    rev,cost,*extra=vals
    if method=='direct':
        return cost/rev
    if cost<0 or extra[0]<0 or (method=='expenses' and extra[0]>cost):
        return None
    return (rev-cost+extra[0]*(1 if method=='expenses' else -1))/rev

def classify(states):
    if 'FAIL' in states:
        return 'REJECT'
    return 'ADVANCE' if states and all(s=='PASS' for s in states) else 'HOLD_REVIEW'

def screen(x,values,p,scenario='base'):
    """Values keyed by (year, metric). Missing data never imply zero."""
    require(scenario in ('base','no_leases','ten_bp','three_year','adjusted'),'unknown scenario')
    i=x['id']
    if x['method']=='bank':
        return dict(issuer=i,outcome='OUT_OF_SCOPE',reason='Banking',other='',rules=[],previous=None,earlier=None)
    v=values
    def now(m):
        return v.get((2025,m))
    def ids(metrics,year=2025):
        return [f'{i}.{year}.{m}' for m in metrics]
    e,b,pat=now('equity'),v.get((2024,'equity')),now('owner')
    debts=DEBT[:2] if scenario=='no_leases' else DEBT
    debt=[now(k) for k in debts]
    leverage=None
    if e and e>0 and all(n is not None and n>=0 for n in debt):
        leverage=sum(debt)/e
    roe=2*pat/(e+b) if pat is not None and e and b and min(e,b)>0 else None
    op,prev,older=[margin(v,x['method'],y) for y in (2025,2024,2023)]
    parts=PARTS[x['method']]
    oldparts=parts
    if scenario=='adjusted' and v.get((2024,'adj')) is not None:
        prev=margin({**v,(2024,'op'):v[2024,'adj']},'direct',2024)
        oldparts=['sales','adj']
    change=op-prev if op is not None and prev is not None else None
    trendids=ids(parts)+ids(oldparts,2024)
    if scenario=='three_year':
        trendids+=ids(parts,2023)
        change=min(change,prev-older) if change is not None and older is not None else None
    cash=now('cfo')/pat if pat and pat>0 and now('cfo') is not None else None
    checks=[(leverage,ids(debts+['equity'])),(roe,ids(['owner','equity'])+ids(['equity'],2024)),
            (op,ids(parts)),(change,trendids),(now('control'),ids(['control'])),(cash,ids(['cfo','owner']))]
    rules=[]
    for (name,cmp,t,formula,source),(q,refs) in zip(p['rules'],checks,strict=True):
        if name=='Trend' and scenario=='ten_bp':
            t='0.001'
        if q is None or q=='UNKNOWN':
            status='REVIEW'
        elif name=='Control':
            status='PASS' if q==t else 'FAIL'
        else:
            ok={'<=':q<=F(t),'>=':q>=F(t),'>':q>F(t)}[cmp]
            status='PASS' if ok else ('REVIEW' if name=='Cash' else 'FAIL')
        unit={'Cash':'x','DE':'x','Control':'class','Trend':'pp'}.get(name,'%')
        shown=q if name=='Control' else display(q,1 if unit=='x' else 100,4 if unit=='x' else 2)
        rules.append(dict(issuer=i,rule=name,status=status,value=shown,unit=unit,exact=str(q) if q is not None else None,
                          threshold=cmp+' '+t,formula=formula,policy_source=source,refs=refs))
    failures=[r['rule'] for s in ('FAIL','REVIEW') for r in rules if r['status']==s]
    return dict(issuer=i,outcome=classify([r['status'] for r in rules]),reason=failures[0] if failures else 'Diligence',
                other=', '.join(failures[1:]),rules=rules,previous=display(prev),earlier=display(older))

def evaluate(inputs,scenario='base'):
    issuers,rows,docs,p=inputs
    validate(*inputs)
    result=[]
    for x in issuers:
        v={(int(r['fy']),r['metric']):r['raw'] if r['metric']=='control' else F(decimal(r['raw']))
           for r in rows if r['issuer']==x['id'] and r['state']!='unverified'}
        result.append(screen(x,v,p,scenario))
    return result
