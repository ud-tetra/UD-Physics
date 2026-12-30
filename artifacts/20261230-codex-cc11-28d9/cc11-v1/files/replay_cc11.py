"""CC11 reproduction. Python >=3.11; run with path of the pinned CC10 directory."""
import contextlib, io, itertools, json, math, sys
from collections import Counter, deque
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
from hashlib import sha256

if not __debug__:
    raise SystemExit('Run with assertions enabled.')
root = Path(sys.argv[1]).resolve()
digest = lambda p: sha256(p.read_bytes()).hexdigest()
sums = root/'SHA256SUMS'
assert digest(sums) == 'fad8fcc197929aed68ba218ea9acc0f3b2708024be85aec1511453491fc51876'
expected = {}
for line in sums.read_text().splitlines():
    d, k = line.split()
    assert digest(root/k) == d
    expected[k] = d
assert not {p.name for p in root.glob('*.py')} - expected.keys()
sys.dont_write_bytecode = True
sys.path.insert(0,str(root))
import numpy as np
import scipy
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
import model as m
import race

def minus(x,y):
    return m.add(x,m.scale(-1,y))

def project(c):
    return {t:v for t,v in c.items() if t not in m.M}

def exact(x):
    assert int(x)==x
    return int(x)

def key(t):
    return ('D','F','G','PD','PF','PG')[m.six.index(t)]

@lru_cache(None)
def incidence(site):
    # Independent: rebuild signed deletion without parent's bd, adj or skew_step.
    K = sorted(m.basis(m.cells(site)))
    assert len(K)==2644
    rows = {v:{} for v in K}
    for s in K:
        if len(s)>1:
            for i in range(len(s)):
                f=s[:i]+s[i+1:]
                rows[f][s]=(-1)**i
                rows[s][f]=-(-1)**i
    assert max(map(len,rows.values()))<=13
    return rows

def L(t,x):
    return {s:u for s,row in incidence(t).items() if (u:=m.dot(row,x))}

def scan():
    # Columns outside keys of R and V are unchanged. Test all exceptional inputs.
    hist=Counter()
    for t in sorted(m.nb[m.A]):
        h=m.cap(m.A,t)
        for i,j in itertools.product(m.labs,repeat=2):
            U,R=m.charts(m.A,i,h)
            V,_=m.charts(t,j,h)
            W=[]
            for k in (set(R)|set(V)) & incidence(m.A).keys():
                v=m.unit(k)
                W.append(minus(v,m.sumcol(V,project(m.sumcol(R,v)))))
            flags=''.join('1' if any(m.dot(w,V[k]) for w in W) else '0' for k in m.M)
            hist[str(m.typ(m.A,t))+':'+flags]+=1
    assert sum(hist.values())==648 and hist['1:1000']+hist['2:1000']==96
    return dict(sorted(hist.items()))

def rank(rows,fields):
    score=lambda r:tuple(Q(r[f]) for f in fields)
    best=min(map(score,rows))
    return [r['id'] for r in rows if score(r)==best]

def enumerate_at(which,anchor,c):
    x=m.arrivals(anchor,c,m.SIG[0])[0]
    jets=[x,L(m.A,x)]
    jets.append(L(m.A,jets[-1]))
    assert jets[1]==m.step(m.A,x)
    la=m.label(m.site(m.A),x)
    eligible=[]; pairs=[]
    for t in sorted(m.nb[m.A]):
        cap=m.cap(m.A,t)
        U,R=m.charts(m.A,la,cap)
        z=m.sumcol(R,x)
        lb=m.label(m.site(t),z)
        if lb is None:
            continue
        V,T=m.charts(t,lb,cap)
        for s in m.SIG:
            J=lambda v:m.sumcol(V,m.twist(m.sumcol(R,v),s))
            y=J(x)
            if m.norm(x)!=m.norm(y):
                continue
            u=L(t,y)
            assert u==m.step(t,y)
            sx=2*m.dot(y,J(jets[1]))
            sy=-2*m.dot(x,m.sumcol(U,m.twist(m.sumcol(T,u),s)))
            if sx*sy==0:
                continue
            assert m.sumcol(U,m.twist(m.sumcol(T,y),s))==x
            d,v,a=[minus(r,J(r)) for r in jets]
            w=minus(x,m.sumcol(V,project(z)))
            lo,hi=[m.sumcol(V,{k:m.at(z,k) for k in ks}) for ks in (m.M[:2],m.M[2:])]
            assert m.dot(lo,hi)==0
            H=m.norm(d)
            assert H==m.norm(w)+m.norm(lo)+m.norm(hi)-2*s[0]*m.dot(w,lo)-2*s[1]*m.dot(w,hi)
            assert H==2*m.norm(x)-2*m.dot(x,y)
            # Cauchy equality would be needed for a great-circle initial jet.
            assert m.dot(jets[1],y)**2 < m.norm(jets[1])*(m.norm(y)-Q(m.dot(x,y)**2,m.norm(x)))
            rid=key(t)+':'+m.tag(s)
            eligible.append(dict(id=rid,site=t,cls=m.typ(m.A,t),signs=m.tag(s),
                stock=exact(m.norm(x)),H=exact(H),K=exact(m.norm(minus(jets[1],u))),
                H1=exact(2*m.dot(d,v)),H2=str(2*(m.norm(v)+m.dot(d,a))),
                sx=exact(sx),sy=exact(sy),edge=exact(2*m.dot(u,{k:q for k,q in y.items() if len(k)==2}))))
            pairs.append((which+':'+rid,t,x,m.integral(y)))
    assert len(eligible)==(24 if which=='six' else 4)
    return dict(rows=eligible,chord=rank(eligible,['H']),velocity=rank(eligible,['K']),
                both=rank(eligible,['H','K'])),pairs

def laws(tab,race0):
    rows=tab['six']['rows']
    results={}
    for s1,s2 in itertools.product(('++','+-','-+','--'),repeat=2):
        r=[z for z in rows if z['signs']==(s1,s2)[z['cls']-1]]
        assert len(r)==6
        triple=[]
        for j,t in enumerate(m.six[:3]):
            z=next(w for w in r if w['id'].split(':')[0]==key(t))
            assert z['sx']==race0['private_edges'][j]['slopes'][z['signs']][0]
            twin=next(w for w in r if w['id']=='P'+z['id'])
            assert all(twin[k]==v for k,v in z.items() if k not in ('id','site'))
            triple.append(z)
        a=[z['sx'] for z in triple]
        rates=[z['edge'] for z in triple]
        results[s1+'/'+s2]={'H_K':rank(r,['H','K']),'sigma':a,'rates':rates}
    return results

def probabilities(laws0):
    # Uniform solid angle in the three orthogonal paired directions; independent
    # numerical comparison via fixed seeded normals. Same directions for all laws.
    samples=262144
    dirs=np.abs(np.random.default_rng(110041).standard_normal((samples,3)))
    maxerr=0.
    for k,v in laws0.items():
        a=v['sigma']
        assert len(set(a))==3
        b=[math.prod(a)//s for s in a]
        C=math.sqrt(sum(t*t for t in a))
        p=[2/math.pi*math.atan(z/(s*C)) for z,s in zip(b,a)]
        assert abs(sum(p)-1)<1e-14
        cube=a.index(min(a))
        tally=np.bincount(np.argmax(dirs/a,axis=1),minlength=3)
        err=max(abs(tally/samples-p))
        maxerr=max(maxerr,float(err))
        v.update(sphere=p,cube='DFG'[cube],mean_sphere=sum(x*y for x,y in zip(p,v['rates'])),
                 mean_cube=v['rates'][cube],mean_labels=str(Q(sum(v['rates']),3)),normal_counts=tally.tolist())
    # Integrated guard over a normalized interval. Every slope at a six-site
    # contact exceeds 18-e; for all other possible zero tests use 4-e.
    d=Q(1,2**50)
    E=186*35*39*d
    e=26*186*35*224*d
    rho=(E+e*Q(1,9))/(18-e)
    other=E/(4-e)
    first=Q(2,78*2) # weaker than 2/(78 sqrt(3))
    assert first-rho>max(other,rho) and Q(1,9)+rho<1
    assert min(abs(Q(1,x)-Q(1,y)) for x,y in itertools.combinations(range(18,79),2))>2*rho
    bound=3*78*2*rho
    assert bound<Q(1,10**6)
    return dict(delta=str(d),endpoint=str(E),slope=str(e),radius=str(rho),
                other=str(other),TV_max=str(bound),samples=samples,seed=110041,
                largest_MC_error=maxerr,rules=laws0)

def sparse(rows,ix):
    p=[(ix[j],ix[k],v) for j,r in rows.items() for k,v in r.items()]
    a,b,c=zip(*p)
    return coo_matrix((np.array(c,float),(a,b)),shape=(len(ix),)*2).tocsr()

@lru_cache(None)
def graph(t):
    A,B=incidence(m.A),incidence(t)
    ix={k:i for i,k in enumerate(sorted(A.keys()|B.keys()))}
    X,Y=sparse(A,ix),sparse(B,ix)
    assert (X+X.T).nnz==(Y+Y.T).nnz==0
    # Tree on adjacent signed face flags (unoriented for scheduling).
    g=abs(X)+abs(Y)
    order=[0]; seen={0}; edges=[]
    for a in order:
        for b in sorted(g.indices[g.indptr[a]:g.indptr[a+1]].tolist()):
            if b not in seen:
                seen.add(b);order.append(b);edges.append((a,b))
    assert len(seen)==len(ix)
    return ix,X,Y,edges

def rot(v,i,j,a):
    s,c=math.sin(a),math.cos(a)
    v[i],v[j]=c*v[i]+s*v[j],c*v[j]-s*v[i]

def collect(v,edges):
    v=v.copy()
    out=[]
    for i,j in reversed(edges):
        if v[j]==0 and v[i]>=0:
            continue
        a=math.atan2(v[j],v[i])
        rot(v,i,j,a)
        out.append((i,j,a))
    assert np.linalg.norm(v[1:])<1e-11 and v[0]>0
    return out

def bridge(rec):
    name,t,x,y=rec
    ix,A,B,edges=graph(t)
    vec=lambda z:np.array([z.get(k,0) for k in ix],dtype=float)
    a,b=map(vec,(x,y))
    edge=np.array([len(k)==2 for k in ix])
    R2=a@a
    E=lambda M,r,v:expm_multiply(r*M,v)
    T=1/8; tau=T/8
    u,v=E(A,tau/2,a),E(B,-tau/2,b)
    # The remaining duration is arbitrary; sample middle by progress, not time.
    cosine=u@v/R2
    assert abs(cosine)<1
    theta=math.acos(cosine)
    arc=lambda z:(math.sin((1-z)*theta)*u+math.sin(z*theta)*v)/math.sin(theta)
    central=[arc(j/16) for j in range(17)]
    err_arc=np.linalg.norm(E(B,tau/2,central[-1])-b)
    mid=central[8][edge]
    path=collect(u,edges)+[(i,j,-d) for i,j,d in reversed(collect(v,edges))]
    w=u.copy()
    for i,j,d in path:
        rot(w,i,j,d)
    err_tree=np.linalg.norm(E(B,tau/2,w)-b)
    drift=max(abs(z@z-R2) for z in [a,b,u,v,w]+central)
    assert max(err_arc,err_tree,drift)<1e-9
    return dict(id=name,dim=len(ix),pulses=len(path),error_arc=float(err_arc),
                error_tree=float(err_tree),stock_drift=float(drift),edge_middle=float(mid@mid))

def challenge():
    x0,_,private=race.data()
    out=[]
    for k,d in itertools.product(range(4),(-1,1)):
        c=m.sixstate(); c[m.M[k]]+=d
        rec=dict(change=('E','Q','V','H')[k],delta=d,memory=[c[v] for v in m.M])
        out.append(rec)
        if not c[m.M[0]]:
            rec['skip']='zero private coupling'
            continue
        x=m.arrivals(m.D,c,(1,1))[0]
        if m.permute(x,m.P)!=x:
            rec['skip']='reflection'
            continue
        assert all(m.dot(x,v)==0 for v in private.values())
        dx=L(m.A,x)
        la=m.label(m.site(m.A),x)
        rows={}; fail=set()
        for b in sorted(m.nb[m.A]):
            h=m.cap(m.A,b)
            typ=m.typ(m.A,b)
            U,R=m.charts(m.A,la,h)
            z=m.sumcol(R,x)
            lb=m.label(m.site(b),z)
            assert (lb is not None)==(b in m.six)
            for l,s in itertools.product(m.labs,m.SIG):
                V,T=m.charts(b,l,h)
                J=lambda a:m.sumcol(V,m.twist(m.sumcol(R,a),s))
                y=J(x)
                sig=2*m.dot(y,J(dx))
                rule=(typ,m.tag(s))
                for i,f in private.items():
                    assert m.dot(y,f)==(s[0]*c[m.M[0]] if b==i else 0)
                if m.norm(y)==m.norm(x) and not sig:
                    fail.add(rule)
                if l!=lb:
                    continue
                back=-2*m.dot(x,m.sumcol(U,m.twist(m.sumcol(T,L(b,y)),s)))
                if m.norm(y)!=m.norm(x) or sig<=0 or back==0:
                    fail.add(rule)
                rows[b,m.tag(s)]=[str(m.norm(minus(x,y))),str(sig)]
        rec['eligible']={}
        for a,b in itertools.product(('++','+-','-+','--'),repeat=2):
            if (1,a) in fail or (2,b) in fail:
                continue
            get=lambda t:rows[t,(a,b)[m.typ(m.A,t)-1]]
            assert all(get(t)==get(m.mirror(t)) for t in m.six)
            H,S=[list(map(Q,r)) for r in zip(*(get(t) for t in m.six[:3]))]
            mins=lambda Z:''.join('DFG'[j] for j in range(3) if Z[j]==min(Z))
            rec['eligible'][a+'/'+b]=dict(H=list(map(str,H)),sigma=list(map(str,S)),
                                         chord=mins(H),mode=mins(S))
    return out

def interval_family():
    """Quadratic coefficients in ascending powers of e, via exact interpolation."""
    def poly(values):
        u,v,w=map(Q,values)
        a=(w-2*v+u)/2
        return (u,v-u-a,a)
    def signdef(f):
        p,b,a=f
        # Bernstein coefficients on [1,2].
        vals=[p+b+a,p+b+a+(b+2*a)/2,p+2*b+4*a]
        return 1 if min(vals)>0 else -1 if max(vals)<0 else 0
    cs=[{**m.sixstate(),m.M[0]:e} for e in (0,1,2)]
    del cs[0][m.M[0]]
    xs=[m.arrivals(m.D,c,(1,1))[0] for c in cs]
    assert m.add(xs[0],xs[2])==m.scale(2,xs[1])
    assert all(m.permute(x,m.P)==x for x in xs)
    la=m.label(m.site(m.A),xs[1])
    out={}; stats=Counter(); bad=[]
    for b in sorted(m.nb[m.A]):
        h=m.cap(m.A,b);U,R=m.charts(m.A,la,h)
        s=(1,-1) if m.typ(m.A,b)==1 else (1,1)
        lb=m.label(m.site(b),m.sumcol(R,xs[1]))
        assert (lb is not None)==(b in m.six)
        assert all(m.label(m.site(b),m.sumcol(R,x))==lb for x in xs)
        for l in m.labs:
            V,T=m.charts(b,l,h)
            J=lambda x:m.sumcol(V,m.twist(m.sumcol(R,x),s))
            ys=list(map(J,xs))
            guard=poly(m.norm(y)-m.norm(x) for x,y in zip(xs,ys))
            if any(guard):
                stats['nonzero']+=1
                if not signdef(guard):bad.append([b,l,'defect',guard])
                assert l!=lb
                continue
            stats['zero']+=1
            S=poly(2*m.dot(y,J(L(m.A,x))) for x,y in zip(xs,ys))
            if not signdef(S):bad.append([b,l,'slope',S])
            if l!=lb:
                continue
            back=poly(-2*m.dot(x,m.sumcol(U,m.twist(m.sumcol(T,L(b,y)),s)))
                      for x,y in zip(xs,ys))
            if not signdef(back):bad.append([b,l,'reverse',back])
            H=poly(m.norm(minus(x,y)) for x,y in zip(xs,ys))
            K=poly(m.norm(minus(L(m.A,x),L(b,y))) for x,y in zip(xs,ys))
            out[key(b)]={k:list(map(str,p)) for k,p in [('H',H),('K',K),('sigma',S),('reverse',back)]}
    assert not bad and stats=={'zero':76,'nonzero':32}
    assert all(out[s]==out['P'+s] for s in 'DFG')
    assert [out[j]['H'] for j in 'DFG']==[['540','0','26'],['558','0','32'],['522','0','32']]
    return dict(out=out,stats=stats,bad=bad)

def main():
    with contextlib.redirect_stdout(io.StringIO()):
        race0=race.run()
    tables={}; pairs=[]
    for name,t,c in [('six',m.D,m.sixstate()),('blindD',m.D,m.blind(m.D)),('blindF',m.F,m.blind(m.F))]:
        tables[name],p=enumerate_at(name,t,c)
        pairs+=p
    assert set(tables['six']['both'])=={'F:-+','PF:-+'}
    assert tables['blindD']['both']==['D:+-'] and tables['blindF']['both']==['F:-+']
    res=dict(parent_sha256=digest(sums),parent_files=len(expected),numpy=np.__version__,scipy=scipy.__version__,
             family=interval_family(),challenge=challenge(),contacts=tables,flags=scan(),preparation=probabilities(laws(tables,race0)),
             junction=[bridge(p) for p in pairs])
    print(json.dumps(res,indent=2,sort_keys=True))

if __name__=='__main__':
    main()
