import composite_v031 as C, periodic_v031 as P
import numpy as np, json
from fractions import Fraction as F
from pathlib import Path
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import splu
from itertools import product
from collections import deque,Counter
p=Path(__file__).parent
z=np.load(p/'separated_bound_witness.npz');Q=z['Q'];n=C.n;L=(C.A.R@C.A.R.T).astype(np.int64);scale=2**45
assert np.max(abs(Q[-1,:]))==0 and np.max(abs(Q[:,-1]))==0
print("rounded inverse max asymmetry",int(np.max(abs(Q-Q.T))))
assert int(np.max(abs(L)))*int(np.max(abs(Q)))*n+scale<2**63
r=int(np.max(abs(L[:-1,:-1]@Q[:-1,:-1]-scale*np.eye(n-1,dtype=np.int64))));err=F((n-1)**2*r,scale);vals=[]
for tag,k in [('A',0),('B',6)]:
 w=z['slots'+tag];v=z['v'+tag];assert np.array_equal(w,C.W[k]) and v.min()>0;J=C.A.adj[np.ix_(w,w)].astype(np.int64);assert 2*len(w)*int(v.max())<2**63;K=-J@v-v@J
 vals.append(min(F(int(K[i,j]),int(v[i,j]))+max(F(0),F(int(Q[x,x])+int(Q[y,y])-2*int(Q[x,y]),scale)-4*err)/2 for i,x in enumerate(w) for j,y in enumerate(w)))
g=Q[np.ix_(z['slotsA'],z['slotsB'])];assert 4*int(np.max(abs(g)))<2**63;cross=g[:,None,:,None]-g[:,None,None,:]-g[None,:,:,None]+g[None,:,None,:];crosslo=F(int(cross.min()),scale)-4*err;lower=sum(vals)+crosslo;assert lower==F(json.loads((p/'bound_v031.json').read_text())['total_lower'])
# direct sparse grounded Laplacian validation on L4, compare saved Bloch values for all 26*64*26 combinations using 26 source solves
M=4;rs=np.array(list(product(range(M),repeat=3)));m=P.m;N=len(rs)*m;idx=np.arange(N).reshape(len(rs),m);rows=[];cols=[]
for a,b,d in P.edges:
 rr=np.ravel_multi_index(((rs+np.array(d))%M).T,(M,M,M));rows.extend(idx[:,a]);cols.extend(idx[rr,b])
J=coo_matrix((np.ones(len(rows)),(rows,cols)),shape=(N,N)).tocsr();assert (J-J.T).nnz==0 and np.all(J.data==1);Lap=diags(np.asarray(J.sum(1)).ravel())-J;lu=splu(Lap[:-1,:-1].tocsc());Rbloch=np.load(p/'torus_4_a1.npz')['resistance'].reshape(len(rs),m,m);maxerr=0.
# Effective resistance from direct potential differences for one source of each type and selected targets. Grounded inverse diagonal obtained from full solves (small L4 only).
G=lu.solve(np.eye(N-1));d=np.r_[G.diagonal(),0.];
for a in range(m):
 for k in range(len(rs)):
  v=idx[k];off=np.array([G[a,b] if b<N-1 else 0. for b in v]);R=d[a]+d[v]-2*off;maxerr=max(maxerr,float(np.max(abs(R-Rbloch[k,a,:]))))
assert maxerr<1e-10
# Exact graph checks for the infinite-volume argument.
zero=P.idx[((0,0,0),)];adj={i:[] for i in range(m)}
for a,b,dd in P.edges:
 if dd==(0,0,0):adj[a].append(b)
dist={zero:0};q=deque([zero])
while q:
 a=q.popleft()
 for b in adj[a]:
  if b not in dist:dist[b]=dist[a]+1;q.append(b)
assert len(dist)==26 and max(dist.values())<=3
for k in range(3):
 e=tuple(int(j==k) for j in range(3));b=P.idx[((0,0,0),e)];assert (b,zero,(0,0,0)) in P.edges and (b,zero,e) in P.edges
ss=sum(sum(v*v for v in d) for a,b,d in P.edges)//2;assert ss==33
out={'exact_bound_replay':str(lower),'integer_inverse_residual':r,'direct_torus4_resistance_max_error':maxerr,'checked_resistances':26*N,'type_counts':dict(Counter(map(len,P.types))),'undirected_edge_orbits':len(P.edges)//2,'zero_offset_connected_types':len(dist),'max_zero_offset_hops':max(dist.values()),'axis_paths':3,'sum_orbit_offset_squared':int(ss),'rounded_inverse_asymmetry':int(np.max(abs(Q-Q.T)))}
(p/'verify_v031.json').write_text(json.dumps(out,indent=2));print(out)
