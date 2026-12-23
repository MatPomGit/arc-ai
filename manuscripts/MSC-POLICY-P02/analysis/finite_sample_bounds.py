"""Finite discrete diagnostic; no empirical data or protocol activation."""
import csv
import math
from fractions import Fraction as F
from pathlib import Path

def binom(n,p):
    return [math.comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]

def exact_distribution(n,e,r,q1,q0):
    # Fixed target action, behavior match e. Within matches, observe success
    # with probability r*q1 and failure with (1-r)*q0.
    p1=float(r*q1); p0=float((1-r)*q0)
    # Condition on matching action count K, then successful observed count J,
    # then observed failure count Z among K-J.
    alpha=.05
    eps=math.sqrt(math.log(2/alpha)/(2*n))/float(e)
    lo=float(r*q1); hi=float(1-(1-r)*q0)
    prob=cover=whole=raw=width=0.0
    for k,pk in enumerate(binom(n,float(e))):
        for j,pj in enumerate(binom(k,p1)):
            for z,pz in enumerate(binom(k-j,p0/(1-p1))):
                mass=pk*pj*pz
                lower=j/(n*float(e)); upper=(k-z)/(n*float(e))
                a=max(0,min(1,lower-eps)); b=max(0,min(1,upper+eps))
                prob+=mass
                cover+=mass*(a-1e-12<=float(r)<=b+1e-12)
                whole+=mass*(a-1e-12<=lo and hi<=b+1e-12)
                raw+=mass*(lower-1e-12<=float(r)<=upper+1e-12)
                width+=mass*(b-a)
    assert abs(prob-1)<1e-10
    assert cover+1e-10>=whole>=.95-1e-10
    return dict(n=n,logging_match=str(e),reward=str(r),q_success=str(q1),q_failure=str(q0),
                lower=lo,upper=hi,population_width=hi-lo,
                observed_mean=float(r*q1/(r*q1+(1-r)*q0)),
                radius=eps,total_mass=prob,coverage_value=cover,
                coverage_region=whole,coverage_raw_value=raw,mean_interval_width=width)

def main():
    rows=[]
    for n in (20,80):
        for e in (F(1,4),F(1,2),F(1)):
            for q1,q0 in ((F(1,2),F(1,2)),(F(4,5),F(1,5)),(F(1,5),F(4,5))):
                rows.append(exact_distribution(n,e,F(1,2),q1,q0))
    path=Path(__file__).resolve().parents[1]/'results'/'finite_sample_bounds.csv'
    with path.open('w',newline='') as fp:
        w=csv.DictWriter(fp,fieldnames=rows[0]);w.writeheader()
        w.writerows(rows)
    print(f'{len(rows)}/18 probability and coverage checks passed')
if __name__=='__main__': main()
