"""Arithmetic from second source reads, no imports from calculation engine.
Run from project root. Numerical agreement does not constitute independent human review.
"""
import sqlite3
from pathlib import Path
from math import isclose
from fractions import Fraction

db=sqlite3.connect((Path(__file__).parent/'results/7ef3a0071254409c/research.sqlite').resolve().as_uri()+'?mode=ro',uri=True)
def check(company,rule,want,where):
    exact=db.execute('select exact from rule_results where issuer=? and rule=?',(company,rule)).fetchone()[0]
    assert isclose(float(Fraction(exact)),want,rel_tol=1e-11,abs_tol=1e-12),(company,rule,want,exact)
    print(company,rule,format(want,'.8f'),where,'OK')

check('WIPRO','DE',(97863+63954+22193+8025)/828309,'W PDF 392-393')
check('WIPRO','ROE',131354/((828309+749883)/2),'W PDF 392 and 394')
check('WIPRO','Margin',(273082-64378-57465+32)/890884,'W PDF 394 operating bridge')
check('HCLTECH','Margin',(117055-96279+644)/117055,'H pp.329-330')
check('HCLTECH','Trend',(117055-96279+644)/117055-(109913-90441+553)/109913,'H pp.329-330')
check('HCLTECH','DE',(70+2221+1347+2638)/69655,'H pp.327-328')
check('ASIANPAINT','Margin',(6578.82-572.61-1026.34)/(33626.82+170.54+108.26),'A PDF 6 EBITDA less other income and D&A')
check('ASIANPAINT','ROE',3667.23/((19399.81+18728.3)/2),'A PDF 5-6')
check('TATASTEEL','DE',(73384.52+21416.53)/91169.63,'SX and SF F151')
check('TATASTEEL','Margin',(218542.51-211006.34+7340.95)/218542.51,'SF F152')
check('TCS','Trend',7348/30179-7043/29080,'T annual reported')
assert db.execute("select trend_pp from sensitivity where scenario='1.0+adjusted' and issuer='TCS'").fetchone()[0]==f'{100*(7348/30179-7158/29080):.2f}'
print('TCS adjusted trend OK')
check('BAJAJ-AUTO','Cash',-1405.57/7324.73,'BC consolidated operating activities and B')
assert db.execute("select count(*) from rule_results where issuer='HDFCBANK'").fetchone()[0]==0
assert db.execute("select count(*) from rule_results where issuer='MARUTI' and rule='DE' and status='REVIEW'").fetchone()[0]==1
print('Bank exclusion and Maruti unresolved debt OK')
db.close()
