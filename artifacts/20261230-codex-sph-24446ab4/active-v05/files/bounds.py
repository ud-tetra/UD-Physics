"""Rational certificate for the constants in SPH v0.5. Standard library only."""
from fractions import Fraction as F
from itertools import permutations, combinations
from collections import Counter
from pathlib import Path
import json

if not __debug__: raise SystemExit("Assertions must be enabled")
def check():
    # Local incidence from the six chains in one anchor cell.
    def canonical(A):
        return tuple(tuple(t-s for t,s in zip(p,A[0])) for p in A)
    types=set()
    for P in permutations(range(3)):
        chain=[tuple(int(t in P[:j]) for t in range(3)) for j in range(4)]
        for k in range(1,5):
            types.update(canonical(a) for a in combinations(chain,k))
    assert len(types)==26
    def kind(a):
        return 2 if len(a)==2 and sum(a[-1])==2 else (1 if len(a)==2 else (len(a) if len(a)>1 else 0))
    links={a:Counter() for a in types}
    tetra=Counter()
    for a in types:
        if len(a)>1:
            for c in combinations(a,len(a)-1):
                b=canonical(c)
                links[a][kind(b)]+=1;links[b][kind(a)]+=1
        if len(a)==4:
            for k in [1,2]:
                for c in combinations(a,k): tetra[canonical(c)]+=1
    A=[[0,8,6,0,0],[2,0,0,6,0],[2,0,0,4,0],[0,2,1,0,2],[0,0,0,4,0]]
    d=list(map(sum,A))
    assert [sum(links[a].values()) for a in types]==[d[kind(a)] for a in types]
    for a in types:
        assert A[kind(a)]==[links[a][k] for k in range(5)]
        if len(a)<=2:assert tetra[a]==[24,6,4][kind(a)]
    w=[100,52,45,26,15]
    assert all(sum(u*v for u,v in zip(row,w))<=7*z for row,z in zip(A,w))
    assert sum(d[kind(a)] for a in types)==148
    g=[1/(b-sum(F(v,s) for v,s in zip(row,d))) for b,row in zip(d,A)]
    assert g[0]==F(1,12) and g[3]==F(12,49)
    assert min(g)>=F(1,12) and min(g[i] for i in [1,2,4])>=F(1,8)
    # Cyclic tetrahedron weights: diagonal + opposite = 1/4, sides 1/6.
    assert F(1,2)-F(2,6)>0 and 24*F(1,4)==6
    assert (2*F(1,6)+F(1,4))*F(3,2)==F(7,8)
    # Reject the unweighted fourth-power shortcut on the tetrahedron.
    root_clique=[1]*4
    defect_sum=sum(x*x*y*y for i,x in enumerate(root_clique)
                   for j,y in enumerate(root_clique) if i!=j)
    assert defect_sum==12 and defect_sum>sum(x**4 for x in root_clique)
    w_side,w_opp=F(1,2)+F(6,9),F(1,2)+F(4,9)
    assert w_opp==F(17,18) and w_side>=w_opp and 8*w_side+6*w_opp==15
    t=F(2,15)
    assert 2*t==15*t*t and (2*t/3)/(t*t)==5
    rv=(F(7,8)/w_opp+F(4,5))/t**2
    s=F(2,5)
    assert 2*s==5*s*s
    assert F(283,100)**2>8
    rf=F(144,81)*F(283,100)/s**2
    assert rv+rf<129
    u=F('4.4826');floor=F('4.4201')
    assert 20/u-F(1,24)<=floor and u-F(1,16)<=floor
    assert 200*129/u**2<1290 and F(200*129,20)==1290
    tested=-F(json.loads(Path(__file__).with_name('independent.json').read_text())['second_exact'])
    b=F('9.007846');D=b-2*floor
    assert tested>b and D==F('0.167646')
    gap=F('0.00466');gamma=F(1,7701)
    assert D**2>1291*gap**2 and D>1291*gamma
    assert (b-F(1290,21000))**2>80
    assert (b-F('0.0635'))**2>80
    assert (b+F(1,12)-2*F('0.0635'))**2>80
    # Lower pi using the alternating arctangent series and the Machin identity.
    def atan(v,n):
        return sum(F((-1)**j,(2*j+1)*v**(2*j+1)) for j in range(n))
    pi=F('3.14159')
    assert 16*atan(5,6)-4*atan(239,3)>pi
    assert pi**4>96
    def cosh_m1_up(t):
        return t*t/(2*(1-t*t/12))
    assert 14*cosh_m1_up(F(19,200))<F('0.0635')
    assert 14*cosh_m1_up(F(3,2000))<gamma/8
    windows=[]
    for h,l,k,a0,a1,R,r0 in [(F(1),F('0.625'),F('0.625'),F('.436'),F('40.5'),3453,6810),
        (F(10,21),F('.5'),F('.345'),F('.14321'),F('12.21'),1194,2290)]:
        assert h**3*296 < (4*pi*pi*a0)**2
        regular=74*(2*h*(k/8+(l-k)/(4*pi**2))+k*k+(l*l-k*k)/(12*pi**2))
        assert regular<a1
        assert gamma*R**2>a0*R+a1+F(7,4) and 2*gamma*R>a0
        assert a0/r0+a1/r0**2<gamma/2
        windows.append(dict(half_hop_RMS_cap=R,half_hop_tail_start=r0,green_linear=str(a0),
                            green_constant=str(a1),regular_bound=float(regular)))
    return dict(status="PASS",type_matrix=A,absolute_hopping_weights=w,
                star_lower=list(map(str,g)),vertex_factor_upper=str(rv),triangle_factor_upper=str(rf),energy_upper=str(-b),
                margin=str(D),separation_gap_lower=str(gap),fixed_field_loss_lower=str(gamma),
                radius_windows=windows,second_window="conditional on the cited sharper Bloch diagonal")
if __name__=='__main__':print(json.dumps(check(),indent=2))
