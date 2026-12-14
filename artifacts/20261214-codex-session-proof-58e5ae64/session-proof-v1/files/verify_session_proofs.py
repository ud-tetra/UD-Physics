"""Independent exact symbolic certificates; never executes imported archive code."""
from pathlib import Path
from itertools import combinations, permutations, product
from fractions import Fraction
import argparse, hashlib, json, zipfile
import sympy as S

ap=argparse.ArgumentParser()
ap.add_argument('--bipyramid-zip',type=Path,required=True)
ap.add_argument('--physical-zip',type=Path,required=True)
ap.add_argument('--output',type=Path,default=Path('proof_checks.json'))
a=ap.parse_args();checks=[];integrity=[]
def check(name,value,proof):
 assert bool(value),name
 checks.append({'name':name,'status':'PASS','evidence':'EXACT_CONDITIONAL','proof':proof})
def archive(path,expected):
 assert hashlib.sha256(path.read_bytes()).hexdigest()==expected
 z=zipfile.ZipFile(path);inv=next(n for n in z.namelist() if n.endswith('SHA256SUMS.json'));prefix=inv[:-len('SHA256SUMS.json')]
 for n,r in json.loads(z.read(inv)).items():
  b=z.read(prefix+n);assert hashlib.sha256(b).hexdigest()==r['sha256'] and len(b)==r['size_bytes']
  integrity.append({'archive':path.name,'path':n,'status':'PASS'})
 return z,prefix
bz,bp=archive(a.bipyramid_zip,'4b544d5031a329bb33a81af271f65cb16b366687ed4e9161f1fab124a1b473a2')
pz,pp=archive(a.physical_zip,'7b5a152114c7caf41e9de0a9cbb4cdbb50167d3d93a0ca5b08845bd8d75e4c58')
bd=json.loads(bz.read(bp+'BIPYRAMID_DATA.json'));pd=json.loads(pz.read(pp+'PHYSICAL_MODULE_DATA.json'))
def mat(x):return S.Matrix([[S.Rational(v) for v in row] for row in x])
def complex_from(top,dim):
 cells=[sorted({s for t in top for s in combinations(t,k+1)}) for k in range(dim+1)]
 off=[sum(map(len,cells[:k])) for k in range(dim+1)];n=sum(map(len,cells));D=S.zeros(n)
 for k in range(1,dim+1):
  ids={s:j for j,s in enumerate(cells[k-1])}
  for j,t in enumerate(cells[k]):
   for i in range(k+1):D[off[k-1]+ids[t[:i]+t[i+1:]],off[k]+j]=(-1)**i
 return cells,off,D,D.T-D

# P1: stipulated product carrier and explicitly conditional defect rule.
perms=list(permutations(range(4)));theta=list(product([0,1],repeat=3));zero=(0,0,0)
check('product_carrier_192',len(perms)*len(theta)==192,'P1')
check('conditional_defect_and_retained_counts',(len(theta)-1,192-(len(theta)-1))==(7,185),'P1')
check('alternative_invariant_defect_size',sum(sum(t)==1 for t in theta)==3,'P1')
check('rational_factor_origins',Fraction(7,192)/5==Fraction(7,960) and 5*Fraction(192,7)==Fraction(960,7),'P1')
check('prime_factorization_192_960',192==2**6*3 and 960==2**6*3*5,'P1')
# P2: exact finite corroboration of the universally proved recurrence family.
r=Fraction(185,192);x=Fraction(1)
for n in range(1,13):
 x*=r
 assert x==r**n
check('conditional_attenuation_induction_examples',x==r**12 and len({r**n for n in range(13)})==13,'P2')
check('same_step_law_allows_distinct_depths',r!=r**2 and 0<r<1,'P2')
# P3: edges, cycle-space rank and one-use closed-trail obstruction.
k4,ko,kD,kA=complex_from([tuple(range(4))],3);B1=kD[:4,4:10]
check('K4_cycle_rank_three',B1.rank()==3 and 6-B1.rank()==3,'P3')
check('K4_all_degrees_odd',[sum(v in e for e in k4[1]) for v in range(4)]==[3]*4,'P3')
check('triangle_and_four_edge_closed_walks',all(tuple(sorted(e)) in k4[1] for e in [(0,1),(1,2),(2,0),(0,1),(1,2),(2,3),(3,0)]),'P3')
# P4: clock arithmetic examples support, but do not replace, the proofs.
from math import gcd,lcm
for m in range(1,13):
 for stride in range(m):
  pos=0
  for n in range(1,m+1):
   pos=(pos+stride)%m
   if pos==0:break
  assert n==m//gcd(stride,m)
check('finite_clock_period_examples',lcm(8,3)==24,'P4')
check('modal_ratio_not_rational_square',S.sqrt(S.Rational(5,3)).is_rational is False,'P4')
# P5/P9: independently regenerate full incidence and characteristic polynomials.
models={
 'star':complex_from([(i,5) for i in range(5)],1),
 'old':complex_from([(0,1,2,3),(0,1,2,4)],3),
 'fine':complex_from([tuple(sorted((5,i,j,h))) for i,j in [(0,1),(1,2),(0,2)] for h in [3,4]],3)}
source_keys={'star':'spoke_graph','old':'two_tetrahedra','fine':'hub_refinement'}
z=S.Symbol('z')
for name,(cells,off,D,A) in models.items():
 check(name+'_boundary_nilpotent',D*D==S.zeros(D.rows),'P9')
 check(name+'_generator_skew',A.T==-A,'P9')
 expected=S.Integer(1)
 for lam,mult in bd['squared_generator_spectra'][source_keys[name]].items():
  lam=int(lam)
  if lam==0:expected*=z**mult
  else:assert mult%2==0;expected*=(z*z+lam)**(mult//2)
 check(name+'_independent_characteristic',S.expand(A.charpoly(z).as_expr()-expected)==0,'P9')
old,off,D,A=models['old'];B3=D[off[2]:off[3],off[3]:];M=B3.T*B3;Mi=M.inv();A4=S.zeros(2).row_join(S.eye(2)).col_join((-M).row_join(S.zeros(2)));H4=S.diag(S.eye(2),Mi)
J=S.zeros(A.rows,4);J[off[3]:,0:2]=S.eye(2);J[off[2]:off[3],2:]=B3*Mi
check('native_module_Gram',M==S.Matrix([[4,1],[1,4]]),'P5')
check('native_module_intertwiner',A*J==J*A4,'P5')
check('native_module_metric',J.T*J==H4 and H4*A4+A4.T*H4==S.zeros(4),'P5')
check('module_archive_agrees',A4==mat(pd['module_generator']) and H4==mat(pd['module_energy_metric']),'P5')
C4=S.Matrix([[0,0,-S.Rational(1,5),-S.Rational(1,5)],[0,0,1,-1]])
check('ideal_complementary_readout',C4==mat(pd['ideal_readout']) and C4.col_join(C4*A4).rank()==4,'P6')
check('single_channel_rank_two',all(S.Matrix.vstack(*[C4[i,:]*(A4**k) for k in range(4)]).rank()==2 for i in range(2)),'P6')
Rdecode=S.Matrix([[0,0,S.Rational(1,2),-S.Rational(1,6)],[0,0,S.Rational(1,2),S.Rational(1,6)],[-S.Rational(5,2),S.Rational(1,2),0,0],[-S.Rational(5,2),-S.Rational(1,2),0,0]])
check('state_reconstruction_inverse',Rdecode*C4.col_join(C4*A4)==S.eye(4),'P6')
check('noise_Taylor_lower_bounds',5*91**2>192**2 and 3*155**2>256**2,'P6')
check('inherited_noise_bound',2*6**2+S.Rational(2*3**2,3)==78<81,'P6')
J9=S.zeros(7,2).row_join(B3*Mi).col_join(S.eye(2).row_join(S.zeros(2)));A9=S.zeros(7).row_join(-B3).col_join(B3.T.row_join(S.zeros(2)))
check('physical_energy_pullback',J9.T*J9==H4 and A9*J9==J9*A4,'P7')
check('ideal_charge_offsets',7-B3.T.rank()==5,'P7')
# P8: symbolic general-parameter stability margins and exact loaded benchmark.
L,C,Cs,G,Ls,mu,Rs=S.symbols('L C Cs G Ls mu Rs',positive=True)
plus=[L*C*Cs,L*C*G,3*Cs+2*C,3*G];minus=[L*Ls-2*mu**2,L*Rs,3*Ls/C,3*Rs/C]
check('general_common_Routh_margin',S.expand(plus[1]*plus[2]-plus[0]*plus[3])==2*L*C**2*G,'P8')
check('general_difference_Routh_margin',S.expand(minus[1]*minus[2]-minus[0]*minus[3])==6*Rs*mu**2/C,'P8')
Af=mat(pd['loaded_generator']);Hf=mat(pd['loaded_energy_metric']);Cf=mat(pd['loaded_readout']);es=S.zeros(7,1);es[pd['shared_face_index']]=1
Cb=S.eye(7)+es*es.T/100;d=S.Matrix([1,-1]);Lm=S.eye(3);Lm[:2,2:]=d/10;Lm[2:,:2]=d.T/10
force=(B3.T*Cb.inv()).row_join(S.zeros(2,3)).col_join(S.zeros(1,9).row_join(S.Matrix([[-10]])))
Aderive=(-es*es.T*Cb.inv()/100).row_join(-B3).row_join(S.zeros(7,1)).col_join(Lm.inv()*force)
check('loaded_generator_independently_constructed',Af==Aderive,'P8')
loss=S.zeros(10);loss[:7,:7]=Cb.inv()*es*es.T*Cb.inv()/100;loss[9,9]=10
check('loaded_energy_loss_identity',Hf*Af+Af.T*Hf==-2*loss,'P8')
check('loaded_observable_dynamic_dimension',Cf.col_join(Cf*Af).col_join(Cf*Af*Af).rank()==6,'P8')
check('loaded_characteristic_factorization',S.expand(Af.charpoly(z).as_expr()-z**4*(101*z**3+z**2+503*z+3)*(49*z**3+500*z**2+150*z+1500)/(101*49))==0,'P8')
check('capacitance_tolerance',S.Rational(503,505)>S.Rational(499,500)**2,'P8')
# P9: the source-selected refinement metric is an exact construction, not unique physical selection.
Smap=mat(bd['S']);Rmap=mat(bd['R']);H=mat(bd['H']);AH=mat(bd['A_weighted']);Df=models['fine'][2];Pi=S.eye(Df.rows)-Smap*Rmap
check('refinement_chain_and_left_inverse',Df*Smap==Smap*D and Rmap*Df==D*Rmap and Rmap*Smap==S.eye(D.rows),'P9')
check('refinement_Gram_metric',H==Rmap.T*Rmap+Pi.T*Pi and Smap.T*H*Smap==S.eye(D.rows),'P9')
check('refinement_metric_skew_and_intertwiner',H*AH+AH.T*H==S.zeros(H.rows) and AH*Smap==Smap*A and Rmap*AH==A*Rmap,'P9')
check('Euclidean_refinement_fails_intertwiner',models['fine'][3]*Smap!=Smap*A,'P9')
# Independent symbolic weighted-star polynomial, beyond the original trace/discriminant checks.
e,b=S.symbols('e b');sc,so,sd,sa=models['star'];Dw=sd[:6,6:]*S.diag(*[e if next(v for v in edge if v!=5)<3 else b for edge in sc[1]])
Aw=S.zeros(6).row_join(-Dw).col_join(Dw.T.row_join(S.zeros(5)))
expected=z*(z*z+e*e)**2*(z*z+b*b)*(z**4+(4*e*e+3*b*b)*z*z+6*e*e*b*b)
check('weighted_star_symbolic_characteristic',S.expand(Aw.charpoly(z).as_expr()-expected)==0,'P9')
result={'status':'PASS','exact_algebra_checks':len(checks),'integrity_file_checks':len(integrity),'checks':checks,'integrity':integrity,'physical_promotion':0,'review_relationship':'separate symbolic implementation by the same constructor; not nonconstructor review','scope':'Finite identities plus written general proofs P1-P9; no loop-count source or physical constant identification'}
a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k not in ['checks','integrity']}))
