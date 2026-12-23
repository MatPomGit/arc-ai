"""Exact local example, not a held-out trajectory benchmark."""
from fractions import Fraction as F
import itertools
import json

def calculate():
    rows = []
    counts = {"hold_better": 0, "tie": 0, "hold_worse": 0}
    for e, s, h in itertools.product(map(F, ["-.2","-.1","0",".1",".2"]), [-1,1], map(F, [".05",".1",".2"])):
        assert 0 <= F(".6")+e-s*h <= 1
        d = abs(e) - abs(e-s*h)
        sign = (d>0)-(d<0)
        condition = 2*e*s-h
        assert sign == (condition>0)-(condition<0)
        counts[["tie","hold_worse","hold_better"][sign]] += 1
        rows.append({"e":str(e),"s":s,"h":str(h),"d":str(d)})
    return {"scope":"exact illustrative grid; no confirmatory benchmark","cases":len(rows),"counts":counts,"rows":rows}

if __name__ == "__main__":
    print(json.dumps(calculate(),indent=2))
