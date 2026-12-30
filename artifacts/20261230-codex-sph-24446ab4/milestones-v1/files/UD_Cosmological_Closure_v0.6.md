# Active apex edges and the obstruction to repeated Pachner moves

**Unified Dynamics · Cosmological closure v0.6 · 18 December 2026**  
**Development amendment to v0.5 · Priority 99 and 97 · Physical Promotion = 0**

**RESULT.** The new edge can change the scale readout. Both active preparations give a larger edge norm squared than their unflipped controls halfway through the reference interval and a smaller one at the end. A pulse constructed using the known return time allows the reverse move. An ordinary pulse blocks it.

**Main theorem.** For the single-site v0.5 map, the regular conservative entries that ever reach any inverse image again at a positive time form a set of surface measure zero on the unrestricted entry surface. This also holds in the unrestricted face and tetrahedron sector. An imposed symmetry can confine a preparation to the exceptional set. We found **220 independent reflection-odd directions per tetrahedral variable** that preserve the cap data and the reference history. Thus reflection symmetry is sufficient for one part of the test and stronger than necessary.

| Finding | Status | Where to check |
|---|---|---|
| Initial jump in relative scale acceleration is $2/13$ for both active pulses | **EXACT conditional** | §2, unit generator and the specified $S_1$ |
| Active return exists at the reference dwell | **EXACT conditional**, inverse design | §3, certified time and linear timing equation |
| Natural selection of this pulse | **OPEN** | No event rule supplies its coefficient |
| Generic return fails under unrestricted regular entry data | **NO-GO** | §4, rank and dimension proof over all positive times |
| Six local imbalances fail every possible return through elapsed time 32 | **EXACT conditional** | §§5–6, integer interval exclusions |
| Six hidden perturbations retain a six-move schedule | **NUMERICAL** beyond the certified pair | §5, same two resolutions as v0.5 |
| Sustained expansion, stress–energy or cosmological clock | **OPEN** | §7 |

## 1. Frozen model and experimental question

The old carrier is the regular 600-cell boundary with counts $(120,720,1200,600)$. Arm only the pair sharing $F=(0,78,81)$, with apices $a=84,b=87$. After the $2\to3$ move the counts are $(120,721,1202,601)$. All shared basis columns stay fixed. A state is a real oriented chain $c=(v,x,y,z)$ of vertex, edge, face and tetrahedron coefficients, counted once per simplex. For signed boundaries $B_k$ and $B=\sum_k B_k$ use Q169 with the v0.5 orientation
$$
c'=A c,\qquad A=B-B^\top,\qquad S_\mu=\|c\|^2,\qquad
S_1=\|x\|^2,\qquad a_\star=a_0\sqrt{S_1/60},\quad a_0>0.
$$
The prime denotes **formal generator time**. The edge convention is the v0.2 §5 unique-edge sum, also obtained by sharing each edge equally among incident tetrahedra. The denominator stays fixed. Neither $S_\mu$ nor $S_1$ is assigned physical units.

The equatorial edges $(0,78),(0,81),(78,81)$ index slots $0,1,2$. Let $P_i$ be the new tetrahedron on edge $i$ and apex edge $ab$. Let $N_{Ui},N_{Di}$ be the two older neighbors across the upper and lower triangular caps at $i$. For each slot subtract lower from upper squared cap amplitude and center the three differences by their mean. The unique largest absolute centered value specifies slot $i$ and its sign $\sigma$. A tie disallows the event. Use the v0.5 branch $T_\alpha$ with $\alpha_i=\sigma/2$ and other entries zero. There are six labels.

The retraction $S_\alpha$ obeys $S_\alpha T_\alpha=I$. The forward balance is $G_\alpha(c)=\|T_\alpha c\|^2-\|c\|^2$. On the new side evaluate $G_\alpha(S_\alpha c^+)$. A return requires **both** this scalar balance and $c^+=T_\alpha S_\alpha c^+$. The latter tests four constraints from v0.5 §3.1. They require zero apex edge, two independent restrictions on the three internal faces, and equal unselected tops. Test the first strictly later zero with matching current label and nonzero derivatives on both branches, of either sign. No extra memory, event delay, state projection, radius of acceptance or other active site is introduced. A numerical error tolerance only checks computations.

### Reference data and time origins

On the face and tetrahedron sector write $y=B_3 w$, $K=B_3^\top B_3$, $w'=z$, $z'=-Kw$ in coherent top coordinates. Constants in $w$ have no face readout. The top block $M_\alpha$ of $T_\alpha$ transfers both variables by chain commutation. The old L42-1 start from v0.5 §5 is
$$
w=-e_{N_{U0}},\qquad z=e_{N_{U1}}+e_{N_{U2}},\qquad
w^\top K w+z^\top z=6.
$$
Here $e_T$ indicates a single tetrahedron. The replay re-certifies the first entry at $s_1\in(0.69789612245127,0.69789612245128)$ with label $(0,-1)$. The first reference return has label $(0,+1)$ and occurs after the dwell
$$
0.76066779528461<\tau<0.76066779528463 .
$$
Exact dyadic endpoints are in certified.json. **Elapsed time $t=0$ means the first entry**, with $t=s-s_1$. In particular the exclusion window $0<t\le32$ begins at the move. The separate six-move replay in §5 uses the original window $0\le s\le32$.

Additional states below are specified at the old side of entry. They can be prepared by integrating the old generator backward. For the gradient additions below this leaves all old-side marker and guard data unchanged. For the local odd disturbance only a short preceding old interval is needed, as justified in §5. The crossing is reached from that interval. We never force a reset at a specified time.

## 2. How the apex edge changes the readout

Put $L_\pm=B_{1,\pm}B_{1,\pm}^\top$, $d=e_b-e_a$ and $r=e_0-e_{78}$ on vertices. There is exactly one added edge, so $L_+=L_-+dd^\top$. Add a gradient $x=B_1^\top\psi$ and vertex state $v$. Since $B_2B_3=B_1B_2=0$ the two sectors evolve independently between jumps,
$$
\psi'=-v,\qquad v'=L\psi,\qquad S_1=\psi^\top L\psi .
$$
Use $\psi(0)=r$ and $v(0)=p$. The old and new gradients agree on common edges and $d^\top r=0$. Thus the forward zero-extension of $x$ is precisely the new gradient. The entry adds no support defect. The old face and tetrahedron guard is unchanged, including its slopes for this preparation.

Let $X(t)=x_{ab}(t)=d^\top\psi_+(t)$. For the same incoming state propagate a matched control that stays on the old carrier. Write $\Delta S_1=S_{1,+}-S_{1,-}$. At entry $\psi_+''-\psi_-''=-dd^\top r=0$. The old-edge positions, velocities and second derivatives therefore agree at that instant. Only the new edge contributes to the second derivative difference, through $X'(0)=-d^\top p$. Hence
$$
\Delta S_1(0)=\Delta S_1'(0)=0,\qquad
\Delta S_1''(0)=2(d^\top p)^2 .
$$

Take $g=(L_+-14I)d$. Exact graph arithmetic gives $d^\top d=2$, $d^\top g=0$, $g^\top g=18$, and $r^\top L_-r=26$. We compare $p=0$, $p=d$, and $p=d+\kappa g$. For either active choice
$$
\boxed{\Delta S_1''(0)=8,\qquad
\Delta(a_\star''/a_\star)(0)=\frac{8}{2\cdot26}=\frac{2}{13}.}
$$
This is the difference between two accelerations at entry. Its sign alone gives no sign for either absolute acceleration. For $p=0$ the reflection exchanging 0 and 78 fixes both apices and sends $r$ to $-r$. It commutes with both graph Laplacians. This enforces $X(t)=0$ and identical edge readouts until another event. It recovers the mechanism behind the inactive control in v0.5 §8.

## 3. A deliberately synchronized return

The solution on the new carrier is
$$
\psi_+(t)=\cos(t\sqrt{L_+})\,r-
\frac{\sin(t\sqrt{L_+})}{\sqrt{L_+}}p .
$$
Use the continuous value $t$ at eigenvalue zero. Let $H_u(t)=-d^\top\sin(t\sqrt{L_+})L_+^{-1/2}u$ with the same convention. The $r$ term vanishes in the apex observation. At the certified reference time the integer enclosures give
$$
-0.1781602296\le H_d(\tau)\le-0.1781602295,\qquad
0.6530868050\le H_g(\tau)\le0.6530868051 .
$$

**Inverse design.** We used the already known reference dwell to impose the scalar condition $X(\tau)=0$. Within this family it has the unique solution
$$
\boxed{\kappa=-H_d(\tau)/H_g(\tau)},\qquad
0.2727971659\le\kappa\le0.2727971660 .
$$
The exact quotient defines the input. A rounded coefficient generally fails exact return. The construction proves existence and exposes the information needed for timing. There is no claim that the local rule predicts this coefficient.

When $X=0$, deleting the edge preserves the gradient, fixes its other coefficients and costs zero support. The high-sector image, guard, marker and simple slopes are those certified in v0.5. No earlier reverse can occur since no earlier high-sector zero qualifies. Thus the designed state has an active edge during a certified $600\to601\to600$ history. With $p=d$ the charted reference return fails even though the high sector qualifies. The stronger exclusion through time 32 is proved in §6.

| Input $p$ | $X(\tau/2)$ | $\Delta S_1(\tau/2)$ | $X(\tau)$ | $\Delta S_1(\tau)$ | Return at $\tau$ |
|---|---:|---:|---:|---:|---|
| Zero control | 0 | 0 | 0 | 0 | Yes |
| Ordinary pulse $d$ | −0.529753 | +0.088037 | −0.178160 | −0.263245 | No |
| Designed pulse $d+\kappa g$ | −0.491563 | +0.024060 | 0 | −0.146921 | Yes |

Nonzero entries are rounded to six decimal places from outward enclosures. The comparison is within each row against its own no-flip control. The three inputs have different total support. At $\tau$ the designed edge has vanished while the other edges still carry a different aggregate support from the control. The sign of $\Delta a_\star$ follows that of $\Delta S_1$ because the square root is increasing. The enclosed figure and edge_samples.csv show numerical curves. Only the marked samples in those curves carry interval bounds here.

### Timing sensitivity for arbitrary vertex pulses

For each candidate time with these fixed high data, $X(t)=0$ imposes a linear condition on $p$. The functional is nonzero for every $t>0$. Here is a finite spectral proof. The exact cyclic dimension of $d$ under $L_+$ is eight. The monic annihilating polynomial in rank_results.json is verified by integer substitution and has no integer root between 0 and 26, the entire possible spectral range. All frequencies supported by $d$ are positive. If the sine operator killed $d$ at a positive time, all supported eigenvalues would be squared integers times the common factor $\pi^2/t^2$. Their sum is an integer, the negative second coefficient of the monic degree-eight polynomial. The factor would be rational, making every supported eigenvalue rational. Rational roots of a monic integer polynomial are integers, a contradiction.

The six high-sector balance functions are analytic before the next jump. Identically zero functions cannot pass the simple-slope requirement. All other candidate zero sets are countable. With fixed high data and $\psi(0)=r$, the pulses that can ever return therefore lie in a countable union of proper hyperplanes in the 120-dimensional velocity space. This is an additional, independent obstruction even if the high sector remains perfectly mirrored.

## 4. The generic obstruction on the full carrier

**Theorem — EXACT conditional NO-GO.** Fix this site, a forward label $\alpha$ and the v0.5 maps. Consider the smooth part of the old-side quadratic surface $G_\alpha=0$ in the 2,640-dimensional chain space. Intersect with the strict marker and crossing conditions. With respect to the induced surface measure, almost every such entry never meets **any** of the six forward images again at positive new-side time under uninterrupted Q169 flow. The same conclusion holds relative to the unrestricted face and top sector, dimension $599+600=1199$ after removing the constant potential. It concerns forward continuation after the jump. It does not preclude running a known history backward or recurring in a lower-dimensional preparation class.

### 4.1 Reduce the image test to two observations

Work first inside the high sector. For a label marking one slot, let $a$ be the difference of the two unmarked new top indicators. In this section $a,b$ denote these contrast vectors, separate from the vertex labels in §1. The top map $M_\alpha$ has image $a^\perp$ and sends constants to constants. On high states a new-side image is exactly
$$
a^\top w=a^\top z=0.
$$
Indeed the top equality tests $z$. For $y=B_3 w$, the three internal faces carry signed differences of the three central potentials. They are in the marked one-dimensional fan span exactly when the other two potentials agree. The new edge is already zero. Conversely the two equalities give preimages for $w,z$ by the top retraction.

For a prospective later label let $b$ be its unmarked contrast. Test $f=b^\top w(t)$ and $f'=b^\top z(t)$. Write $K=K_+$, $C=\cos(t\sqrt K)$ and $D=\sin(t\sqrt K)/\sqrt K$. The rows of this linear test on $a^\perp\oplus a^\perp$ are the restrictions of
$$
(Cb,Db),\qquad(-KDb,Cb).
$$
The constant-potential direction vanishes in both. Their rank gives a lower bound on the full image-test rank because the full domain contains these high states.

### 4.2 Rank at positive times

The connected new dual graph has integral symmetric Laplacian $K$ with spectrum in $[0,8]$, by the row absolute sum bound and positive semidefiniteness. For each contrast the ten vectors $b,Kb,\ldots,K^9 b$ are independent by rational elimination. The finer calculation in §5 gives cyclic dimension 27. Thus the contrast sees at least ten distinct positive eigenvalues. It is orthogonal to the constant zero mode.

**Rank zero is impossible.** It would require $Cb,Db,KDb$ all in $\operatorname{span}(a)$. If $Db\ne0$, then $a$ is an eigenvector, contrary to its computed cyclic dimension. If $Db=0$, every frequency on $b$ must have sine zero. The eigenvalues on its cyclic subspace are then integer squares times $\pi^2/t^2$. The subspace has a rational basis given by successive powers of the integral matrix. The trace of its restriction is positive and rational, so the common factor is rational. Each eigenvalue is then a rational root of an integral monic characteristic polynomial and hence an integer. Only eight positive integers lie in the spectral range. This contradicts the ten independent powers.

**Rank two holds except at isolated times.** For different unmarked pairs, $b$ is nonparallel to $a$ and both rows are independent already at zero. For the same pair choose $b=a$ up to sign. Let $u$ be the projection of $Ka$ into $a^\perp$ and $q=u^\top u>0$. Test the two initial columns $(u,0),(0,u)$. Their leading observation matrix is
$$
\begin{pmatrix}
-qt^2/2+O(t^4)&-qt^3/6+O(t^5)\\
-qt+O(t^3)&-qt^2/2+O(t^4)
\end{pmatrix}.
$$
Its determinant starts with $q^2t^4/12$. In either case some analytic minor is not identically zero. Its positive zeros are isolated and countable. The same ranks are available as lower bounds for the full linear test $(I-T_\beta S_\beta)\exp(tA_+)T_\alpha$ on incoming states.

### 4.3 Counting dimensions without counting uncountably many null sets

On the old high sector the guard splits into
$$
w^\top(M^\top K_+M-K_-)w+
z^\top(M^\top M-I)z .
$$
The two forms have respective ranks 2 and 3 for both signs at slot zero. Permuting slots preserves the ranks, as checked by the three signed-carrier reflections on coherent scalar tops. The first form kills constants. The joint rank is five, so the unrestricted form has rank at least five as well.

Let the incoming dimension be $n$. Away from the isolated minor failures, solve two independent linear image constraints using two pivot coordinates, leaving $n-2$ free coordinates and time. Restricting a quadratic form to codimension two drops its rank by at most four, since at most two rows and two columns are removed in an adapted basis. The balance therefore remains nonzero on every such fiber. Its zero set in the free coordinates and time has dimension at most $n-2$. At points with a nonzero free-coordinate gradient this follows from the implicit function theorem. At a zero gradient, some row of the restricted Hessian is nonzero. That gradient component itself defines a smooth hypersurface containing those singular points locally.

Use countably many local charts and project onto the incoming coordinates. Locally Lipschitz projection cannot increase this dimension. At exceptional times at least one linear constraint remains, and the same rank argument gives dimension at most $n-2$ even at each such fixed time. The finite union over labels still has zero measure on the regular $(n-1)$-dimensional balance surface. This proves the theorem. No assumption that random trajectories are uniformly distributed on that surface is made.

## 5. Which asymmetric states survive?

### 5.1 Exact invariant and unobserved subspaces

Reflect through the hyperplane swapping equatorial vertices 0 and 78. It swaps slots 1 and 2 and fixes both apices. In coherent top coordinates the old reflection has 330 even and 270 odd dimensions. On the odd space, the two old central tops and the two slot-zero neighbors vanish. For slot zero either sign acts on an odd top field by the same inclusion $J$ with zero new central tops. Define
$$
h=e_{P_1}-e_{P_2},\qquad
u=e_{N_{U1}}-e_{N_{U2}},\qquad
l=e_{N_{D1}}-e_{N_{D2}},\qquad
g_+=u+l,\quad g_-=u-l .
$$
These $g_\pm$ live on tetrahedra. The vertex vector $g$ in §2 is a separate object. Direct incidence gives, for every odd $v$ on the old tops,
$$
K_+Jv-JK_-v=-\tfrac12 h\,g_+^\top v .
$$
The code checks all 270 odd basis vectors for both label signs. Only the new central tops can receive the discrepancy, and the two affected neighbor sums have opposite signs.

Write $\mathcal K(q)=\operatorname{span}\{q,K_-q,K_-^2q,\ldots\}$. The replay constructs integer orthogonal bases by repeatedly applying $K_-$ and removing earlier directions, ending only at zero residual. The exact dimensions of $\mathcal K(g_+)$ and $\mathcal K(g_-)$ are 26 and 24. Every cross inner product vanishes. The new-side contrast $h$ has cyclic dimension 27.

| Subspace per old scalar top variable | Dimension | Consequence |
|---|---:|---|
| Reflection-even | 330 | Automatic equality of unmarked tops |
| Odd and orthogonal to $\mathcal K(g_+)$ | $270-26=244$ | Remains in the slot-zero image throughout a dwell |
| Odd and orthogonal to both cyclic spaces | $270-26-24=220$ | Also leaves all six observed cap amplitudes unchanged |

For the 244 directions the displayed identity intertwines both Laplacians along the whole evolution. Conversely an odd new trajectory with zero central contrast at all times has zero central components. The remaining equations are the old equations and their central forcing must vanish. Differentiating repeatedly gives exactly the orthogonality conditions on both $w$ and $z$. The full invariant image dimension in high states is consequently $2(330+244)-1=1147$. The subtraction removes the constant potential.

To preserve every cap for all time, the upper and lower odd neighbor contrasts must each vanish identically. This adds orthogonality to the other cyclic space. There are **440 real odd inputs**, 220 each for $w$ and $z$, that can be added to a mirrored history without changing its observed caps. Orthogonality between even and odd fields and the inclusion identity keep the support difference unchanged. The even history plus these odd additions has dimension $2(330+220)-1=1099$ before imposing the entry balance. These are dimensions of specified subspaces, not counts of physical states.

### 5.2 Positive and negative tests

**Visible disturbance.** At the old side of entry add $\epsilon u$ to $z$ only, using $\epsilon\in\{\pm1/16,\pm1/256,\pm1/4096\}$. The added top vector is odd, supported on old neighbors and transferred unchanged. The entry marker depends on faces, which are untouched. Orthogonality gives the same entry balance. The odd contribution to each first derivative vanishes since its initial potential is zero, and the mixed terms vanish by parity. The simple forward event is therefore retained in a sufficiently short old-side interval. We tested all three possible unmarked pairs on the new side. **None of the six inputs permits a reverse move anywhere in $0<t\le32$.** The exclusion applies to both signs at every slot and uses the image constraints before the guard.

**Hidden disturbance.** Use a signed six-tetrahedron orbit of the equatorial permutation group. In the sorted zero-based carrier order the nonzero entries are $+1$ at $0,570,573$ and $-1$ at $4,563,591$. This alternating vector changes sign under all three equatorial transpositions. It belongs to the 220-dimensional subspace by exact dot products. Apply the same six values of $\epsilon$ to its $z$ input. All preserve the reference pair. The full signed-chain test combines these disturbances with the designed active pulse. The local imbalance tests instead use the inactive gradient to isolate the image failure.

**NUMERICAL follow-up.** In a separate post-proof control with no active vertex pulse, transport the hidden perturbation backward from entry to the original start and rediscover all events. Each perturbed trace retained the six-move v0.5 two-way schedule through $s=32$. The largest observed time shift from the reference was below $1.28\times10^{-13}$. The largest discrepancy between $1/256$ and $1/512$ scans was below $2.07\times10^{-13}$. This numerical extension does not interval-certify events three through six. The algebra preserves any existing regular mirrored schedule in the declared domain.

## 6. Interval and numerical verification

### 6.1 Time bounds and arithmetic

The script bounds.py recomputes the first two high-sector legs using the inherited v0.5 Taylor certificate, including its signed slopes, marker and first-entry component error. It then starts the new computations from that first-entry box. The common integer scale is $S=2^{112}$. For a system $q'=p,\ p'=-Aq$ use $A=K_+$ in the high sector and $A=L_\pm$ in the gradient sector, with $(q,p)=(\psi,-v)$ in the latter. In this section $S$ is only an arithmetic denominator.

Generate jets by integer matrix actions and store coefficients in $t/32$. The spectral upper bounds are $\|K_+\|_2\le8$ and $\|L_\pm\|_2\le26$. The degree 380 and 630 polynomials use frequency bounds 3 and 6, respectively. The code checks
$$
10^4(32\omega)^{N+1}S<(N+1)! .
$$
To see why this suffices, every derivative of order $m\ge1$ is a combination of sine and cosine applied to the two initial vectors, with frequency powers at most $m+1$. Each high central vector used for the expansion has norm at most 325, each low basis vector at most 5 apart from the edge norm, and the displayed factor 10,000 exceeds the required prefactors. The zero mode has at most linear growth. The uniform Taylor tail is below one arithmetic unit. Coefficient flooring plus floor-Horner evaluation at a nonnegative dyadic point costs at most $2N+2$ units.

For high starting boxes with per-component radius $e/S$, the potential error grows by at most $\sqrt{601}(1+32)e/S$ and the velocity error by at most $\sqrt{601}(1+3)e/S$ via the exact spectral solution. The implementation uses $1100e/S$ for both. For the low basis endpoint boxes the conserved quadratic form gives component speed below 6 for each potential. Time uncertainty, Taylor error and flooring are included before dividing to enclose $\kappa$, and interval operations propagate the result through every edge square. The zero at the designed endpoint follows algebraically from the quotient, independently of enclosure width.

### 6.2 Continuous-time exclusions

**Ordinary pulse.** For the symmetric high sector only slot zero can be unique. On $0<t\le1/128$ the ordinary apex signal starts with slope $-2$ and has second derivative bounded by 12. The unforced $r$ component contributes zero there by symmetry. For the remaining interval the speed of this signal is bounded by 2 from the pulse energy. At each midpoint, either the apex interval excludes zero or the code evaluates both signed high guards over the box. The potential and top component speeds are bounded by 3 and 8 using high energy 6. A box is accepted only when a common zero is impossible. Subdivision covered the remaining window in 698 leaves, reaching depth 22.

**Local asymmetry.** For every candidate pair let $f=w_j-w_k$, $f'=z_j-z_k$. Both must vanish at an eligible return. For the slot-zero pair the mirrored contribution vanishes identically, so divide out the nonzero $\epsilon$. The unit odd solution starts with $f=f'=f''=0$, $|f'''|=2$ and $|f''''|\le64$. This excludes the first $1/128$ of positive time. The remaining two pairs have identical mirrored contributions and opposite odd contributions. Hence for each perturbation magnitude both signed tests cover both pairs and both signs of the disturbance.

On a test box of half-width $r_t$, let $F,V$ be midpoint estimates with error at most $E$. The energy bound gives $|f''|\le12$ since $\|e_j-e_k\|=\sqrt2$, $\|K_+\|\le8$ and the perturbed energy is $6+2\epsilon^2$ or 2 for the isolated unit odd solution. Either inequality suffices for exclusion,
$$
|V|>E+12r_t,\qquad\text{or}\qquad
|F|>E+r_t(|V|+E+12r_t).
$$
All other boxes are bisected. The shared odd test closed with 479 leaves. The six mixed tests closed with 352 to 365 leaves each. Every tested time is covered. The procedure returns failure if it cannot exclude a box by its depth limit. All detailed counts are in bounds_results.json.

### 6.3 Separate full-chain calculation

The 15 cases in chain_check.py use signed sparse matrix exponentials in 2,640 and 2,644 dimensions. The first high entry is independently propagated from the initial state. The low coefficient is recomputed from two full-chain apex responses at the reference time. This test uses the certified times. It independently checks propagation and the inverse action at those times. The maximum normalized state discrepancy was below $1.15\times10^{-13}$, the largest relative support discrepancy below $1.23\times10^{-13}$ and the maximum admitted image error below $8.64\times10^{-17}$. Rejected high states were propagated on the new carrier through elapsed time 32. No residual projection was used to force a return.

## 7. Disposition and next experiment

**Retain.** The exact jump and its conditional readout, the timing hyperplane, the single-site measure-zero result and the invariant subspace counts are scoped mathematical results. The two-way policy remains a candidate. Individual inversion, later return in forward time and the ability to reverse an observed trajectory are distinct statements. In particular a reversed trajectory starting away from the image can still retrace its path to the original event.

**Freeze.** Generic repeated returns under the current exact-image rule are excluded. So is unbounded growth at fixed positive unit support with $a_\star=a_0\sqrt{S_1/60}$. The bound $a_\star\le a_0\sqrt{S_\mu(0)/60}$ holds after any finite number of conservative moves. A transient change in a readout supplies no volume law, vacuum pressure, proper-time map or physical Friedmann equation. No physical promotion follows.

**Next test.** A lossless reverse of an arbitrary new state must account for four independent transverse coefficients. Test a local extension which keeps those coefficients as explicit, conserved data on the smaller side. The dimensional lower bound alone does not prove that a boundary-compatible, positive-metric, information-preserving rule exists. Require recovery of the present image map, test the six local disturbances, and reject any construction that silently discards the remainder or inserts a clock. Independently test whether a second nearby active site can absorb the missing directions using already available coordinates. Both branches change earlier hypotheses.

## 8. Replay and sources

Extract the ZIP. In its directory run the commands below with assertions enabled. The recorded environment was Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. The numerical illustration additionally used Matplotlib 3.10.8. It is optional for the tests.

~~~sh
python -m pip install -r requirements.txt
python replay.py
~~~

The replay verifies the manifest, repeats the v0.5 certificate, integer ranks, invariant-subspace calculations and interval exclusions, then runs the full signed-chain tests and the two-grid hidden controls. The numerical checks use tolerances. Run figure.py only on a working copy to regenerate the PNG and CSV, since graphics and floating samples can vary by environment. See ledger.csv for decisions and reopening conditions.

**Provenance.** This is a constructor result. The local construction protocol had SHA-256 3e03b96c3f70d86734bdbf53fbba4f224d57b4639c75d8d9f6f98971a6242df5. The previous event times and edge identity were known before the tests. The all-time dimension analysis and six-move hidden replay extend that initial protocol. There is no blinded physical test, independent non-constructor receipt, external publication or registry modification.

- [UD portal](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/), Papers I–III v1.1.1 and IV v0.1, consulted 18 December 2026 for project scope and the promotion boundary.
- Supplied UD Coefficient Provenance Ledger v0.39, Q165–166, Q169–173 and Q177–179, SHA-256 1281aa8454013fbbdbcf8ada07af0aefe81014003f25a27f3929ad43afffae63. CRL-2 subdivision proposal v1.0 §§1–2, SHA-256 8e9e8159fe2e5c4bdc234712e02db0151fc77f4a92c140372279a1e9717689a4.
- UD Cosmological Closure v0.5 §§1–6 and §8, marked map, four image constraints, mirrored preparation, reference pair and inactive edge control. Source ZIP SHA-256 e72f26b179ea1ed36480d906156c5c0e39d2b20507c32231442bb9db014a5e3b. All 25 manifest entries passed. The present package preserves the required helpers, original certified.json and environment pins.
- UD Cosmological Closure v0.2 §§5.1–5.2, gradient and curl separation and the edge-jump formula, archive SHA-256 075f0ea092227c2cb9a4f20e1024f0cb13eeda44d171b21ea6dfeb26bc08e401. Version 0.4 §§1–3, joint transport and support condition, archive SHA-256 87150061c2f10e9a150c39a84cbd99f54a46200bff720374888259f39afd9337.
- Pinned carrier background from the v0.5 register, UD [600-cell assessment v0.1, declared carriers](https://github.com/ud-tetra/UD/blob/2eeca91844a381b4ac2d5b604aaaf59e853eff0c/docs/UD_600Cell_Hopf_Sector_Assessment_v0.1.md) and [reduced dynamics v0.1 §1](https://github.com/ud-tetra/UD/blob/2eeca91844a381b4ac2d5b604aaaf59e853eff0c/docs/UD_600Cell_Reduced_Dynamics_v0.1.md).
- Pinned UD-Physics [interface defect v0.1, dynamical obstruction](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-interface-defect/README.md) and [symmetry transfer, obstruction and surviving channel](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-symmetry-transfer/README.md). The results here are derived for the extended map and explicit metric of v0.5. No earlier branch is overwritten.
