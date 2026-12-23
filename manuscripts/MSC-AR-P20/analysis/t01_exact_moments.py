from fractions import Fraction as F
import csv, sys
from itertools import product
def scenarios():
    for label,q in [('moderate', [[F(8,10),F(7,10)],[F(3,10),F(65,100)]]),('rare',[[F(8,100),F(12,100)],[F(3,100),F(15,100)]])]:
        truth=sum((row[1]-row[0] for row in q),F(0))/2
        for e in [F(1,2),F(1,5),F(1,20)]:
            for model,m in [('oracle',q),('constant',[[F(1,2)]*2]*2),('high',[[F(95,100)]*2]*2)]:
                moments=[[F(0),F(0)] for _ in range(3)]
                mass=F(0)
                for x,a,y in product(range(2),repeat=3):
                    g=e if a else 1-e
                    pr=g*(q[x][a] if y else 1-q[x][a])/2
                    w=F(1 if a else -1)/g
                    dm=m[x][1]-m[x][0]
                    vals=[dm,w*y,dm+w*(y-m[x][a])]
                    mass+=pr
                    for i,v in enumerate(vals):
                        moments[i][0]+=pr*v
                        moments[i][1]+=pr*v*v
                assert mass==1 and moments[1][0]==moments[2][0]==truth
                vi=moments[1][1]-truth**2
                vd=moments[2][1]-truth**2
                yield [label,str(e),model,str(truth),str(moments[0][0]-truth),str(vi),str(vd),round(float(vd/vi),6)]
if __name__=='__main__':
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow(['reward_profile','propensity','nuisance','true_contrast','dm_bias','ips_variance','dr_variance','dr_to_ips_variance_ratio'])
    w.writerows(scenarios())
