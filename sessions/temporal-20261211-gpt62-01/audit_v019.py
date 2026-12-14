import numpy as np
import scipy.sparse as sp
from itertools import permutations, combinations
import json, math
from collections import Counter

def mesh(m):
    out=[]
    for x in range(m):
      for y in range(x+1):
       for z in range(y+1):
        for p in permutations(range(3)):
         a=np.array([x,y,z]); vs=[a.copy()]
         for i in p:
          a=a.copy(); a[i]+=1; vs.append(a)
         if all(w[0]>=w[1]>=w[2] for w in vs):
          out.append(tuple(tuple(int(4*q//m) for q in [m-w[0],w[0]-w[1],w[1]-w[2],w[2]]) for w in vs))
    return out

def build(tops):
    coords=sorted(set(v for t in tops for v in t)); ix={v:i for i,v in enumerate(coords)}
    ts=sorted(tuple(sorted(ix[v] for v in t)) for t in tops)
    s=sorted({q for t in ts for k in range(1,5) for q in combinations(t,k)},key=lambda q:(len(q),','.join(map(str,q))))
    si={q:i for i,q in enumerate(s)}; rr=[];cc=[];vv=[]
    for j,q in enumerate(s):
     if len(q)>1:
      for k in range(len(q)):rr.append(si[q[:k]+q[k+1:]]);cc.append(j);vv.append((-1)**k)
    D=sp.csr_matrix((vv,(rr,cc)),shape=(len(s),len(s))); A=D-D.T
    return coords,ts,s,A.tocsr()

c=build([tuple(tuple(4*int(i==j) for j in range(4)) for i in range(4))]); l1=build(mesh(2)); base=mesh(4)
child=min((tuple(l1[0][i] for i in t) for t in l1[1]),key=lambda a:';'.join(sorted(','.join(map(str,v)) for v in a)))
mid=lambda a,b:tuple((x+y)//2 for x,y in zip(a,b))
pairs=[(mid(child[0],child[1]),mid(child[2],child[3])),(mid(child[0],child[2]),mid(child[1],child[3])),(mid(child[0],child[3]),mid(child[1],child[2]))]
local=set(child)|set(v for p in pairs for v in p); removed=[t for t in base if set(t)<=local]; assert len(removed)==8
old=next(i for i,p in enumerate(pairs) if sum(set(p)<=set(t) for t in removed)==4); new=next(i for i in range(3) if i!=old); ring=[p for i,p in enumerate(pairs) if i!=new]
alt=[t for t in base if t not in removed]+[tuple([child[i]]+[mid(child[i],v) for j,v in enumerate(child) if j!=i]) for i in range(4)]+[pairs[new]+(x,y) for x in ring[0] for y in ring[1]]
assert old==1 and new==0

def direct(f,m):
    S=np.zeros((len(f[2]),15))
    for j,p in enumerate(c[2]):
     cols=[c[0][i].index(4) for i in p]
     for i,q in enumerate(f[2]):
      if len(q)==len(p) and all(all(not v or j in cols for j,v in enumerate(f[0][k])) for k in q):S[i,j]=round(np.linalg.det(np.array([f[0][k] for k in q])[:,cols])) # sign normalized below
     S[:,j]=np.sign(S[:,j])/m**((len(p)-1)/2)
    assert np.max(np.abs(S.T@S-np.eye(15)))<1e-12
    return S

def smap(f):
    lookup={v:{i:2} for i,v in enumerate(l1[0])}
    for e in l1[2]:
     if len(e)==2:lookup[mid(l1[0][e[0]],l1[0][e[1]])]={i:1 for i in e}
    T=np.zeros((len(f[2]),len(l1[2])))
    for j,p in enumerate(l1[2]):
     for i,q in enumerate(f[2]):
      if len(p)==len(q) and all(set(lookup[f[0][k]])<=set(p) for k in q):T[i,j]=np.sign(round(np.linalg.det([[lookup[f[0][k]].get(l,0) for l in p] for k in q])))/2**((len(p)-1)/2)
    assert np.max(np.abs(T.T@T-np.eye(T.shape[1])))<1e-12
    return T

def exp(A,X,t,N):
    Y=X.copy(); W=X.copy()
    for k in range(1,N+1):W=(t/k)*(A@W);Y+=W
    return Y

def bound(b,h,m):
    k=2*m+2;x=b*h
    return 2*x**k/math.factorial(k)/(1-x/(k+1)) if x<k+1 else None

seed=0x19c0ffee

def rng():
    global seed
    seed^=(seed<<13)&0xffffffff;seed^=seed>>17;seed^=(seed<<5)&0xffffffff;seed&=0xffffffff
    return seed/2**32
X=np.array([[2*rng()-1 for _ in range(15)] for j in range(16)]).T;X/=np.linalg.norm(X,axis=0)
times=np.arange(33)/32;depths=range(0,17,2);eps=1/4096

def one(f):
    A=f[3];T=direct(f,4);T1=direct(l1,2);T2=smap(f);assert np.max(np.abs(T2@T1-T))<1e-12
    row=int(np.max(np.asarray(abs(A@A).sum(axis=1))));b=math.ceil(math.sqrt(row));vertex=next(i for i,q in enumerate(c[2]) if len(q)==1 and c[0][q[0]][0]==4)
    l=l1[3]@T1[:,vertex];l-=T1@(T1.T@l);assert abs(l@l-1.5)<1e-12
    z=T2@l/math.sqrt(3);x=T[:,vertex]/math.sqrt(2);hidden=np.column_stack([x+z,x-z]);assert np.max(np.abs(np.sum(hidden**2,axis=0)-1))<1e-12
    full=[T.T@exp(A,T,t,64) for t in times];ref=max(np.linalg.norm(y-T.T@exp(A,T,t,48)) for t,y in zip(times,full));hiddenTruth=T.T@exp(A,hidden,.5,64)
    V=T.copy();last=T.copy();ranks=[15];runs=[]
    for m in range(17):
     if m:
      nexts=[]
      for w in (A@last).T:
       w=w.copy()
       for _ in range(2):w-=V@(V.T@w)
       n=np.linalg.norm(w)
       if n>1e-10:
        q=w/n;V=np.column_stack([V,q]);nexts.append(q)
      last=np.column_stack(nexts) if nexts else np.zeros((A.shape[0],0));ranks.append(V.shape[1])
     if m not in depths:continue
     B=V.T@(A@V);skew=float(np.max(np.abs(B+B.T)));B=(B-B.T)/2;P=V.T@T;r=V.shape[1]
     byH=[dict(h=h,cert=bound(b,h,m),maxFrob=0.,maxHeldOut=0.,maxSeed=0.) for h in [.25,.5,1.]];stock=0.;refine=0.
     for k,t in enumerate(times):
      Y=exp(B,P,t,64);pred=P.T@Y;E=pred-full[k];fr=float(np.linalg.norm(E));se=float(np.max(np.linalg.norm(E@X,axis=0)));stock=max(stock,float(np.max(np.abs(np.sum(Y*Y,axis=0)-1))));refine=max(refine,float(np.linalg.norm(pred-P.T@exp(B,P,t,48))))
      for h in byH:
       if t<=h['h']:
        h['maxFrob']=max(h['maxFrob'],fr);h['maxSeed']=max(h['maxSeed'],se)
        if k%2:h['maxHeldOut']=max(h['maxHeldOut'],fr)
     ph=V.T@hidden;he=np.linalg.norm(P.T@exp(B,ph,.5,64)-hiddenTruth,axis=0);hs=np.sum(ph**2,axis=0)
     wit=None
     for i in range(A.shape[0]):
      w=np.eye(1,A.shape[0],i).ravel()
      for _ in range(2):w-=V@(V.T@w)
      if np.linalg.norm(w)>1e-5:
       w/=np.linalg.norm(w);wit=dict(coarseInitial=float(np.linalg.norm(T.T@w)),reducedInitial=float(np.linalg.norm(V.T@w)),fullCoarseResponse=float(np.linalg.norm(T.T@exp(A,w,.5,64))));break
     runs.append(dict(m=m,r=r,memory=r-15,orth=float(np.max(np.abs(V.T@V-np.eye(r)))),skew=skew,maxStock=stock,refine=refine,byH=byH,hiddenErrors=he.tolist(),hiddenStock=hs.tolist(),orthWitness=wit,basisEntries=V.size,denseEntries=B.size,denseNonzero=int(np.count_nonzero(np.abs(B)>1e-12))))
    return dict(nb=dict(row=row,b=b),fullNonzero=A.nnz,fullRefine=float(ref),ranks=ranks,runs=runs,selected=[next((q['m'] for q in runs if next(h for h in q['byH'] if h['h']==t)['cert'] is not None and next(h for h in q['byH'] if h['h']==t)['cert']<=eps),None) for t in [.25,.5,1.]])

if __name__=='__main__':
    result=dict(epsilon=eps,seed='0x19c0ffee',child=child,oldDiag=old,newDiag=new,results=[one(build(base)),one(build(alt))]);print(json.dumps(result,indent=2))
