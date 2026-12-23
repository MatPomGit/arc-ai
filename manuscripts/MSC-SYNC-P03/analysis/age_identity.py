"""Exact analytical examples for T01, not a simulator or HRI benchmark."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path

def enumerate_permitted(a,b,k):
    pi=a/(a+b)
    counts=[F(0),F(0)]
    for tail in product((0,1), repeat=k):
        p=pi
        x=1
        for y in tail:
            p*=((1-a,a),(b,1-b))[x][y]
            x=y
        counts[x]+=p
    return tuple(counts)

def formula(a,b,k):
    pi=a/(a+b)
    false=pi*(1-pi)*(1-(1-a-b)**k)
    return false, pi-false

def main():
    rows=[]; checks=0
    for a,b in [(F(1,20),F(1,20)),(F(1,10),F(3,10)),(F(3,10),F(1,10)),(F(1,2),F(1,2)),(F(3,4),F(3,4)),(F(1,10),F(1,10))]:
        for weights in [(F(1,5),)*5,(F(1,10),F(1,10),F(1,5),F(1,5),F(2,5))]:
            prior=None
            for h in range(5):
                r=c=F(0)
                for k,w in enumerate(weights):
                    actual=enumerate_permitted(a,b,k)
                    assert actual==formula(a,b,k)
                    checks+=1
                    if k<=h:
                        r+=w*actual[0]; c+=w*actual[1]
                if prior is not None:
                    assert r>=prior[0] and c>=prior[1]
                prior=(r,c)
                rows.append(dict(a=str(a),b=str(b),age_weights=list(map(str,weights)),bound=h,false_permit=str(r),correct_permit=str(c)))
    result=dict(kind="exact analytical examples only",rows=rows,identity_checks=checks)
    path=Path(__file__).resolve().parents[1]/"results/age_identity.json"
    path.write_text(json.dumps(result,indent=2)+"\n")
    print(f"{len(rows)} cases; {checks} exact identities PASS")
if __name__=="__main__":
    main()
