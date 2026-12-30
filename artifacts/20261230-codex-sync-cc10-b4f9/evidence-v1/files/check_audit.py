"""Exact downstream checks for CC10. Inputs are published tables/JSON, plus
jets.json from jet_probe.py. No external packages or network; assertions required."""
import json
from fractions import Fraction as Q
from itertools import product,combinations
from math import comb
from pathlib import Path
if not __debug__: raise SystemExit("Run with assertions enabled")
def read(name):
    return json.loads(Path(name+'.json').read_text())
signs=['++','+-','-+','--']
def value(s): return 1 if s=='+' else -1
def pq(s): return tuple(map(value,s))
def defect(row,s):
    a,b,c=map(int,row['raw']);p,q=pq(s)
    return a+b*p+c*q
ctl=read("contact")
assert len(ctl['conditional'])==8 and len(ctl['ambiguous'])==2
for row in ctl['conditional']:
    p,q=pq(row['required'])
    assert row['raw']==[6,-2*p,-4*q]
    ds=[defect(row,s) for s in signs]
    assert ds==row['defects'] and sorted(ds)==[0,4,8,12]
    assert defect(row,row['required'])==0
for row in ctl['ambiguous']:
    assert list(map(int,row['raw']))==[0,0,0] and row['signs']==signs
    assert row['stock']==278 and row['currents']==[2,0,0,2,2]
# Coefficient degeneracies, including off-contact cases.
assert {sum(a+p*b+q*c==0 for p,q in map(pq,signs))
        for a,b,c in product(range(-3,4),repeat=3)}=={0,1,2,4}
# Check the 48 normalized time enclosures and the robust 16-law code.
tests=read("check")["checks"]
sites=[(0,80,81),(0,80,87),(80,81,87)]
slope=[[38,62,34,58],[28,64,32,68],[78,18,78,18]]
rad=Q(1,2**26)
code=[{},{}]
seen=set()
for t in tests:
    i=sites.index(tuple(t['pivot']));sg=t['rule'];p,q=pq(sg)
    a=t['alpha'];eta=t['direction']
    assert a in (1,2) and eta in (1,-1)
    seen.add((i,a,eta,sg))
    center=Q(2*(1 if p*eta>0 else a),slope[i][signs.index(sg)])
    assert list(map(Q,t['advance_bracket']))==[center-rad,center+rad]
    if i<2 and eta==1 and a==2: code[i][sg]=center
assert len(seen)==len(tests)==48
gaps=[min(abs(x-y) for x,y in combinations(row.values(),2)) for row in code]
margin=min(gaps)/2-rad
assert margin>Q(1,1024)
assert len({(code[0][s2],code[1][s1]) for s1,s2 in product(signs,repeat=2)})==16
# Exact maximum of number of distinct minima on two sets of four times:
# the global largest can never appear alone; ties reduce the union.
f=[1,2,3,7];g=[4,5,6,8]
assert set(map(min,product(f,g)))==set(range(1,8))
rates=[]
for mass in [(Q(1,2),Q(1,3),Q(1,6)),(Q(1,3),Q(1,2),Q(1,6))]:
    d,f,r=mass
    assert d+f+r==1 and [m*(1/m) for m in mass]==[1,1,1]
    rates.append(60+2*d-2*f)
assert rates==[Q(181,3),Q(179,3)]
# Compare derived incidence derivatives with CC10 through order 4.
jets=read('jets'); j4=read('junction')
incoming=jets['incoming']; assert incoming[:5]==j4['incoming']
tab={(tuple(x['site']),x['local_sign']):x['edge_jet'] for x in j4['branches']}
zjets={}; used=set()
for b in jets['branches']:
    key=tuple(b['site']),b['rule'];used.add(key)
    p,q=pq(b['rule'])
    z=b['z'];assert z==dict(D=p,F=-p,G=0)[b['pair']]
    v=b['derivatives'];assert v[:5]==tab[key] and len(v)==7
    assert v[:5]==[15,60+2*z,-50+8*z,-1488-88*z,1848-352*z-48*z*z]
    assert zjets.setdefault(z,v)==v
assert len(used)==len(tab)==len(jets['branches'])==24
# A four-state linear mixer, not a new first-event law. Column probability.
def mv(G,x):return [sum(a*b for a,b in zip(r,x)) for r in G]
def jumps(G,x,labels):
    n=len(x)
    assert len(G)==n==len(labels) and all(len(row)==n for row in G)
    assert sum(x)==1 and min(x)>=0
    assert all(sum(row)==0 for row in zip(*G))
    assert all(i==j or G[i][j]>=0 for i,j in product(range(n),repeat=2))
    derivs=[x]
    for _ in range(6):derivs.append(mv(G,derivs[-1]))
    return [sum(comb(k,l)*sum(derivs[l][i]*zjets[z][k-l] for i,z in enumerate(labels))
                for l in range(k+1))-incoming[k] for k in range(7)]
# Contact with identity signs. Columns: G0,G1,D(+),F(-).
G=[[-2,0,0,0],[2,-2,0,0],[0,1,-2,0],[0,1,2,0]]
j=jumps(G,[1,0,0,0],[0,0,1,-1])
assert j[:6]==[0,0,0,0,0,-160]
wrong=jumps(G,[1,0,0,0],[0,0,-1,1])
assert wrong[4]==128
assert jumps([[0]],[1],[0])[4]==64
assert jumps([[0,0],[0,0]],[Q(1,2),Q(1,2)],[1,-1])[4]==16
print(json.dumps(dict(compatible_controls=8,ambiguous_controls=2,brackets=len(tests),
    center_gaps=list(map(str,gaps)),normalized_error_strictly_below=str(margin),
    elapsed_error_strictly_below=str(margin/2**30),fixed_laws=16,
    equal_covariance_rates=list(map(str,rates)),incoming=incoming,
    edge_derivatives_by_z=zjets,linear_mixer_jumps=j,swapped_labels_jumps=wrong,
    scope='Finite arithmetic, CC10-contact only. Four-state mixer is an inverse design.',
    physical_promotion=0),indent=2))
