"""New exact incidence computation using only the v0.10 chart/state constructor.
Run python3 -B jet_probe.py PATH_TO_VERIFIED_EXTRACTED_CC10 > jets.json.
The v0.10 source is an explicit dependency, not an independent geometry.
"""
import sys, json
from pathlib import Path
from math import comb
from functools import lru_cache
if not __debug__: raise SystemExit("Enable assertions")
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
import model as m

@lru_cache(None)
def oriented(site):
    # One index per simplex. Gather both signs from each deletion,
    # with no source calls to skew_step, step, or junction.jet.
    grades=m.cells(site)
    basis=[tuple(k) for grade in grades for k in sorted(grade)]
    idx={k:i for i,k in enumerate(basis)}
    assert len(basis)==len(idx)==2644
    links=[(idx[k[:a]+k[a+1:]],j,(-1)**a)
         for j,k in enumerate(basis) if len(k)>1 for a in range(len(k))]
    return idx,links,[i for i,k in enumerate(basis) if len(k)==2]

def compute(site,state,order=6):
    ix,links,edges=oriented(site)
    assert set(state)<=set(ix)
    u=[0]*len(ix)
    for k,v in state.items():
        assert int(v)==v
        u[ix[k]]=int(v)
    assert sum(x*x for x in u)==287
    vec=[]
    for j in range(order+1):
        vec.append([u[i] for i in edges])
        nxt=[0]*len(ix)
        for a,b,w in links:
            nxt[a]+=w*u[b]
            nxt[b]-=w*u[a]
        assert sum(x*y for x,y in zip(u,nxt))==0
        u=nxt
    return [sum(comb(n,k)*sum(a*b for a,b in zip(vec[k],vec[n-k]))
        for k in range(n+1)) for n in range(order+1)]

src=m.arrivals(m.D,m.sixstate(),(1,1))[0]
out={'incoming':compute(m.A,src),'branches':[]}
for i,b in enumerate(m.six):
    for p,q in m.SIG:
        x,y=m.arrivals(b,m.sixstate(),(p,q))
        assert x==src
        out['branches'].append(dict(site=list(b),pair='DFG'[i%3],
            rule=m.tag((p,q)),z=[p,-p,0][i%3],derivatives=compute(b,y)))
print(json.dumps(out,indent=2))
