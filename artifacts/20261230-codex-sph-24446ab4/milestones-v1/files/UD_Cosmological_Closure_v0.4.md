# Joint face and tetrahedron transport at a 2 → 3 Pachner move

**Unified Dynamics · Cosmological closure v0.4 · 18 December 2026**  
**Priority 99 · Development amendment · No registry entry · Physical Promotion = 0**

**RESULT.** An exact joint chain map exists on the moving bipyramid and its six adjacent tetrahedra. It preserves all six original shell amplitudes and satisfies every simplicial boundary equation. It conserves the unit quadratic support on a computable set of incoming states. No universal unit-support isometry exists under the stated degree and locality conditions.

**Most important limitation.** Transferring a nonzero amplitude off the removed face requires a change on the outer faces of the six neighbors. Requiring those outer amplitudes to remain fixed as well restricts admitted inputs to zero removed-face amplitude. In this restricted case the top cells can still exchange support with their neighbors. The three reservoir preparations from v0.3 fail even the optimized test in this map class.

| Requirement | Result |
|---|---|
| Boundary equations in degrees 1, 2 and 3 | **EXACT** on all 1,200 original sites |
| Original six triangular shell amplitudes fixed | **EXACT** for all inputs |
| No output change beyond the six neighbors and their faces | **EXACT** for all inputs |
| Outer 18 face amplitudes also fixed | **EXACT** if and only if the removed face has zero amplitude |
| Total support conserved | **EXACT CONDITIONAL** on the zero set in §3, with the larger feasible domain in §4 |
| Conservation for every input | **NO-GO** |
| Selected native event, reversible history, physical energy | **OPEN** |

## 1. Domain, locality and what changed

Use real oriented simplicial chains, with each simplex counted once and the Q165 unit metric $S_\mu(c)=\sum_{k=0}^3\|c_k\|^2$. Write $c=(v,x,y,z)$ for vertex, edge, face and tetrahedral coefficients. Let $B_k$ be the signed boundary from grade $k$ to $k-1$. On each fixed side use $c'=Ac$ with $A=B-B^\top$, $B=\sum B_k$ as in v0.3. Derivatives refer to the formal generator parameter. No time or energy scale is introduced.

The closed old carrier has simplex counts $(120,720,1200,600)$. An individual move gives $(120,721,1202,601)$. The local subcomplex consisting of the old pair and its six distinct face neighbors has counts $(11,27,25,8)$, changing to $(11,28,27,9)$. The extra six vertices are distinct at all 1,200 initial sites. Neighboring tetrahedra in this set share no face with each other. A flip at each site was evaluated as an alternative starting from the original carrier.

**Map class.** A graded linear $T_k:C_k^-\to C_k^+$ fixes each common basis simplex. Only the removed triangle $F$ and the old tetrahedra $U,D$ have unknown columns. These columns are supported in the stated local subcomplex. Require $B_k^+T_k=T_{k-1}B_k^-$ and preservation of the original six cap-face amplitudes for every input. Fixing a basis simplex alone need not fix its amplitude, since other columns can contribute to its row. The new apex edge receives zero amplitude. The event-dependent construction in §4 selects one such linear operator per incident state.

**Version boundary.** The v0.3 obstruction held the face map fixed. We change its $F$ column in tandem with the two old top columns. The v0.3 obstruction remains valid under its own premises. Allowing a change in a common basis column, a second layer of neighbors, a new metric or an independent memory system defines a different problem.

## 2. Constructing and classifying the chain maps

Use the coherent orientations of v0.3,
$$
\partial U=C_U-F,\qquad \partial D=F-C_D,\qquad
b=(C_U+C_D)/2.
$$
Here $C_U,C_D$ are the oriented three-face caps. Let $P_i$ be the three positive new tops and $P=\sum_i P_i$, so $\partial P=C_U-C_D$. Index by the three equatorial edges. The neighbors across the two cap faces at edge $i$ are $N_{Ui},N_{Di}$, coherently oriented with the patch. Put $N_U=\sum_i N_{Ui}$ and $N_D=\sum_i N_{Di}$.

### 2.1 A single update to both grades

Define
$$
W=\tfrac12(N_D-N_U),\qquad \omega=b-\partial W.
$$
The symmetric map is
$$
\boxed{T_2F=\omega,\qquad T_3U=P/2+W,\qquad T_3D=P/2-W.}
$$

**Boundary proof.** In degree one the old coefficients and vertex endpoints are unchanged. In degree two $\partial b=\partial F$ by $\partial^2=0$ on $U,D$, and $\partial^2 W=0$. Thus $\partial T_2F=T_1\partial F$. For the upper cell,
$$
\partial T_3U=(C_U-C_D)/2+\partial W=C_U-\omega=T_2\partial U.
$$
The lower equation gives $\partial T_3D=\omega-C_D=T_2\partial D$. All other equations are identities on the common subcomplex. In particular $T_3(U+D)=P$ and the closed fundamental cycle has degree $+1$.

On the six caps the coherent neighbor boundaries are $-C_U$ and $+C_D$. Hence $(\partial W)_{\rm caps}=b$. All six cap entries of $\omega$ vanish. Its 18 nonzero entries are on the neighbors' outer faces with magnitude $1/2$, giving $\|\omega\|^2=9/2$. This cancellation is the missing term in the v0.3 fixed-face calculation. A map confined strictly to the original bipyramid cannot do this for all inputs. The three new interior triangles do not touch any equatorial edge, so no combination of them alone can have boundary $\partial F$.

### 2.2 Exhausting the freedom

The target local top boundary is injective. A local cycle must vanish on the six neighbors by their outermost faces, then on each new top by the caps. Therefore $T_3(U+D)=P$ is forced by fixed cap columns. Write $T_3U=P/2+W'$ and $T_3D=P/2-W'$. The degree-three equations force $T_2F=b-\partial W'$. There are nine initial top parameters.

For cap rows to vanish in $T_2F$, the coefficients of $W'$ in each triple $(P_i,N_{Ui},N_{Di})$ must have the form $(\alpha_i,\alpha_i-1/2,\alpha_i+1/2)$. Equivalently,
$$
L_i=P_i+N_{Ui}+N_{Di},\qquad
W'=W+\sum_i\alpha_i L_i,\qquad
T_2 F=\omega-\sum_i\alpha_i g_i,\quad g_i=\partial L_i .
$$
This proves completeness under §1. Apex exchange interchanges the old cells with reversed coherent orientations and fixes each equatorial edge. It sends $\alpha$ to $-\alpha$. Thus the only fixed map with apex symmetry is $\alpha=0$. The representative replay checks all 12 signed symmetries of the local subcomplex.

An independent rational elimination treats the 27 target coefficients for $F$ and the 18 target coefficients for $U,D$ as 45 unknowns. It uses signed boundary matrices directly.

| Constraints | Rank | Augmented rank | Free parameters |
|---|---:|---:|---:|
| Chain equations | 36 | 36 | 9 |
| Chain and original shell amplitudes | 42 | 42 | 3 |
| Chain, original shell and apex exchange | 45 | 45 | 0 |
| Chain and both sets of shell amplitudes for all inputs | 45 | 46 | Inconsistent |

### 2.3 Why the symmetric map is a natural reference

The three $g_i$ have Gram matrix $9I_3-\mathbf1\mathbf1^\top$. Each has six unshared outer faces and two new internal faces. Adjacent new tops have opposite signs on their shared internal face. Also $\omega^\top g_i=0$. Thus
$$
\|(T_2F)_{\rm outer}\|^2=9/2+6\|\alpha\|^2,\qquad
\|T_2F\|^2=9/2+6\|\alpha\|^2+\sum_{i<j}(\alpha_i-\alpha_j)^2 .
$$
The outer-face displacement of an incoming state is the outer column multiplied by $h=y_F$. It vanishes exactly for $h=0$. No adjusted $\alpha$ can cancel an arbitrary nonzero $h$ while preserving the original shell.

**EXACT minimization.** Projection onto the 18 outer outputs includes the identity on those common inputs and the additional $F$ column. Its squared operator norm is $1+\|(T_2F)_{\rm outer}\|^2$. This lower-bounds $\|T\|^2$. The symmetric map attains $11/2$ by §3. It uniquely minimizes the worst-case support amplification within §1. This variational property supplies a mathematical reason to study the map. No native preference for this objective has been assumed.

## 3. The exact conservation surface

Define
$$
p=(u+d)/2,\quad \delta=(u-d)/2,\quad
D_r=\sum_i(r_{Ui}-r_{Di}),\qquad \gamma=\omega^\top y_{\rm outer},
$$
where $u,d$ and $r_{Ui},r_{Di}$ are coherent top amplitudes. The symmetric map gives
$$
z^+_{P_i}=p,\quad r^+_{Ui}=r_{Ui}-\delta,\quad
r^+_{Di}=r_{Di}+\delta,\quad y^+_{\rm outer}=y_{\rm outer}+h\omega .
$$
All other common amplitudes stay fixed. The new internal face amplitudes vanish for the symmetric map. Expanding the norms gives
$$
\boxed{\Delta_0=S_\mu^+-S_\mu^-=
\underbrace{p^2+4\delta^2-2\delta D_r}_{\text{tetrahedra}}
+\underbrace{\tfrac72 h^2+2h\gamma}_{\text{faces}} .}
$$
The face coefficient $7/2$ includes removal of $h^2$. The exact event test is $\Delta_0=0$. Both sets of shell amplitudes stay fixed at a conservative event precisely when $h=0$ and $p^2+4\delta^2=2\delta D_r$. If $\delta=0$ here then $p=0$. Otherwise the required neighbor contrast is $(p^2+4\delta^2)/(2\delta)$. This is a test on data already present, with no adjustable energy unit.

**Universal obstruction.** The local fundamental input $U+D$ has stock 2 and its forced image $P$ has stock 3. The closed unit fundamental cycle likewise has stock $600\to601$ for any degree-one graded chain map of these closed carriers. The only top cycles are multiples of the coherent sum and there are no four-chains. This second argument persists even if locality is relaxed. An all-state unit-stock isometry is impossible in that class.

**Spectrum and information loss.** In unit coordinates $\sqrt2 p$ contributes eigenvalue $1/2$ to $T^\top T-I$. The block on $(\sqrt2\delta,D_r/\sqrt6)$ is $\left(\begin{smallmatrix}2&-\sqrt3\\-\sqrt3&0\end{smallmatrix}\right)$ and the block on $(h,\gamma/\sqrt{9/2})$ is $\left(\begin{smallmatrix}7/2&3/\sqrt2\\3/\sqrt2&0\end{smallmatrix}\right)$. All remaining directions are null for this quadratic defect. Direct rational matrix ranks on the 71-dimensional input give
$$
\operatorname{spec}(T^\top T-I)=
\{-1^{[2]},\,0^{[66]},\,1/2,\,3,\,9/2\}.
$$
Brackets denote multiplicity. The map has rank 69 and two lost directions. The sharp amplification factor for stock is $11/2$. A scalar balance test alone cannot certify reversibility.

## 4. Exact feasibility beyond the symmetric choice

**DERIVED.** The three-parameter family gives an admission test for an arbitrary incoming state in §1. For each $i$ put
$$
k_i=p+r_{Ui}+r_{Di},\qquad
c_i=g_i^\top y_{\rm outer},\qquad
\ell_i=2\delta k_i-hc_i.
$$
Here $g_i$ is restricted to the outer faces in the contraction, equivalently extend $y_{\rm outer}$ by zero. Varying $\alpha_i$ adds $2\delta\alpha_i$ to all three top outputs in slot $i$ and subtracts $h\alpha_i g_i$ from the face output. Thus
$$
\Delta(\alpha)=\Delta_0+2\ell^\top\alpha+\alpha^\top K\alpha,\qquad
K=12\delta^2 I_3+h^2(9I_3-\mathbf1\mathbf1^\top).
$$
If $(h,\delta)\ne(0,0)$, then $K$ is positive definite. Its eigenvalues are $12\delta^2+6h^2$ on the common direction and $12\delta^2+9h^2$ on its orthogonal complement. Completing the square gives
$$
\alpha_*=-K^{-1}\ell,\quad E_*=\ell^\top K^{-1}\ell,\qquad
\boxed{\ \exists\alpha:\Delta(\alpha)=0\quad\Longleftrightarrow\quad
\Delta_{\min}=\Delta_0-E_*\le0\ } .
$$
The symbol $E_*$ denotes a possible reduction in support defect. It is not a physical energy. If both $h,\delta$ vanish, the defect is $p^2$ independently of $\alpha$.

**CANDIDATE selection.** When feasible and $E_*>0$, the correction closest to zero in the $K$ norm is
$$
\alpha_{\rm near}=\left(1-\sqrt{1-\Delta_0/E_*}\right)\alpha_* .
$$
This follows by mapping the ellipsoid to a Euclidean sphere in $K^{1/2}\alpha$. If $\Delta_0=0$ use zero. For $E_*=0$ and $\Delta_0<0$ with $K>0$, all points on the level ellipsoid tie. No direction has been selected there. A state-dependent choice produces a nonlinear event rule. Each selected matrix commutes with boundaries when its coefficients are held fixed for that event. This does not imply that a nonlinear procedure which recomputes the coefficients on a different input is itself a linear chain map.

### 4.1 Retesting the earlier reservoir claim

The three v0.3 §2.2 preparations start with all six neighbor amplitudes $+1$, $h=0$ and $u,d$ as below. The displayed excess is the output stock minus input stock. The full family was minimized independently of the earlier reset.

| Old $(u,d)$ | Symmetric excess | Least possible excess |
|---|---:|---:|
| $(\sqrt6,\sqrt6)$ | 6 | 6 |
| $(\sqrt6,-\sqrt6)$ | 24 | 20 |
| $(0,2\sqrt6)$ | 30 | $20-4\sqrt6$ |

All minima are strictly positive. For $\delta\ne0$ the minimizer has every component $-(p+2)/(6\delta)$, which subtracts $(p+2)^2$ from $\Delta_0$ in this test. The conclusion is stronger than failure of one preferred choice. The entire common-basis-preserving family in §1 fails to conserve support for those inputs. The original mechanism cannot be repaired for them by changing only the three exceptional columns.

## 5. Constructive controls and dynamical checks

The controls below were built algebraically to exercise the conservation and failure conditions. They are existence tests and supply no population law. Vertex and edge amplitudes vanish for the listed data. Arbitrary common lower-grade inputs leave the stock test unchanged, although derivatives of the test can change.

In the table a scalar neighbor entry repeats on all three neighbors. Write $Y=\partial(U+D)$ and specify the face state by $hF+y_{\rm other}$. All omitted amplitudes are zero. A lettered case is a separate preparation.

| Case | $(u,d)$ | $r_U$ | $r_D$ | $h$ | $y_{\rm other}$ | $\alpha_i$ for every slot |
|---|---|---|---|---:|---|---:|
| A | $(18,6)$ | 8 | 0 | 0 | $Y$ | 0 |
| B | $(0,12)$ | 0 | 5 | 0 | $Y$ | 0 |
| C | $(3,1)$ | $(4,4,3)$ | 0 | $-2$ | 0 | 0 |
| D | $(3,1)$ | 0 | $(3,2,2)$ | 2 | $-2\omega$ | 0 |
| E | $(3,1)$ | $1/2$ | $1/2$ | 0 | 0 | $-1/3$ |
| F | $(3,1)$ | $13/4$ | $13/4$ | 2 | 0 | $-1/3$ |

| Case | Face stock | Top stock including neighbors | Total | Outer amplitudes fixed |
|---|---:|---:|---:|---|
| A | $6\to6$ | $552\to552$ | 558 | Yes |
| B | $6\to6$ | $219\to219$ | 225 | Yes |
| C | $4\to18$ | $51\to37$ | 55 | No |
| D | $22\to0$ | $27\to49$ | 49 | No |
| E | $0\to0$ | $23/2\to23/2$ | $23/2$ | Yes |
| F | $4\to26$ | $587/8\to411/8$ | $619/8$ | No |

All six preserve the original shell. A transfers 72 units from the neighbors to the moving patch. B transfers 36 back to the neighbors. C and D show opposite changes of grade support, with compensation in the same local neighborhood. E and F require a nonsymmetric member for these inputs. Their symmetric excesses are 8 and 22. Their respective minima are $-1$ and $-25/12$, and the closest exact roots are rational.

### 5.1 A forward trigger can be tested

On the old Q169 flow use the **candidate** inward crossing of $\Delta_0=0$ from positive to negative. The derivative at a test point is $2\langle Tc,TA^-c\rangle-2\langle c,A^-c\rangle$. In A–D it is respectively $-72,-36,-10,-26$. In B the old upper top also has $u=0,\ u'=-3$. These values were obtained from full incidence dynamics and checked by a symmetric difference of the quadratic form along $A^-c$, which is exact for this polynomial.

Since $\|A^-\|_2\le12$ and $\|T^\top T-I\|_2=9/2$, the full fixed-map defect satisfies $|\Delta_0''|\le4(9/2)12^2 S_\mu$. The bound certifies that each of A–D has a unique inward zero for the specified site on $[-1/10^6,0]$. This establishes local reachability from a short earlier preparation. No rule establishing global first entry across all sites or a preferred event frequency is asserted.

The six cap values and their first derivatives agree across the event. This follows from unchanged old edges, $\partial T_3=T_2\partial$ and the cap rows of $T_2$. The 18 outer faces have a different property. For the symmetric map,
$$
[y_{\rm outer}]=h\omega,\qquad [y'_{\rm outer}]=-2\delta\omega,\qquad
\|[y'_{\rm outer}]\|^2=18\delta^2 .
$$
Indeed $y'=B_3z-B_2^\top x$ and the outer faces keep exactly the same edges. A and B preserve outer values while changing outer derivatives by squared norm 648. If outer amplitudes **and** slopes must match, then $h=\delta=0$ and conservation requires $p=0$. This leaves no nonzero moving top input. Continuity of the spatial readout at a time slice is weaker than dynamical invisibility.

### 5.2 Reversibility fails even at an inward crossing

For $h=0$ the outgoing difference $D_r^+=D_r-6\delta$ obeys
$$
8\delta^2+2D_r^+\delta-p^2=0 .
$$
For a nonzero $p$ there are two roots. Case B has $p=6,\ D_r^+=21$. The roots $-6$ and $3/4$ yield the two incoming states
$$
(u,d,r_U,r_D)=(0,12,0,5)
\quad\text{and}\quad
(27/4,21/4,27/4,-7/4),
$$
with each neighbor entry repeated three times and $y=Y$. Both have total support 225, identical full output, and inward slope $-36$. A reversible record on this restricted branch must distinguish the roots. A root bit is sufficient here given the site, the symmetric map and $h=0$. The additional cell-root condition distinguishes this particular pair. No general reverse controller follows.

For unrestricted $h$, let $\gamma^+=\omega^\top y^+_{\rm outer}$. Substituting the outputs into the balance yields
$$
8(\delta+D_r^+/8)^2+\tfrac{11}{2}(h-2\gamma^+/11)^2
=p^2+(D_r^+)^2/8+2(\gamma^+)^2/11 .
$$
At a positive right side, conservation alone leaves an ellipse of preimages for an output in the symmetric map's image. A binary branch label cannot resolve that continuous ambiguity.

## 6. Replay and disposition

**Constructor result.** All calculations were performed with integer incidence matrices, exact fractions or explicit quadratic radicals. Independent non-constructor review remains open. No empirical quantity was used for selection. Neither a public release nor a registry promotion was performed. This addendum and the bundled claim ledger preserve v0.3.

Extract the archive and run the following with Python 3.10 or newer. The constructor used Python 3.12.16 and the standard library.

~~~sh
python replay.py
~~~

| Program | Scope of the replay |
|---|---|
| joint.py | Original 1,200 alternative sites, 85,200 local input columns including vertices, 72,000 positive-degree boundary tests, one full 2,640-column global test, 852 signed local symmetry checks |
| classify.py | Direct rank and consistency tests, independent recovery of the symmetric columns, defect eigenvalue multiplicities and 125 rational map controls |
| prior_controls.py | Direct exact lower bounds in the three earlier test states using the basis $1,\sqrt6$ |
| events.py | Six explicit events, low-grade continuity, slopes, preimage collision and general feasibility checks |

The file joint_results.json includes the three exceptional columns for the representative face $(0,78,81)$ with apices $(84,87)$. Oriented basis tuples ascend and the stored integer columns have common denominator 2. All other input columns are identity inclusions. The three v0.3 helpers supply the carrier and orientation routines. The independent elimination reconstructs the transport coefficients directly using that geometry.

A deterministic generator with seed 204 produced 256 integer patch controls in $[-4,4]$ per input coefficient. Direct column contraction agreed with the defect polynomial at 768 test points. Of those 256 inputs, 175 were infeasible and 81 admitted exact roots. The latter included 80 quadratic radical roots and one rational root. The code pushes both radical components separately and checks stock, shell and the boundary relation. These are reproducible software checks. Counts depend on this constructed sample and carry no population interpretation.

### Versioned source register

- [UD project portal, current edition](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/), Papers I–III v1.1.1 and IV v0.1, consulted 18 December 2026. Supplied UD Coefficient Provenance Ledger v0.39, Q165–Q166, Q169–Q173 and Q177–Q179, SHA-256 1281aa8454013fbbdbcf8ada07af0aefe81014003f25a27f3929ad43afffae63. Governance proposal v1.0 §§1–5, SHA-256 8e9e8159fe2e5c4bdc234712e02db0151fc77f4a92c140372279a1e9717689a4.
- UD Cosmological Closure v0.3 §§1–3 and §6, archived 18 December 2026, SHA-256 3c009637d98cec73efde6defdd2c9c61cfdfe07b1d08f60a0ab0e7bb09f69000. The formulas and test cases here extend its six-neighbor model. Its old-only face transport and reservoir remain distinct objects.
- UD [600-cell and Hopf-sector assessment v0.1, declared carriers and quaternionic construction](https://github.com/ud-tetra/UD/blob/2eeca91844a381b4ac2d5b604aaaf59e853eff0c/docs/UD_600Cell_Hopf_Sector_Assessment_v0.1.md) and [600-cell reduced dynamics v0.1 §1](https://github.com/ud-tetra/UD/blob/2eeca91844a381b4ac2d5b604aaaf59e853eff0c/docs/UD_600Cell_Reduced_Dynamics_v0.1.md). Time orientation follows the switch-ledger convention used in v0.3.
- UD-Physics [boundary-fixed transport v0.1, objects and 2→3 rational map](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-state-transport/README.md), [switch support ledger v0.1, exact finite result](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-switch-ledger/README.md) and [interface audit v0.1, state and memory obligation](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-interface-defect/README.md). The present face column extends outside the original bipyramid.
- UD-Physics [symmetry transfer v0.1, typed transfer and exact obstruction](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-symmetry-transfer/README.md) and [local jump current v0.1, exact Hasse cut](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-local-jump-current/README.md). The result here uses a larger target patch and a discrete event map. It supplies no continuous local actuator.

**Decision.** Retain the three-parameter classification, boundary proof and feasibility predicate as scoped development results. Freeze any universal conservation or automatic reversibility claim. Reopen dynamical closure by testing whether an admissible balance crossing can be reached repeatedly under the native flow and whether a reverse event can distinguish the preimages using locally available data.
