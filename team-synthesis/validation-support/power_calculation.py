from functools import lru_cache
from math import comb
from pathlib import Path
import json

@lru_cache(maxsize=None)
def fisher_p(N, ng, a, b):
    m = a+b
    low=max(0,m-(N-ng))
    high=min(ng,m)
    denominator=comb(N,m)
    observed=comb(ng,a)*comb(N-ng,b)/denominator
    return min(1.0,sum(comb(ng,x)*comb(N-ng,m-x)/denominator for x in range(low,high+1) if comb(ng,x)*comb(N-ng,m-x)/denominator <= observed*(1+1e-12)))

rows=[]
for N,ng,p0,p1 in [(100,10,.8,.95),(100,20,.8,.95),(100,20,.5,.8),(200,40,.5,.8)]:
    alpha_results={.05:0.,.0125:0.}
    for a in range(ng+1):
        pa=comb(ng,a)*p1**a*(1-p1)**(ng-a)
        for b in range(N-ng+1):
            probability=pa*comb(N-ng,b)*p0**b*(1-p0)**(N-ng-b)
            p=fisher_p(N,ng,a,b)
            for alpha in alpha_results:
                if p<alpha:alpha_results[alpha]+=probability
    delta=100*((ng*p1)/(ng*p1+(N-ng)*p0)-ng/N)
    rows.append({'N':N,'ng':ng,'p_fn_rest':p0,'p_fn_group':p1,'expected_delta_pp':delta,'power_unadjusted':alpha_results[.05],'power_bonferroni_four':alpha_results[.0125]})
Path(__file__).with_name('power-assumptions.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
print(json.dumps(rows))
