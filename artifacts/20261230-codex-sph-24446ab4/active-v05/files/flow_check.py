"""Finite falsification test of signs, force, Gauss and frame conversion.
This is a one-tetrahedron stress test, never an infinite-volume inference."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
from itertools import combinations
import json
import numpy as np
from scipy.linalg import pinvh

def main():
    X=[frozenset(a) for n in range(1,5) for a in combinations(range(4),n)]
    E=[(i,j) for i,x in enumerate(X) for j,y in enumerate(X) if y<x and len(x-y)==1]
    n,m=len(X),len(E)
    tail,head=np.array(E).T
    D=(np.eye(n)[head]-np.eye(n)[tail]).T
    C=[]
    for i,x in enumerate(X):
        for j,y in enumerate(X):
            if not y<x or len(x-y)!=2:continue
            v=np.zeros(m)
            for s,k in zip([1,-1],(k for k,z in enumerate(X) if y<z<x)):
                v[E.index((i,k))]=v[E.index((k,j))]=s
            C.append(v)
    C=np.array(C)
    assert (n,m,len(C))==(15,28,18) and not np.any(C@D.T)
    G=pinvh(D@D.T)
    P=np.eye(m)-D.T@G@D
    g=G.diagonal()
    V=(g[:,None]+g[None,:])/2-G
    rng=np.random.default_rng(53034)
    norm=np.linalg.norm
    Y=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n));Y/=norm(Y)
    p=P@rng.normal(size=m)/5
    angles=rng.uniform(-np.pi,np.pi,size=m)
    def difference(v):return v[:,None]-v[None,:]
    def charge(y):return (abs(y)**2).sum(1)-(abs(y)**2).sum(0)
    def hop(t):
        h=np.zeros((n,n),complex)
        h[head,tail]=-np.exp(1j*t)
        return h+h.conj().T
    def K(y,t):
        h=hop(t)
        return h@y+y@h+V*y
    def current(y,t):
        # row head current minus column head current, with opposite phases
        a=(y[head,:].conj()*y[tail,:]).sum(1)
        b=(y[:,head].conj()*y[:,tail]).sum(0)
        return -2*(np.exp(1j*t)*a-np.exp(-1j*t)*b).imag
    def energy(y,t,u):
        return float(np.vdot(y,K(y,t)).real+0.01*(1+np.cos(C@t)).sum()+0.5*(u@u))
    t=angles
    F=current(Y,t)
    dp=2*(np.conj(Y)*(-1j*K(Y,t))).real
    dq=dp.sum(1)-dp.sum(0)
    dm=0.01*C.T@np.sin(C@t)
    delta=1.e-5
    fd=np.array([(energy(Y,t-delta*w,p)-energy(Y,t+delta*w,p))/(2*delta) for w in np.eye(m)])
    checks=dict(continuity=norm(dq-D@F),sign_reversed=norm(dq+D@F),
                force_fd=norm(fd-F-dm),longitudinal=norm((np.eye(m)-P)@F-D.T@G@dq))
    assert max(checks[k] for k in ['continuity','longitudinal','force_fd'])<2e-9
    assert checks['sign_reversed']>1e-2
    def red(y,t,u,chi):
        return (-1j*K(y,t),u,P@current(y,t)+0.01*C.T@np.sin(C@t),G@charge(y))
    def temp(y,t,e):
        return (-1j*(K(y,t)-difference(G@charge(y))*y),e,current(y,t)+0.01*C.T@np.sin(C@t))
    def step(f,x,h):
        shift=lambda k,r:tuple(i+h*r*j for i,j in zip(x,k))
        k1=f(*x);k2=f(*shift(k1,.5));k3=f(*shift(k2,.5));k4=f(*shift(k3,1))
        return tuple(i+h/6*(a+2*b+2*c+d) for i,a,b,c,d in zip(x,k1,k2,k3,k4))
    def trial(N):
        x=(Y,t,p,np.zeros(n))
        z=(Y,t,p+D.T@G@charge(Y))
        out=dict(frame=0.,gauss=0.,norm=0.,energy=0.,transverse=0.)
        for k in range(N):
            x=step(red,x,1/N)
            z=step(temp,z,1/N)
            y,w,u,c=x;A,T,B=z
            err=dict(frame=max(norm(A-np.exp(1j*difference(c))*y),norm(T-w-D.T@c),norm(B-u-D.T@G@charge(y))),
                     gauss=norm(D@B-charge(A)),norm=abs(norm(y)-1.),energy=abs(energy(y,w,u)-energy(Y,t,p)),transverse=norm(D@u))
            for key in out:out[key]=max(out[key],err[key])
        return out
    tests={str(n):trial(n) for n in (32,64,128,256)}
    assert max(tests["256"].values())<1.e-7
    assert tests["256"]["frame"]<tests["32"]["frame"]/100
    print(json.dumps(dict(scope="single finite tetrahedron, native interval [0,1], RK4 sample maxima",
                     seed=53034,geometry=[n,m,len(C)],instantaneous=checks,steps=tests),indent=2))
if __name__=="__main__":main()

