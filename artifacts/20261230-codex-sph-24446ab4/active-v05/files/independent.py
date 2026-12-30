"""Standalone implementation. No constructor code or floating solutions are imported."""
from fractions import Fraction as F
from collections import Counter
import itertools as it
import json, hashlib
from pathlib import Path
import numpy as np
import scipy.sparse as sp

if not __debug__:
    raise SystemExit("Assertions must be enabled")
zero = ((0,0,0),)

def compatible(a,b):
    return all(i<=j<=i+1 for i,j in zip(a,b)) or all(j<=i<=j+1 for i,j in zip(a,b))

def neighbors(x):
    # A Kuhn simplex is a clique in the comparable unit-step graph.
    if len(x)>1:
        yield from it.combinations(x,len(x)-1)
    if len(x)<4:
        for t in it.product((-1,0,1),repeat=3):
            p=tuple(a+b for a,b in zip(x[0],t))
            if p not in x and all(compatible(p,y) for y in x):
                yield tuple(sorted((*x,p)))

def ball(r):
    order={zero:0}
    queue=[zero]
    for x in queue:
        if order[x]<r:
            for y in sorted(neighbors(x)):
                if y not in order:
                    order[y]=order[x]+1
                    queue.append(y)
    # BFS order also gives an unambiguous first predecessor.
    X=queue
    n=len(X)
    idn={x:i for i,x in enumerate(X)}
    E=[(i,idn[y]) for i,x in enumerate(X) if len(x)>1
       for y in it.combinations(x,len(x)-1) if y in idn]
    return X,E,[order[x] for x in X]

def setup():
    X,E,d=ball(4)
    b=d.index(4)
    assert (b,len(X),len(E))==(235,585,1232)
    A=[(i,j) for i,j in E if max(i,j)<b]
    assert len(A)==390
    U={}
    for i,j in A:
        k=X[i].index(next(iter(set(X[i])-set(X[j]))))
        a,c=37,0
        if j==0:
            residue=sum(sum(z) for z in X[i])%4
            if residue%2: a,c=-12,35*(2-residue)
        U[i,j]=(a*(-1)**k,c*(-1)**k)
    assert sum(s!=0 for r,s in U.values())==8
    potential=F(0)
    diamonds=Counter()
    for i,x in enumerate(X[:b]):
        if len(x)!=3 or zero[0] not in x:continue
        paths=[]
        for k,y in enumerate(X[:b]):
            if (i,k) in U and (k,0) in U:
                r,s=U[i,k];a,c=U[k,0]
                paths.append((r*a-s*c,r*c+s*a))
        (x1,y1),(x2,y2)=paths
        term=1+F(x1*x2+y1*y2,37**4)
        diamonds[str(term)]+=1;potential+=term/100
    assert diamonds=={'49/37':24,'2450/1369':12}
    def apply(u):
        # Realification, int arithmetic. Compute 37 h, not the shifted operator.
        out=[0]*(2*b)
        for (i,j),(a,c) in U.items():
            out[i]+=c*u[b+j]-a*u[j]
            out[b+i]-=a*u[b+j]+c*u[j]
            out[j]-=a*u[i]+c*u[b+i]
            out[b+j]+=c*u[i]-a*u[b+i]
        return out
    x=[1]+[0]*(2*b-1)
    for _ in range(50):
        x=[185*t-s for t,s in zip(x,apply(x))]
    mass=[a*a+c*c for a,c in zip(x[:b],x[b:])]
    T=F(2*sum(a*c for a,c in zip(x,apply(x))),37*sum(mass))
    return X,E,mass,potential,T

def network(X,E,b,k,scale=10**8):
    n,m=len(X),len(E)
    inc=sp.csr_matrix((np.tile([1,-1],m),(np.repeat(np.arange(m),2),np.ravel(E))),shape=(m,n),dtype=np.int64)
    L=(inc.T@inc).tocsr()
    adj=sp.diags(L.diagonal(),dtype=np.int64)-L
    deg=L.diagonal()[:,None]
    # One column per source; correct each gradient with the unique tree current.
    source=np.eye(n,b,dtype=np.int64)*scale
    source[0]-=scale
    z=np.zeros_like(source)
    for _ in range(k):
        assert np.max(np.abs(z))<10**12
        z=(source+deg*z+adj@z)//(2*deg)
    f=inc@z
    err=source-inc.T@f
    assert np.max(np.abs(err))<10**12 and n<1000
    for i in range(n-1,0,-1):
        p=min(adj.getrow(i).indices)
        assert p<i
        e=E.index((i,p)) if (i,p) in E else E.index((p,i))
        f[e]+=int(inc[e,i])*err[i]
        err[p]+=err[i]
    assert np.max(np.abs(f))<10**12
    assert np.array_equal(inc.T@f,source)
    return f,scale

def variance(FS,w):
    f,scale=FS
    q=sum(w)
    # Pairwise resistance upper bound via weighted projection off constant source.
    s=0
    for fe in f.tolist():
        h=sum(a*v for a,v in zip(fe,w))
        s+=sum(v*a*(a*q-h) for a,v in zip(fe,w))
    return F(s,(scale*q)**2)

def run():
    X,E,w,M,T=setup()
    before=json.loads(Path(__file__).with_name('parent-rationals.json').read_text())
    v=variance(network(X,E,len(w),110),w)
    replay=dict(T=T,M=M,flow_upper=v,active_upper=M+T+v)
    assert {k:str(x) for k,x in replay.items()}==before
    # Extended current proposal, same field and matter. No convergence assumption.
    w2=variance(network(X,E,len(w),700),w)
    upper=M+T+w2
    print(json.dumps(dict(matched=list(replay),sites=[len(w),len(X)],covers=[390,len(E)],
                         iterations=[110,700],first=float(M+T+v),second=float(upper),
                         second_exact=str(upper),norm_numerator=str(sum(w))),indent=2))
if __name__=='__main__':run()

