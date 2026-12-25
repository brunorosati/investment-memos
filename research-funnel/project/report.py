from html import escape
from notes import NOTES
from collections import Counter
import re

def h(v):
    return escape(str(v)) if v is not None else '&mdash;'

CSS="""
*{box-sizing:border-box}body{margin:0;background:#f6f5f1;color:#192d43;font:15px/1.5 'Segoe UI',Arial,sans-serif;font-variant-numeric:tabular-nums}
main,header,footer{max-width:1230px;margin:auto;padding:0 32px}
nav,section,.top,.bar,.metrics,.group,.ref{display:flex;align-items:center;justify-content:space-between;gap:14px}
nav{border-bottom:1px solid #bcc5c7;height:65px}nav b{font-size:18px;letter-spacing:-.5px}
mark{background:#184f57;color:#fff;padding:4px 8px;margin-right:7px}
small,.tag,th,button,.ref,.eyebrow{font-size:11px;font-weight:650;letter-spacing:1.1px;text-transform:uppercase}
.eyebrow{color:#246669}small{color:#5b6977}
h1,h2,h3,p{margin:0}h1,h2{font-family:Georgia,serif;font-weight:400;letter-spacing:-1.2px}h1{font-size:clamp(32px,3.5vw,49px);line-height:1.13;margin:7px 0 10px}h2{font-size:30px;line-height:1.2}
p{color:#405367;max-width:730px}a{color:#12636a;text-underline-offset:3px}a:hover{color:#923620}
.top{padding:28px 0 22px}.top>div:first-child{max-width:620px}
.metrics{gap:0;min-width:42%;align-self:stretch}.metrics div{padding:0 16px;flex:1;border-left:1px solid #c8d0d2}
.metrics b{display:block;font:40px Georgia,serif}.metrics span{display:block;font-size:13px;line-height:1.3}
.ref{flex-wrap:wrap;justify-content:flex-start;border-block:1px solid #ccd2d3;padding:11px 0;letter-spacing:.6px;color:#526373}
.ref b{color:#1b3446}.ref a:last-child{margin-left:auto}
.bar{padding:24px 0 12px}.bar h2{font-size:26px}button{cursor:pointer;background:none;border:1px solid #a9b9be;border-radius:4px;color:#284355;padding:8px 12px;letter-spacing:.5px}
button[aria-pressed=true],button:hover{background:#19374d;color:white}button:focus-visible,a:focus-visible,summary:focus-visible{outline:3px solid #db8d23}
.group{gap:5px;flex-wrap:wrap}.scroll{overflow-x:auto;border:1px solid #d7dddd;background:white;border-radius:6px}table{width:100%;border-collapse:collapse;text-align:left;font-size:14px}td,th{padding:10px 13px;border-bottom:1px solid #e5e9e9;white-space:nowrap}th{background:#e8edec;color:#485d68;letter-spacing:.65px}td.num,th.num{text-align:right}
tr:last-child td{border-bottom:0}tbody tr:hover{background:#f1f8f7}.tag{padding:4px 8px;border-radius:3px;letter-spacing:.5px;display:inline-block;font-size:10px}.ADVANCE,.PASS{background:#d9efe8;color:#115343}.HOLD_REVIEW,.REVIEW{background:#fcf0cf;color:#764a05}.REJECT,.FAIL{background:#fae7df;color:#95392d}.OUT_OF_SCOPE{background:#e9edf2;color:#314255}
.sub,footer{font-size:13px;color:#566778}.sub{margin:10px 0 17px}.call{background:#17374a;color:#fff;padding:20px 25px;display:grid;grid-template-columns:1fr 1fr;gap:28px;border-radius:5px;margin:14px 0 20px}.call p,.call a{color:#f2f6f7}.call b{color:#9ce3d5;display:block;margin-bottom:4px}
details{border-bottom:1px solid #cbd4d5;padding:15px 0;scroll-margin-top:15px}summary{cursor:pointer;font-weight:600}summary span{margin-right:10px}summary:hover{color:#19746d}details[open]{background:#fff;padding:20px;border:1px solid #c9d2d3;border-radius:4px}
article{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin:15px 0}h3{font-size:16px;margin:12px 0 5px}ol{margin:5px 0;padding-left:21px}
td.wrap{white-space:normal;min-width:200px;max-width:430px}.wide td{font-size:13px}.wide{margin:10px 0}.wide a{font-weight:600}
footer{padding-top:24px;padding-bottom:36px} .num strong{color:#913d30}
@media(max-width:850px){main,header,footer{padding-left:16px;padding-right:16px}.top,.bar{align-items:flex-start;flex-direction:column}.metrics{margin-top:8px}.metrics div{padding:0 8px}.metrics b{font-size:32px}.metrics span{font-size:12px}.ref{gap:8px}.ref a:last-child{margin-left:0}.call,article{grid-template-columns:1fr}.call{gap:15px}nav small{max-width:44%;font-size:10px;text-align:right}nav b{font-size:15px}th,td{padding:9px}details[open]{padding:10px}.group{gap:4px}button{font-size:10px;padding:8px}.main td:first-child,.main th:first-child{position:sticky;left:0;background:white;max-width:150px;white-space:normal}h2{font-size:24px}}
@media print{body{background:white;font-size:11px}header,main,footer{padding:0}.group{display:none}td,th{font-size:9px!important;white-space:normal;padding:4px}td.wrap{min-width:0}.scroll{overflow:visible}article,.call{break-inside:avoid}details[open]{break-before:page}a{color:inherit}.call p,.call b,.call a{color:#132f3c}}
"""

def render(inputs,results,tables,query,rid):
    issuers,rows,docs,p=inputs
    dm={d['id']:d for d in docs}
    fm={r['fact_id']:r for r in rows}
    counts=Counter(r['outcome'] for r in results)
    titles={'ADVANCE':'Advance','HOLD_REVIEW':'Hold for review','REJECT':'Reject','OUT_OF_SCOPE':'Out of scope'}
    def tag(s):
        return f'<span class="tag {s}">{titles.get(s,s)}</span>'
    def link(s,label=None,page=None):
        url=dm[s]['url']+('#page='+str(page) if page else '')
        return f'<a target="_blank" rel="noopener noreferrer" href="{h(url)}">{h(label or s)}</a>'
    def num(v):
        return f'<td class="num">{h(v)}</td>'
    def table(head,body,cl='wide'):
        return f'<div class="scroll {cl}"><table><thead><tr>'+''.join('<th'+(' class="num"' if k.startswith('!') else '')+'>'+k.strip('!')+'</th>' for k in head.split('|'))+'</tr></thead><tbody>'+body+'</tbody></table></div>'
    def anchor(i,label):
        return f'<a href="#{i}">{h(label)}</a>'
    n=len(issuers)
    passed=counts['ADVANCE']
    complete=sum(all(q['status']!='REVIEW' for q in r['rules'][:4]) for r in results if r['rules'])
    eligible=sum(bool(r['rules']) for r in results)
    known=sum(r['state']!='unverified' for r in rows)
    dist=Counter(r['reason'] for r in results if r['outcome'] in ('REJECT','HOLD_REVIEW'))
    cards=''.join(f'<div><b>{counts[s]}</b><span>{t}</span></div>' for s,t in titles.items())
    buttons=''.join(f'<button aria-pressed="{str(s=="ALL").lower()}" data-filter="{s}">{t}</button>' for s,t in [('ALL',f'All {n}'),*titles.items()])
    body=cases=''
    for x,r,a in zip(issuers,results,tables['decisions']):
        i=x['id']
        title,hyp,contra,questions,follow,cite=NOTES[i]
        short='TCS' if i=='TCS' else x['name']
        body+=f'<tr data-state="{r["outcome"]}"><td><b>{anchor(i,short)}</b></td><td>{tag(r["outcome"])}</td>'
        body+=''.join(num(a[k]) for k in ('de_x','roe_pct','prior_pct','margin_pct','trend_pp','cash_x'))
        body+=f'<td>{h(r["reason"])}</td></tr>'
        audit=''
        for q in r['rules']:
            refs=', '.join(k.split('.',1)[1]+(' ?' if k not in fm or fm[k]['state']=='unverified' else '') for k in q['refs'])
            audit+=f'<tr><td>{q["rule"]}</td><td>{tag(q["status"])}</td><td> {h(q["value"])} {q["unit"] if q["value"] is not None else ""}</td><td>{h(q["threshold"].replace("PRIVATE","non-state majority"))}</td><td class="wrap">{h(q["formula"])}</td><td class="wrap">{h(refs)}</td></tr>'
        traces=''
        for f in rows:
            if f['issuer']!=i:
                continue
            doc=dm[f['source']]
            page=re.match(r'PDF (\d+)',f['locator'])
            traces+=f'<tr><td>{h(f["fy"])}.{f["metric"]}</td><td>{h(f["raw"])}</td><td>{h(f["label"])}</td><td>{f["state"]}</td><td>{link(doc["id"],page=page[1] if page else None)}</td><td>{h(doc["available"] or "Undated")}</td><td class="wrap">{h(f["locator"])}</td></tr>'
        cases+=f"""<details id="{i}"><summary>{tag(r['outcome'])} {h(short)} &nbsp; / &nbsp; {h(title)}</summary>
        <p class="sub">{link(x['identity'],i+' · '+x['isin'])} &nbsp; {h(x['sector'])} · {h(x['unit'])} · {link(x['statement'],'Issuer source')} · {h(cite)}</p>
        <h3>Next action</h3><p>{h(x['next_action'])}</p>
        <article><div><h3>Research question</h3><p>{h(hyp)}</p><h3>Counterevidence</h3><p>{h(contra)}</p></div>
        <div><h3>Open questions, in priority order</h3><ol>{''.join('<li>'+h(s)+'</li>' for s in questions.split('|'))}</ol><h3>Revisit when</h3><p>{h(follow)}</p></div></article>"""
        if audit:
            cases+=table('Rule|Status|Reading|Raw test|Definition|Inputs · ? unresolved',audit)
            cases+='<p class="sub">PRIVATE denotes the private-control proxy, including listed issuers. Raw tests use fractions. Trend is the change in percentage points. Each input below carries the issuer prefix shown above. Source dates mark availability bounds.</p>'
            cases+=table('Input|As entered|Line item|Evidence|Link|Available by|Locator',traces)
        cases+='<a href="#screen">Back to screen</a></details>'
    screen=table('Issuer|Screen|!D/E &times;|!ROE %|!FY24 %¹|!FY25 %¹|!Δ pp|!Cash &times;|First issue / next',body,'main')
    scenario=''.join(f'<tr><td>{h(s["scenario"])}</td><td>{anchor(s["issuer"],s["issuer"])}</td><td>{tag(s["base"])}</td><td>{tag(s["alternative"])}</td>{num(s["de_x"])}{num(s["prior_pct"])}{num(s["trend_pp"])}<td>{s["trend_state"]}</td></tr>' for s in tables['sensitivity'] if s['alternative']!=s['base'] or (s['scenario'].endswith('no_leases') and s['issuer']=='TATASTEEL'))
    register=''.join(f'<tr><td>{link(d["id"])}</td><td>{h(d["publisher"])}</td><td>{h(d["available"] or "Undated")}</td><td class="wrap">{h(d["title"])}</td><td class="wrap">{h(d["locator"])}</td><td class="wrap">{h(d["date_basis_or_conflict"])}</td></tr>' for d in docs)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Research Funnel · FY25</title><style>{CSS}</style></head>
    <body><header><nav><b><mark>RF</mark> Research Funnel</b><small>India &nbsp; / &nbsp; FY25 &nbsp; / &nbsp; Independent work sample</small></nav>
    <div class="top"><div><div class="eyebrow">As of 31 Dec 2025 IST · Consolidated annual results</div><h1>Which cases merit research?</h1>
    <p>{n} selected issuers · {eligible} screened · {complete}/{eligible} with all four numeric tests resolved.<br>Deterministic rules applied retrospectively. No model calls.</p></div>
    <div class="metrics">{cards}</div></div>
    <div class="ref">{link('PMS','Green Portfolio · public illustration')} <b>5,000+ listed &rarr; 400 screened &rarr; 120 researched &rarr; 40 meetings &rarr; 15 holdings</b>{link('D26','Aug 2026 deck · typically 17–25',7)}</div></header>
    <main><div class="bar" id="screen"><h2>Financial screen</h2><div class="group">{buttons}</div></div>{screen}
    <p class="sub">¹ Operating margins. D/E includes lease liabilities. ROE uses average owners’ equity. Cash = operating cash flow / owner profit. A dash marks an unresolved or inapplicable value. Select an issuer for its evidence.<br>
    Primary blockers &nbsp; {' · '.join(k+' '+str(v) for k,v in dist.items())} &nbsp; / &nbsp; {known} usable inputs · {len(rows)-known} quarantined · {len(tables['gaps'])} unresolved rule inputs.</p>
    <div class="call"><div><b>{anchor('HCLTECH','HCLTech')} &nbsp; / &nbsp; A narrow pass</b><p>Margin improved by 0.08 percentage points. A ten-basis-point hurdle would stop the file. The published principle leaves that choice open.</p></div>
    <div><b>{anchor('TCS','TCS')} &nbsp; / &nbsp; A different baseline</b><p>Excluding a legal settlement raises the prior margin from 24.22% to 24.61%. The apparent improvement reverses.</p></div></div>
    <h2>Research files</h2><p class="sub">The shortlist is entirely IT services. Screen results do not measure diversification or liquidity.<br>{passed} briefs eligible for diligence · {passed} question packs · {passed} awaiting an analyst. All other files are diagnostic. No meetings or allocations.</p>
    {cases}
    <details id="sensitivity"><summary>Policy sensitivity &nbsp; / &nbsp; Changed outcomes and the Tata Steel lease check</summary>
    <p>Each alternative changes one prototype assumption. Three-year trend shows the weaker of two annual changes. Ten bp requires more than 0.10 pp. Three-year requires two consecutive increases. Missing history leads to review unless another rule fails. Adjusted uses the issuer’s alternate base where available.</p>
    {table('Variant|Issuer|Base|Alternative|!D/E ×|!Prior %|!Trend pp|Trend test',scenario)}</details>
    <details id="policy"><summary>Policy 1.0 &nbsp; / &nbsp; Published principles and assumptions</summary><article><p>{link('GP','Green Portfolio')} describes debt/equity up to 1×, ROE above 15%, operating margin of at least 15% and improving, and a preference against public enterprises. The published 15 holdings illustrate selectivity. The {link('D26','pitchbook',7)} gives a typical range.</p>
    <p>This prototype includes leases, uses average owners’ equity for ROE, compares annual operating margins and requires evidence of private control plus positive operating cash relative to earnings. A hard failure takes priority over missing evidence. Downcycle resilience, incremental returns, governance, valuation and management access remain open for humans.</p></article></details>
    <details id="sources"><summary>Source register &nbsp; / &nbsp; {len(docs)} records</summary>{table('ID|Publisher|Date / bound|Source|Locator|Date basis or caveat',register)}</details></main>
    <footer>Bruno Fajardo Rosati · Research Funnel · Run {rid} · Public sources reviewed 23 Dec 2026.<br>Independent work sample; based solely on public information; not an investment recommendation or reconstruction of proprietary internal systems.</footer>
    <script>
    const buttons=document.querySelectorAll('button[data-filter]');
    buttons.forEach(b=>b.onclick=()=>{{buttons.forEach(t=>t.setAttribute('aria-pressed',String(t===b)));document.querySelectorAll('tr[data-state]').forEach(t=>t.hidden=b.dataset.filter!=='ALL'&&b.dataset.filter!==t.dataset.state)}});
    function show(){{let d=document.getElementById(location.hash.slice(1));if(d&&d.tagName==='DETAILS'){{d.open=true;d.scrollIntoView()}}}}
    window.addEventListener('hashchange',show);window.addEventListener('load',show);
    document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',()=>{{const d=document.getElementById(a.hash.slice(1));if(d&&d.tagName==='DETAILS')d.open=true}}));
    </script></body></html>"""
