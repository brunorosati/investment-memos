"""Offline challenge helpers. There is no model or network adapter."""
from engine import strict,require,unique

def claim(text,known):
    obj=strict(text)
    require(set(obj)=={'action','evidence'} and obj['action'] in ('cite','abstain'),'schema')
    if obj['action']=='abstain':
        require(obj['evidence']==[],'invalid abstention')
        return 'REVIEW'
    e=obj['evidence']
    require(type(e) is dict and all(type(v) is str for v in e.values()),'bad claim')
    require('fact_id' in e and known.get(e['fact_id'])==e and e.get('state') in ('reported','derived'),'unsupported')
    return 'EXACT_COPY'

def grid(rows,expected):
    require(len(expected)==len(set(expected)) and len(expected)>=2,'bad grid')
    m=unique(rows)
    require(set(m)<=set(expected),'unexpected slot')
    if set(m)!=set(expected) or any(v not in ('PASS','FAIL') for v in m.values()):
        return 'incomplete'
    return 'same' if len(set(m.values()))==1 else 'different'

def rates(pairs):
    require(all(a in 'ARH' and b in 'ARH' and len(a)==len(b)==1 for a,b in pairs),'labels')
    def rate(n,d):
        return n,d,n/d if d else None
    return (rate(sum(a!='A' and b=='A' for a,b in pairs),sum(a!='A' for a,b in pairs)),
            rate(sum(a=='A' and b=='R' for a,b in pairs),sum(a=='A' for a,b in pairs)))

def kappa(a,b):
    require(len(a)==len(b)>0 and set(a+b)<=set('ARH'),'bad pairs')
    n=len(a)
    match=sum(x==y for x,y in zip(a,b))
    expected=sum(a.count(c)*b.count(c) for c in 'ARH')
    return match/n,(match*n-expected)/(n*n-expected) if expected!=n*n else None

def split(dev,hold):
    require(dev and hold and not set(dev)&set(hold),'issuer overlap')
    return True

def simulate(events,cap=3):
    require(type(cap) is int and cap>0,'cap')
    log=[]
    for e in events[:cap]:
        require(e in ('auth','timeout','rate','server','format','success','refusal'),'event')
        log.append(dict(outcome=e,cost=None,attempt=len(log)+1))
        if e in ('auth','success','refusal') or (e=='format' and sum(t['outcome']=='format' for t in log)>=2):
            break
    return log
