"""SPH active localization v0.4. Integer replay. No external files or packages."""
if not __debug__:raise RuntimeError("Use normal Python; assertions must be enabled.")
from collections import defaultdict,Counter
from fractions import Fraction as F
from itertools import combinations,permutations,product
import json

def faces(a):
    return [a[:j]+a[j+1:] for j in range(len(a))]
def geometry():
    cells=set()
    for z in product(range(-2,2),repeat=3):
        for p in permutations(range(3)):
            a=[z]
            for j in p:
                a.append(tuple(t+int(j==k) for k,t in enumerate(a[-1])))
            for m in range(1,5):
                cells.update(combinations(a,m))
    nbr=defaultdict(set)
    for a in cells:
        if len(a)>1:
            for b in faces(a):
                nbr[a].add(b);nbr[b].add(a)
    root=((0,0,0),)
    ball={root}
    for _ in range(3):
        ball |= set.union(*(nbr[x] for x in ball))
    return root,nbr,sorted(ball)

def kind(a):
    if len(a)==2:return 2 if sum(a[-1])-sum(a[0])==2 else 1
    return 0 if len(a)==1 else len(a)
def current_bound(X,w,steps=110,scale=10**8):
    """Route exactly scale units to the origin for each source.
    Iteration ONLY proposes potentials. A rooted tree fixes every residual."""
    root,nbr,B=geometry()
    cells=[root]+sorted((set.union(*(nbr[x] for x in B))|set(B))-{root})
    ix={x:i for i,x in enumerate(cells)}
    nb=[sorted(ix[y] for y in nbr[x] if y in ix) for x in cells]
    edges=[(i,j) for i,v in enumerate(nb) for j in v if i<j]
    N=len(cells);E=len(edges)
    assert (N,E)==(585,1232)
    parent={0:None};order=[0]
    for i in order:
        for j in nb[i]:
            if j not in parent:
                parent[j]=i;order.append(j)
    assert len(order)==N
    idx={e:k for k,e in enumerate(edges)}
    pooled=[0]*E;q=sum(w);cost=0
    for x,m in zip(X,w):
        s=ix[x]
        if s==0:continue
        b=[0]*N;b[0]=-scale;b[s]=scale
        z=[0]*N
        for _ in range(steps):
            z=[(z[i]*len(v)+b[i]+sum(map(z.__getitem__,v)))//(2*len(v))
               for i,v in enumerate(nb)]
        f=[z[i]-z[j] for i,j in edges]
        r=b.copy()
        for (i,j),y in zip(edges,f):
            r[i]-=y;r[j]+=y
        for i in order[:0:-1]:
            j=parent[i];r[j]+=r[i]
            if i<j:f[idx[i,j]]+=r[i]
            else:f[idx[j,i]]-=r[i]
        div=[0]*N
        for k,((i,j),y) in enumerate(zip(edges,f)):
            div[i]+=y;div[j]-=y;pooled[k]+=m*y
        assert div==b
        cost+=m*sum(y*y for y in f)
    return F(q*cost-sum(y*y for y in pooled),scale**2*q*q)


def calc(n=50,return_p=False):
    root,nbr,X=geometry()
    ix={x:i for i,x in enumerate(X)}
    def phase(a,b):
        if b==root:
            z=sum(a[0])+sum(a[1])
            if z%4 in (1,3):return (-12,35 if z%4==1 else -35)
        return 37,0
    links=[]
    for a in X:
        if len(a)>1:
            for j,b in enumerate(faces(a)):
                if b in ix:
                    r,s=phase(a,b);h=(-1)**j
                    assert r*r+s*s==37**2
                    links.append((ix[a],ix[b],h*r,h*s))
    costs=[]
    for a in X:
        if len(a)==3 and root[0] in a:
            (r,s),(v,w)=[phase(b,root) for b in faces(a) if root[0] in b]
            costs.append(1-F(r*v+s*w,37**2))
    assert len(nbr[root])==14 and len(costs)==36
    assert sum(s!=0 for i,j,r,s in links)==8
    M=sum(costs)/100
    def hop(u):
        t=[[0,0] for _ in X]
        for i,j,r,s in links:
            x,y=u[j];a,b=u[i]
            t[i][0]+=r*x-s*y;t[i][1]+=s*x+r*y
            t[j][0]+=r*a+s*b;t[j][1]+=r*b-s*a
        return t
    u=[(int(x==root),0) for x in X]
    for _ in range(n):
        u=[(185*x+r,185*y+s) for (x,y),(r,s) in zip(u,hop(u))]
    weights=[x*x+y*y for x,y in u];q=sum(weights)
    if return_p:return X,weights
    T=F(-2*sum(x*r+y*s for (x,y),(r,s) in zip(u,hop(u))),37*q)
    g=[117986,196531,245682,301692,376753]
    D=F(sum(g[kind(x)]*w for x,w in zip(X,weights)),10**6*q)
    # For p=|u|^2/q use z=p/14 and the global maximum degree.
    I=F(sum(w*w for w in weights),14*q*q)
    R=current_bound(X,weights)
    assert M+T+R < F(-9006258,10**6) < -9
    assert M+T+D-I < F(-89786,10**4)
    return dict(current_sites=585,current_links=1232,current_iterations=110,flow_scale=10**8,
        flow_upper=R,active_upper=M+T+R,sites=len(X),links=len(links),types=sorted(Counter(map(kind,X)).items()),
        powers=n,diamonds=sorted(Counter(map(str,costs)).items()),
        M=M,T=T,D_upper=D,I_lower=I,without_attraction=M+T+D,table_upper=M+T+D-I)
if __name__=="__main__":
    a=calc()
    print(json.dumps({k:dict(fraction=str(v),approx=round(float(v),12)) if isinstance(v,F) else v
                      for k,v in a.items()},indent=2))

