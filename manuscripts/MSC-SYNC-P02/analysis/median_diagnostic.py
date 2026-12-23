"""Exact finite-calibration illustration; not the planned device benchmark."""
from fractions import Fraction as F
from math import comb
from itertools import product
import csv
from pathlib import Path
def mass(n,k,p):
    return comb(n,k)*p**k*(1-p)**(n-k)
def mae(p,high):
    return 60*(1-p if high else p)
def evaluate(n,train,test):
    risk=[F(0),F(0)]; total=F(0)
    for k,j in product(range(n+1), repeat=2):
        prob=mass(n,k,train[0])*mass(n,j,train[1])
        total+=prob
        pooled=k+j>n  # lower median for even pooled sample
        risk[0]+=prob*sum(mae(p,pooled) for p in test)/2
        risk[1]+=prob*(mae(test[0], k>n//2)+mae(test[1],j>n//2))/2
    assert total==1
    return risk
def main():
    out=Path(__file__).with_name("median_diagnostic.csv")
    pairs=[(F(1,5),F(4,5)),(F(2,5),F(3,5)),(F(1,2),F(1,2))]
    rows=[]
    for n,train,test in product((3,9,21),pairs,pairs+[tuple(reversed(pairs[0]))]):
        pooled,strata=evaluate(n,train,test)
        rows.append([n,*train,*test,float(pooled),float(strata),float(strata-pooled)])
    assert len(rows)==36
    assert evaluate(3,pairs[2],pairs[2])==[F(30),F(30)]
    assert evaluate(21,pairs[0],pairs[0])[1]<evaluate(21,pairs[0],pairs[0])[0]
    assert evaluate(21,pairs[0],tuple(reversed(pairs[0])))[1]>evaluate(21,pairs[0],tuple(reversed(pairs[0])))[0]
    with out.open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['n_per_stratum','train_p0','train_p1','test_p0','test_p1','pooled_mae_ms','stratified_mae_ms','difference_ms']);w.writerows(rows)
if __name__=='__main__':main()
