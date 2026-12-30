"""Small periodic incidence stress test. No finite Green function substituted."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from itertools import combinations,permutations,product
import json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.linalg import norm

def mesh(N):
    # Period N >= 3 preserves the signed coordinate step of each link.
    cells=[set() for _ in range(4)]
    for a,order in product(product(range(N),repeat=3),permutations(range(3))):
        t=tuple(tuple((v+int(j in order[:k]))%N for j,v in enumerate(a)) for k in range(4))
        for k in range(4):
            cells[k].update(combinations(t,k+1))
    ids=[{x:i for i,x in enumerate(sorted(grade))} for grade in cells]
    C=[]
    for k in range(1,4):
        rows=[];cols=[];vals=[]
        for x,j in ids[k].items():
            for i in range(k+1):
                rows.append(ids[k-1][x[:i]+x[i+1:]])
                cols.append(j);vals.append((-1)**i)
        C.append(coo_matrix((np.array(vals,float),(rows,cols)),shape=(len(ids[k-1]),len(ids[k]))).tocsr())
    assert [len(g) for g in cells]==[a*N**3 for a in (1,7,12,6)]
    assert all((c@d).nnz==0 for c,d in zip(C,C[1:]))
    return C

def run():
    rng=np.random.default_rng(34105)
    S=mesh(3);n=[s.shape[0] for s in S]+[S[-1].shape[1]]
    A,B,C=map(abs,S)
    W=abs(A@B)*.5
    assert sum(c.nnz for c in S)==74*27
    accum=[]
    for k in range(96):
        sigma=[0.,0.0001,0.1,1.,3.][k%5]
        ops=[s.astype(complex) for s in S]
        for c in ops:c.data*=np.exp(1j*sigma*rng.normal(size=c.nnz))
        a,b,c=ops
        v,f=[rng.normal(size=i)+1j*rng.normal(size=i) for i in [n[0],n[2]]]
        if k%3==0:v*=0;v[0]=1
        if k%4==0:f*=0;f[0]=1
        if k%7==0:v[:]=1;f[:]=1
        scale=np.sqrt(norm(v)**2+norm(f)**2);v/=scale;f/=scale
        p,q=abs(v)**2,abs(f)**2
        # Independent evaluation of the two signed variational tests via Dirichlet energy.
        def energy(r,s,t,u):
            return sum(float((l*l)@(op@np.ones(len(h)))+(h*h)@(op.T@np.ones(len(l)))-2*l@(op@h))
                       for op,l,h in zip([A,B,C],[r,s,t],[s,t,u]))
        r=2*p/15;s=A.T@r/2;t=B.T@s/3;u=C.T@t/4
        Iv=2*(p@r+q@t)-energy(r,s,t,u)
        r=0*p;t=2*q/5;s=(B@t)/(2+B@np.ones(len(t)));u=C.T@t/4
        If=2*q@t-energy(r,s,t,u)
        x1=norm((a@b).data);x2=norm((b@c).data)
        V=(A@A.T);V.setdiag(0)
        cross=p@(W@q)
        sq=(7/8)**.5*np.sqrt(max(0,p@(V@p)))+2*np.sqrt(cross)
        L=norm(a.conj().T@v+b@f)**2+norm(c.conj().T@f)**2
        P=(abs(b@f)**2)@((B@C)@(abs(c.conj().T@f)**2))/2
        err=[sq*sq-26415*Iv/272,P/81-283*If/9,
             L-20*norm(v)**2-18*norm(f)**2-x1*sq-x2*np.sqrt(P)/9,
             L-20-np.hypot(x1,x2)*np.sqrt(129*max(Iv,If,0))]
        assert max(err)<1.e-10
        accum.append(err)
    print(json.dumps(dict(tests=len(accum),seed=34105,counts=n,scope='repeated periodic samples, not independent trials',
                          max_signed_excess=np.max(accum,axis=0).tolist()),indent=2))
if __name__=='__main__': run()

