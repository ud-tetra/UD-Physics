# What determines a path weight at a change of triangulation?

**Unified Dynamics · Cosmological closure v0.10 · 28 December 2026**  
**Research addendum to v0.9 CC09-04, CC09-09 and CC09-11 · Physical Promotion = 0**

**RESULT** — Signed incidence determines an exact sum over walks on a given carrier. It also determines propagation along a specified sequence of admitted transfers. For the six-way tie, reflection and normalized nonnegative weights leave a triangle of possible distributions. Every point of this triangle can be obtained by vanishing reflection-symmetric perturbations of the same incoming preparation. Even the same mean and covariance of the perturbations can give distinct limiting weights.

**RESULT** — Pre-event sign compatibility is an affine equation in two signs. At a known contact it can isolate one pair. Two other contacts admit all four pairs despite identical incoming histories. Within the 16 fixed laws, two designed first-arrival times suffice to identify the law without measuring any outgoing amplitudes. These times are additional observations.

| Question | Finding | Status |
|---|---|---|
| Are fine-scale incidence walks weighted internally? | Signed products and factorial time factors follow from the generator | **DERIVED** |
| Does this prescribe weights of competing geometries? | Two free real parameters remain for the six-way tie under reflection symmetry and normalization | **NO-GO** for uniqueness under the tested premises |
| Can a constant linear combination conserve support for all inputs? | Neither the tagged construction nor the common simplex embedding passes the all-input test | **NO-GO** under §3 |
| Can incoming currents decide the sign? | The entire identical incoming chain history can admit four signs | **EXACT counterexamples** |
| Can a controlled event reveal the signs? | Two first times distinguish all 16 rules, with a lower bound of two in the declared experiment class | **EXACT conditional** |
| Are the sign law and a frequency or amplitude law derived? | Both require additional structure or evidence | **OPEN** |

**Cosmological consequence.** At this contact no constant nonnegative path weights can carry the mean edge support smoothly through derivative order four. Section 7 separates that finite result from the isolated stress test and from the closed FLRW comparison.

## 1. Model and scope

Use real oriented simplicial chains on the boundary of the regular 600-cell. Its original grade counts are $(120,720,1200,600)$. A site is an original triangle $X$. Its core consists of its two incident tetrahedra and its six other faces are the caps. The active complex replaces the core with three tetrahedra around the opposite apex edge. Its chain space $C_X$ has 2,644 coordinates and 601 tetrahedra. Two sites are linked if their cores are disjoint and meet across a cap. At each leg 18 neighbors compete.

Use ascending orientations, one unit weight per simplex and the v0.9-A time direction. With $B_k$ the signed boundary lowering degree by one, put $B=\sum_k B_k$, $L_X=B-B^\top$, $u=(v,x,y,z)$ and
$$
\dot u=L_Xu,\qquad S_\mu=\|u\|^2,\qquad S_1=\|x\|^2.
$$
Time is a dimensionless generator parameter. There is no external boundary. The closure tests use the v0.39 ledger Q165–166 and Q169–173. Stock apportionment Q177–179 gives no rule for sampling destinations. The earlier QT1 normalization proposal presupposes positive branch weights and leaves their amplitude and frequency laws open. Its branch terminology is historical context, with no identification of its weights with this new carrier.

For each site, order the equatorial edges lexicographically. Form the three differences $d_j$ of squared upper and lower cap coefficients using the ordered apices. A strict marker is the unique maximizer of $|3d_j-\sum_k d_k|$ together with its sign. Use the invertible chart from v0.7 §§1–2, 5 and v0.8 §1, in the frame of the shared cap $g$,
$$
U_X^g(c,m)=T_Xc+m_E E_X+m_Q Q_X+m_V V_X+m_H H_X.
$$
The old chain $c$ has 2,640 coordinates. The four decoded coordinates $m$ have grades $(1,2,2,3)$ and column Gram matrix $W=\operatorname{diag}(15,3,18,6)$. The internal fan sum $Q$ has boundary $E$. The cyclic contrast of the two unmarked moving and neighboring top triples $H$ has boundary $V$. The first apex in the frame belongs to $g$. The chart fixes its six cap readings. The code for the exceptional columns and inverse is in interface.py and certify_extension.py.

Read the source marker, decode $(c,m)$ and read the destination marker on $c$. For a link of class $h=|X\cap Y|\in\{1,2\}$ between original triangles, fix $s_h=(p_h,q_h)\in\{\pm1\}^2$. Then
$$
J_{XY}=U_Y^g(I\oplus\operatorname{diag}(p_h,p_h,q_h,q_h))(U_X^g)^{-1}.
$$
The two boundary pairs may be reversed independently. The class-1 and class-2 choices are independent and fixed across encounters in this study. There are 16 rules. The maps are chain maps at fixed labels. Their balance test is $g_J(u)=\|Ju\|^2-\|u\|^2=0$. Both markers must be strict, and the derivatives along incoming flow and along outgoing flow pulled through $J^{-1}$ must both be nonzero. The first strictly later eligible time wins. An initial zero is excluded. At a tie keep all destinations. No sign is changed during a run to favor a result.

## 2. Two different path sums

### 2.1 Fixed geometry and a specified history

**DERIVED.** Let the nodes be simplices of all degrees and connect incident simplices one grade apart. A step from $i$ to $j$ carries $(L_X)_{ji}=\pm1$. For elapsed time $s$,
$$
(e^{sL_X})_{ji}=
\sum_{n=0}^{\infty}\frac{s^n}{n!}
\sum_{i=i_0\to\cdots\to i_n=j}\prod_{k=1}^n (L_X)_{i_k i_{k-1}} .
$$
The zero-step term is the identity. Matrix multiplication gives the inner sum. The absolute row sums are at most 13 on these carriers, so the series is absolutely bounded entrywise by $e^{13|s|}$. Skew symmetry preserves the full norm. The signed sum is essential. On the six-way state, the order-eight coefficient before factorial division has $\ell^1$ norm 259,221, versus 177,525,913 when absolute step weights and absolute starting amplitudes are used. This compares two algebraic propagations. Neither quantity counts competing geometric outcomes.

For a specified admissible finite history with dwell durations $s_j$ and fixed labels the output is
$$
u_\pi=e^{s_nL_{X_n}}J_n\cdots J_1e^{s_0L_{X_0}}u_0,
$$
with a dwell exponential between consecutive jumps. Expansion gives an exact sum over incidence walks and transfer entries for that history. Duration and label selection generally depend on the input. Chain commutation applies to the transfers. It is not assumed for a dwell exponential.

### 2.2 Competing histories

Different destinations have different simplex bases. A sum of their vectors requires a specified space and identification. For a finite tree of histories a normalized nonnegative assignment $w(b\mid \pi)$ would give
$$
w(\pi)=\prod_{j}w(b_j\mid\pi_{<j}),\qquad
\mathcal F=\sum_{\pi\ {\rm leaves}}w(\pi)F_\pi(u_\pi).
$$
Summing children at each node proves normalization by induction. This construction presupposes the local weights. Choosing $F_\pi=S_\mu$ gives the initial stock for every such assignment because every admitted history preserves it. No frequency interpretation follows.

Alternatively retain separate, orthogonal copies of the terminal chain spaces and put amplitude $a_\pi$ on each output. On the actual balanced inputs, conservation of the direct-sum norm at a nonzero split is equivalent to $\sum |a_b|^2=1$. This is a statement about a chosen norm on a tagged space. No probability equals $|a_b|^2$ by assumption here. The original carrier is real. Complex coefficients would introduce further free phases.

### 2.3 Exact freedom at the six-way contact

Use the v0.9 §4.2 incoming state $u_*$ at $A=(0,78,81)$. In the frame of $g=(0,81,87)$ use
$$
c=e_{(0,81,87)}+e_{(78,81,87)},\qquad m=(1,2,3,4).
$$
The reflection $P$ exchanging 0 and 78 fixes $u_*$ as a signed chain. Its three destination orbits and post-contact edge rates are

| Pair | Representative | Reflected site | Class | $\dot S_1(0^+)$ |
|---|---|---|---:|---:|
| D | $(0,80,81)$ | $(78,81,116)$ | 2 | $60+2p_2$ |
| F | $(0,80,87)$ | $(78,87,116)$ | 1 | $60-2p_1$ |
| G | $(80,81,87)$ | $(81,87,116)$ | 1 | $60$ |

All six have the same grade supports $(0,15,176,96)$, total 287. Each reflected pair is related by an exact symmetry. No automorphism of the signed incoming state consistent with the rule can exchange the three pairs. The signed observables in v0.9 §4.2 separate them. Equivalently, a symmetry of the original geometric input must respect the identity link rule as well, under which the three rates are distinct.

**EXACT conditional.** For a normalized nonnegative law respecting the input symmetry, in the table's pair order,
$$
w=\tfrac12(d,d,f,f,r,r),\qquad d,f,r\ge0,\qquad d+f+r=1.
$$
Reflection fixes the equalities within each pair. It supplies no ratio between pairs. Section 4 constructs every such assignment by an explicit perturbation limit. The mean right edge rate is
$$
\overline{\dot S_1}=60+2p_2d-2p_1 f .
$$
For the identity signs, the possible range is $[58,62]$. Under the optional fixed-normalization readout $a=C\sqrt{S_1}$, the mean initial logarithmic rate lies in $[29/15,31/15]$. These are bounds in generator units at a common starting stock of 15. Averaging a logarithmic rate at later times requires a separate convention.

For the two-way reference, the reflection sends the incoming chain to its negative. If the **weight law is also even under global sign**, the two normalized weights must be $1/2$ each. Without that extra invariance signed data can distinguish them, as documented in v0.9 §4.1.

## 3. Tests of stronger closure conditions

These tests impose extra assumptions explicitly. They separate possible extensions from consequences of the contact test.

**Fixed tagged linear map on all input vectors — NO-GO.** Freeze the six destination charts at their contact labels. If $u\mapsto\bigoplus_b a_bJ_bu$ is an isometry on the whole source, any common vertex column forces $\sum_b|a_b|^2=1$. On the old face column of destination $b$, the squared norm under its own chart is $13/2$ and under every other chart it is 1. This gives $1+(11/2)|a_b|^2=1$ for every $b$, a contradiction. These test columns need not themselves meet a guard. The obstruction concerns extending the frozen linear maps to all inputs.

**One coherent output on the union of all destination simplex bases — NO-GO for a universal isometry.** Embed by zero on absent simplices. Every old edge and vertex is common and its column is fixed. A linear superposition acts there by the common scalar $\sum a_b$, of modulus one for an isometry. The deleted source edge $(84,87)$ must therefore map orthogonally to all old edges. The only remaining possible edge rows are the six new apex edges. None touches 84. Their boundary cannot reproduce the nonzero component at vertex 84 required by chain commutation. This argument also covers complex coefficients in this embedding.

**One coherent output just on the actual tie.** For the same embedding the six balanced vectors are linearly independent for all 16 rules. A genuine convex mixture strictly loses squared norm by
$$
\left\|\sum_i w_i y_i\right\|^2
=287-\sum_{i<j}w_iw_j\|y_i-y_j\|^2 .
$$
Signed coefficients yield a different result. Let $Z_D,Z_F,Z_G$ be the three averages of reflected output pairs. Imposing $\sum \beta_i=1$ preserves their shared cap coefficient. The Gram matrix of the $Z_i$ is positive definite. Their squared lengths are $598/4,598/4,582/4$, all below 287. For the identity rule the matrix is
$$
\tfrac14\begin{pmatrix}598&-82&-62\\-82&598&-62\\-62&-62&582\end{pmatrix}.
$$
On the affine plane $\sum\beta_i=1$, the positive quadratic form grows without bound along every nonzero direction. Its level 287 is therefore a nonempty ellipse. Even with the cap coefficient and the norm fixed, this proposed common-space merge allows a continuum of signed solutions. The union is an accounting space. It has no derived single successor generator.

**Stronger continuity at a jump.** Before contact $\dot S_1=60$. Asking for continuity of its weighted mean would impose $p_2d=p_1f$. Equal lower signs leave a line $d=f$. Opposite signs force $d=f=0$. Requiring the same weighted mean of $\|L_Xu\|^2$ too is impossible. Its incoming value is 1,083, while every successor satisfies $M_1=1081+2(\dot S_1-60)$. Also $\|L_X^2u\|^2$ drops from 5,215 to at most 5,201 on every branch. Even the common edge $(0,84)$ drops from support 1 to 0 on all six. The fixed-complex continuity formulas do not make these quantities continuous across changes of the generator.

## 4. A finite first-contact proof

### 4.1 Six independently adjustable guard values

Let $d_i$ in this section denote signed unit vectors on old edges, distinct from the cap differences of §1. The table gives the nonzero entry, its reflected partner, and the derivative of the balanced guard on the incoming orbit at $u_*$. The order of the signs is $(++,+-,-+,--)$.

| Pair | $d_i$ | $d_{Pi}=P d_i$ | Incoming slopes for either member |
|---|---|---|---|
| D | $+e_{80,87}$ | $-e_{87,116}$ | $38,62,34,58$ |
| F | $+e_{79,80}$ | $+e_{113,116}$ | $28,64,32,68$ |
| G | $-e_{80,104}$ | $+e_{104,116}$ | $78,18,78,18$ |

The directions are found by restricting each destination's decoded lower column to old edges and looking for a row unused by the incoming edge vector and every other destination. There is one such row for each of these six sites. The 18 restricted destination columns, together with the incoming edge vector, have rank 19. For every fixed destination chart and local sign at each of the 18 sites,
$$
J_b d_i=d_i,\quad \langle u_*,d_i\rangle=0,\quad
\langle J_bu_*,d_i\rangle=p_{h(b)}\,{\bf 1}_{b=i}.
$$
The subscript $b$ here also carries the chosen label and sign. Thus with $r_b=0$ off the six sites,
$$
g_b\left(u_*+\sum_i r_i d_i\right)=g_b(u_*)+2p_{h(b)}r_b .
$$
This is exact at the contact plane. A perturbation applied at an earlier time propagates, which requires the bounds below.

### 4.2 Exclusion of earlier competitors

Prepare at $-\delta$, with $\delta=2^{-30}$. For a representative $i$ choose $r=\eta(d_i-\alpha d_{Pi})$, where $\eta=\pm1$ and $\alpha=1$ or 2. For any $0<\epsilon\le\delta$, the uninterrupted trajectory is
$$
u_\epsilon(s)=e^{sL_A}u_*+\epsilon e^{(s+\delta)L_A}r,\qquad -\delta\le s\le0 .
$$
Only a local edge perturbation has been added at preparation. There is no impulse at contact. There are $18\cdot6\cdot4=432$ fixed guard tests, including every possible destination label. At $u_*$ the defects are zero on 304 tests and $+6,-6$ on 64 each. All 304 zero tests have absolute incoming derivative at least 4. The six strict sites have positive slopes at least 18, with absolute reverse-guard slope at least 2. The other twelve sites start with tied markers. No assumption is made about their markers after perturbation.

**Bounds.** By skewness, $\|L\|\le13$, $\|u_*\|<17$ and $\|r\|\le3$ give
$$
\|u_\epsilon(s)-u_*\|\le224\delta,\qquad
\|u_\epsilon(0)-(u_*+\epsilon r)\|\le39\delta\epsilon .
$$
In the common simplex union write $J=I+\Delta$, with $I$ the source inclusion. For $G_J=J^\top J-I_{\rm source}$ use $\|G_J\|\le2\|\Delta\|_F^2+1$. The largest computed upper bounds are $1670/9<186$ forward and $1204/9<134$ in reverse on the six strict sites. Hence $\|J\|<14$. The source decoder norm is at most $1+\sqrt{49}=8$ by its exceptional columns. The norms in each quadratic comparison sum to less than 35, since all reference norms are at most $\sqrt{287}$ for the source and strict balanced outputs, and the deviations are bounded by $14\cdot224\delta$ there. The decoded reference for the six strict sites also has norm below 17.

| Quantity controlled | Upper bound on variation |
|---|---:|
| Each source or strict decoded marker component, integer margin at least 1 | $2\cdot35\cdot8\cdot224\delta<1$ |
| Forward guard, all labels | $186\cdot35\cdot224\delta<1$ |
| Forward derivative, all labels | $26\cdot186\cdot35\cdot224\delta<1/16$ |
| Reverse derivative at mapped states for the strict sites | $26\cdot134\cdot35\cdot14\cdot224\delta<1$ |
| Endpoint guard error relative to the contact-plane identity | $186\cdot35\cdot39\delta\epsilon<\epsilon/4096$ |

These bounds use the quadratic difference inequality $|v^\top Gv-w^\top Gw|\le\|G\|(\|v\|+\|w\|)\|v-w\|$. For the derivative replace $G$ by $L^\top G+GL$. The centered marker components sum to zero. Their unchanged strict sign pattern preserves the uniquely largest absolute component.

**EXACT conditional.** The unique first destination is $i$ if $p_{h(i)}\eta=1$, otherwise $Pi$. Let $c_*=1$ in the first case and $c_*=\alpha$ in the second. Write $\sigma$ for the positive slope in the table. The normalized advance $a_*=-s_{\rm first}/\epsilon$ satisfies
$$
\frac{2c_*-1/4096}{\sigma+1/16}\le a_*\le
\frac{2c_*+1/4096}{\sigma-1/16}.
$$
Every interval lies strictly between $1/1000$ and 1. Indeed the driven winner has a positive endpoint value and a strictly positive derivative. Integrating backward gives opposite signs at the enclosing times, allowing endpoint equality. Its partner has negative endpoint and positive derivative. Every undriven zero guard has advance at most $(1/4096)/(4-1/16)<1/1000$ if it has a root. All nonzero guards stay away from zero. This excludes preemption even by a previously tied marker that becomes strict. The reverse derivative test also passes. The result covers the 48 combinations of representative, relative size, orientation and local signs, independently of the other class's signs.

**Second calculation.** At $\epsilon=\delta$, check.py propagates both pieces of the incoming state to bracket endpoints by degree-four integer Taylor sums. Skewness gives a norm remainder $R=18(13\delta)^5/5!$ and guard error at most $186(36+R)R$. All 48 winning guards change sign in the smaller interval $2c_*/\sigma\pm2^{-26}$ in normalized advance. The central fraction is a small-window limit as $\epsilon=\delta\to0$. It is not asserted as the exact finite root.

### 4.3 The distribution is not identified even by two perturbation moments

**EXACT counterexamples.** Set $\alpha=1$. Choose the pair $i$ externally with masses $w_i=(d,f,r)$ and each orientation with conditional probability $1/2$. The perturbation distribution is invariant under $P$, which reverses each difference. The selected pair is always the chosen one, with its members equally likely regardless of the transport signs. Taking $\epsilon\to0$ realizes every point of the triangle in §2.3 at the same limiting preparation. In particular a destination distribution that puts unit mass on the unique first site at every nearby untied preparation cannot be continuous at this tie. Two different sequences have different point-mass limits.

For strictly positive masses set $v_i=d_i-d_{Pi}$ and take $\epsilon_i=\lambda/\sqrt{w_i}$, where $0<\lambda\le\delta\min_i\sqrt{w_i}$. The perturbations have mean zero and covariance
$$
\sum_i w_i\epsilon_i^2v_i v_i^\top=\lambda^2\sum_i v_i v_i^\top .
$$
Choose the same $\lambda$ for both examples. Since the first roots tend to zero and the winner's chart stays fixed, the limiting mean right derivative for identity signs follows from §2.3.

| Pair masses $(d,f,r)$ | Squared perturbation scales divided by $\lambda^2$ | Limiting mean $\dot S_1$ |
|---|---|---:|
| $(1/2,1/3,1/6)$ | $(2,3,6)$ | $181/3$ |
| $(1/3,1/2,1/6)$ | $(3,2,6)$ | $179/3$ |

Thus even equal first and second moments at preparation do not imply equal destination weights. Neither of these external laws is proposed as a microscopic distribution. This result concerns a particular symmetric tie, consistent with the exceptional-set analysis in v0.8. It does not require ties to have positive measure on the full incoming space.

## 5. What incoming information can determine

### 5.1 Sign compatibility at a specified contact

Decode the incoming state in the known link frame. Write $T=T_Yc$, $L_1=m_EE_Y+m_QQ_Y$ and $L_2=m_VV_Y+m_HH_Y$. The column Gram matrix gives $\langle L_1,L_2\rangle=0$. The four balance tests reduce to
$$
g_{pq}=d_0+p\ell+q h_0,\qquad
d_0=\|T\|^2+m^\top Wm-\|u\|^2,\quad
\ell=2\langle T,L_1\rangle,\quad h_0=2\langle T,L_2\rangle .
$$
The lookup value is $-d_0$ among $\pm\ell\pm h_0$. If both coefficients are nonzero and their magnitudes differ, all four sums differ. Equal nonzero magnitudes make the middle value double. One zero coefficient doubles both possible values. If both vanish all four pass exactly when $d_0=0$. A missing value rejects all signs. This is a sufficient summary for balance at fixed labels. First-arrival, marker and derivative checks are still required.

**Eight exact examples.** For a designated $(p_0,q_0)$ set $m=(1,2,3,1)$, $c_0=e_g+3e_{(0,84)}$ and use
$$
\begin{aligned}
c_D&=c_0+p_0 e_{(0,77)}+2q_0 e_{(0,77,80,85)},\\
c_F&=c_0-p_0 e_{(79,80)}+2q_0 e_{(0,79,80,85)} .
\end{aligned}
$$
Use $U_A^g(c_Y,m)$ at time zero and prepare by backward evolution to $-2^{-14}$. All have stock 204 and $(d_0,\ell,h_0)=(6,-2p_0,-4q_0)$. Their four defects are $0,4,8,12$ in some order. Only the designated signs give zero. Two other strict sites have defect 6 and 15 sites have tied markers. Both slopes pass. The order-ten Taylor test of v0.9 §5.1 in guards.py excludes every earlier competitor. These inputs were constructed to isolate compatibility. A rule with different signs can simply have no contact there. Knowing a contact occurs is an additional premise.

### 5.2 Worst case for prediction

For each $Y=D,F$ the v0.9 §3 control uses $m=(0,2,3,4)$ and
$$
c=e_g+e_{(0,81)}+e_{(0,84)}+
\sum_{t\in{\rm core}(A)}s_t e_t-\sum_{t\in{\rm core}(Y)}s_t e_t ,
$$
with coherent fundamental-cycle signs $s_t$. The common incoming history for that test is $e^{sL_A}U_A^g(c,m)$ for $-2^{-14}\le s\le0$. At the unique first site the stock is 278, $(d_0,\ell,h_0)=(0,0,0)$ and all four signs are eligible with distinct outputs. The three cap edge and two incident top currents are $(2,0,0,2,2)$ under v0.9-A, on both sides for each sign.

**NO-GO for unique pre-event inference within the 16-law family.** The incoming trajectory is identical across these four alternatives, including every incoming internal face and adjacent tetrahedron. Any deterministic function of that trajectory has the same value on the four alternatives. Even knowing the first site and time does not remove the ambiguity on these controls. A new rule could prescribe an answer, but the existing observations cannot identify which law applies.

**Minimum additional information.** For one arbitrary local pair a side variable that resolves every possibility on the ambiguous input must have at least four distinguishable values. A four-valued rule index suffices. This is two bits of worst-case fixed-length information. Two independent classes require 16 values or four bits for the full law when both controls are used. This is an identification bound without a prior, not a count of missing dynamical fields. It does not imply a new physical register.

## 6. A minimal experiment using only first-arrival times

On two fresh, known preparations use §4.2 with $\epsilon=\delta$, $\alpha=2$, $\eta=+1$. Perturb D in one preparation and F in the other. Observe only the first elapsed time $\tau$ from preparation, with $a_*=(\delta-\tau)/\epsilon$. The table gives the centers of the certified intervals of radius $2^{-26}$ in $a_*$. No destination, outgoing amplitude or outgoing current is used.

| Input | Class read | $++$ | $+-$ | $-+$ | $--$ |
|---|---:|---:|---:|---:|---:|
| D | 2 | $1/19$ | $1/31$ | $2/17$ | $2/29$ |
| F | 1 | $1/14$ | $1/32$ | $1/8$ | $1/17$ |

Even the wider bounds in §4.2 leave pairwise gaps greater than $2/1024$ within each row. An absolute elapsed-time error below $\epsilon/1024$ per observation suffices with exact preparation and a known generator time scale. Combining the two observations separates all 16 rules.

**Lower bound.** For a single fixed preparation and one uninterrupted incoming leg, the first eligible time for class 1 is a function $f(s_1)$ of its four sign pairs alone. The class-2 time is $g(s_2)$, independently. Permit infinity for no hit. The observed minimum lies in the union of two sets of at most four values. It cannot encode all 16 laws. Thus two first-time observations are necessary and sufficient within this experiment class. A different observation model, extra inputs or a state-dependent law changes that conclusion. Observing an arrival is evidence about the rule. It cannot cause or predict that same arrival without an already specified rule.

## 7. Consequences for stress and closed spatial curvature

### 7.1 What the live interface can supply

**CANDIDATE local tensor.** The v0.2 §§1–2 isolated bipyramid test is a different model from the coupled, globally balanced transfer in §§1–6. It uses a single $2\to3$ flip with an explicit reverse control. Under signature $(-+++)$, zero shift, lapse $N>0$ and slice metric $h$, a symmetric extension of a specified spatial block requires
$$
T_{\tau\tau}=N^2\rho,\qquad T_{\tau i}=-Nj_i,\qquad T_{ij}=\Pi_{ij},
\qquad p=\tfrac13 h^{ij}\Pi_{ij}.
$$
The spatial block alone leaves the density and three flux components free. Vacuum form requires $j=0$ and $\Pi=-\rho h$. The original two-packet spatial formula is not identified with the following construction.

Take Cartesian unit conventions, $N=1$, origin at the bipyramid center, simplex barycenters $r_\sigma$, energy $e_\sigma=E_*u_\sigma^2/2$ and point mass $\delta_r$. Use a closed isolated domain on each smooth leg and a vanishing energy dipole for these symmetric tests. A symmetric tensor in contravariant components is
$$
\begin{aligned}
T^{00}&=\sum_\sigma e_\sigma\delta_{r_\sigma},\\
T^{0i}=T^{i0}&=\sum_\sigma e'_\sigma r_\sigma^i\int_0^1\delta_{\lambda r_\sigma}\,d\lambda,\\
T^{ij}&=\sum_\sigma e''_\sigma r_\sigma^i r_\sigma^j\int_0^1(1-\lambda)\delta_{\lambda r_\sigma}\,d\lambda .
\end{aligned}
$$
Primes denote generator derivatives in this test. The segment routing and energy unit are additional assumptions. Applying $r\cdot\nabla\delta_{\lambda r}=-\partial_\lambda\delta_{\lambda r}$ gives weak conservation on each leg by zero total energy derivative and zero dipole acceleration. At the switch, joining the legs with no separate surface term gives $\partial_\mu T^{\mu\nu}=[T^{0\nu}]\delta(s)$, where brackets mean after minus before. Total conservation across the event requires a compensating source or an explicit surface contribution. This construction permits neither an inference of causal transport nor a calibrated energy from support.

**EXACT controls.** Let $U,D_{\rm top}$ be the two positively oriented old tops and $F_3$ the sum of the three new ones. The v0.2 forward map sends each old top to $F_3/2$. For amplitude pair $(u,d)$ this gives $\Delta E/E_* =3(u+d)^2/8-(u^2+d^2)/2$. The Cartesian volumes are $(3/2,3/2)\to(1,1,1)$. Both totals are 3. The reverse control maps $F_3$ to $U+D_{\rm top}$ and loses $E_*/2$. It cannot reconstruct the erased difference.

| Input | Output | $\Delta E/E_*$ | Spatial trace ratio $\bar p/\bar\rho$ before | After |
|---|---|---:|---:|---:|
| $U+D_{\rm top}$ | $F_3$ | $1/2$ | $53/144$ | $31/108$ |
| $U-D_{\rm top}$ | zero | $-1$ | $35/144$ | undefined |

The nonzero snapshots are anisotropic. The integrated stress can also be obtained without radial routing as $\tfrac12\partial_s^2\int r^i r^j T^{00}\,d^3r$ by two integrations by parts with vanishing exterior flux and traction. The replay compares the moment with a separate incidence contraction and checks 840 weak test identities. A single state-independent payment proportional to the supplied dimensionless $49/36864$ cannot have both signs. A state-dependent environment remains open. A change in tetrahedron count alone does not supply volume work in this chart.

### 7.2 Closed normalization

**DERIVED in the GR comparison only.** Choose a unit round $S^3$ in addition to topology, $a=a_0\sqrt{S_1/60}>0$, $dt=N\,ds$, $H=(\partial_t a)/a\ne0$ and $q_{\rm dec}=-(\partial_t^2a)/(aH^2)$. Set the speed unit to one. Use constant $G_{\rm eff}>0$, dust plus vacuum and no additional radiation or separately counted cosmological constant. The critical denominator is $3H^2/(8\pi G_{\rm eff})$. Then
$$
\chi=\frac{1}{a^2 H^2}>0,\qquad \Omega_k=-\chi,\qquad
\Omega_m+\Omega_\Lambda=1+\chi,\qquad
q_{\rm dec}=\tfrac12\Omega_m-\Omega_\Lambda .
$$

| Choice at one epoch | $\Omega_m$ | $\Omega_\Lambda$ | $q_{\rm dec}$ |
|---|---:|---:|---:|
| Supplied flat reference | $5/16$ | $11/16$ | $-17/32$ |
| Closed, keep composition $5:11$ | $5(1+\chi)/16$ | $11(1+\chi)/16$ | $-17(1+\chi)/32$ |
| Closed, impose the flat value of $q_{\rm dec}$ | $5/16+2\chi/3$ | $11/16+\chi/3$ | $-17/32$ |

The last row is an inverse constraint. Keeping both original critical fractions and $q_{\rm dec}$ would require an additional contribution of $\Omega_X=\chi$ with zero acceleration term, hence $w_X=-1/3$ for a single perfect fluid. No such component has been derived. Treat the ratio as a composition hypothesis at one epoch only. If the shares persist during expansion and total energy is conserved, the matter exchange in $\partial_t\rho_m+3H\rho_m=Q_m$ must satisfy $Q_m=(165/256)H\rho_{\rm tot}$ by differentiating $\rho_m=(5/16)\rho_{\rm tot}$. The constant trace supplies no such dimensional rate. The scale anchor and tick-to-duration map remain open. A consistent time reparametrization leaves $H$ unchanged.

### 7.3 New test at the six-way transfer

**EXACT for the finite branch family.** Set $z=p_2,-p_1,0$ on D, F, G respectively, including their partners. In this subsection $z$ is a scalar sign label. Let $S=S_1$. At contact the generator derivatives are

| Side | $S$ | $S'$ | $S''$ | $S'''$ | $S^{(4)}$ |
|---|---:|---:|---:|---:|---:|
| Incoming | 15 | 60 | $-50$ | $-1488$ | 1784 |
| $z=+1$ | 15 | 62 | $-42$ | $-1576$ | 1448 |
| $z=-1$ | 15 | 58 | $-58$ | $-1400$ | 2152 |
| $z=0$ | 15 | 60 | $-50$ | $-1488$ | 1848 |

For each of the 24 labeled outputs and the incoming state, junction.py computes derivatives by repeated full skew action and separately by
$$
x'=B_2 y-B_1^\top v,\qquad
x''=-(B_1^\top B_1+B_2B_2^\top)x .
$$
The latter follows from boundary nilpotency. The program constructs the lower and upper incidence operations directly and compares each edge derivative before the Leibniz contraction $S^{(j)}=\sum_i {j\choose i}\langle x^{(i)},x^{(j-i)}\rangle$.

**NO-GO for a smooth weighted continuation.** Fix nonnegative history weights at the event for the first uninterrupted dwell. Write $\mu=\mathbb E z=p_2d-p_1f$ and $\nu=\mathbb E z^2=d+f$. For the mean stock the successive jumps are
$$
[\bar S']=2\mu,\quad [\bar S'']=8\mu,\quad
[\bar S''']=-88\mu,\quad [\bar S^{(4)}]=64-352\mu-48\nu.
$$
Either the first derivative jumps or $\mu=0$ and the first three derivatives match, while
$$
16\le[\bar S^{(4)}]=64-48\nu\le64 .
$$
The lower endpoint is attained by equal D and F masses with equal lower signs. The upper endpoint is attained by all mass on G. No such mean is $C^4$ through this contact. Neither is $a_0\sqrt{\bar S/60}$ with fixed positive $a_0$, since its square recovers $\bar S$ up to a constant. A common smooth positive lapse does not remove this obstruction. This excludes a universally smooth continuation for these premises. A finite-order junction, a different readout or time-varying reweighting is outside the result.

**DERIVED junction test.** With a common continuous lapse of value $N_*$, $H_-=2/N_*$ and $[H]=z/(15N_*)$. If the standard closed FLRW Einstein equations are imposed distributionally, a branch with $[H]\ne0$ requires a pressure term $-[H]\delta(t-t_*)/(4\pi G_{\rm eff})$ from $\partial_t H=1/a^2-4\pi G_{\rm eff}(\rho+p)$. The Friedmann density has a step and no delta for continuous positive $a$ and finite one-sided $H$. A bounded dust-plus-vacuum stress alone cannot supply the pressure impulse. Only G and its reflection pass the no-impulse condition **per branch**. That restriction still leaves the fourth-derivative jump of 64. It is an extra GR matching assumption, not a selection by incidence.

Averaging the branch equations is different from applying an equation to the mean stock. If $\mu=0$ then
$$
\mathbb E H_+=H_-,\qquad
\mathbb E H_+^2-H_-^2=\frac{\nu}{225 N_*^2}.
$$
Because the curvature term is common at contact, demanding both continuous mean $H$ and continuous mean Friedmann density also forces $\nu=0$. This is a conditional restriction on nonnegative weights.

With a constant lapse, the regular one-sided $q_{\rm dec}=1-2SS''/(S')^2$ is $17/12$ before contact and respectively $1276/961,44/29,17/12$ for $z=+1,-1,0$. These are local, decelerating model states. They provide no identification with the reference epoch or a measured deceleration. A variable lapse contributes $2SN'/(NS')$ to the formula. The fixed 601-tetrahedron dynamics produce no net cell growth. Physical pressure, proper duration, a unique cosmological ensemble and an autonomous expansion law remain **OPEN**.

## 8. Evidence, provenance and decisions

### Reproduction

Use Python 3.12.16 with assertions enabled. The recorded environment used NumPy 2.3.5 and SciPy 1.17.0. After extraction, from the package directory run

~~~sh
python -m pip install -r requirements.txt
python -B replay.py
python -B replay.py --full
~~~

The default verifies the payload manifest and source hashes and regenerates the local stress test and five new result files in a temporary directory. The full mode also recomputes the v0.9 current, guard and branch calculations. Computational checks are local after dependency installation. Exact tests use integer and rational arithmetic on the inherited finite carrier. Floating construction of the original geometry is inherited. The contact tests check its resulting incidence data.

| Files | Purpose |
|---|---|
| paths.py, paths.json | Gather and scatter walk expansions to order eight, 240 exceptional-column commutations, Gram matrices and weight examples |
| race.py, race.json | Simultaneous eligibility, marker margins, slope bounds and 48 first-hit intervals |
| check.py, check.json | Separate degree-four propagation at 96 bracket endpoints using the same chart data |
| contact.py, contact.json | Two ambiguous controls and eight conditional inversions |
| junction.py, junction.json | Two calculations of the edge derivatives on 25 states and tests of the comparison identities |
| patch02.py, patch02.json, patch02.sha256 | Byte-preserved v0.2 interface test and results under distinct names, plus the shared verifier hash |
| parent.sha256, v09_constructor_replay.txt | Unchanged subset of 23 v0.9 files and the separate v0.9 default replay receipt |
| protocol.md, extra.md, matching hashes | Local calculation plan and amendments after seeing the columns |
| ledger.csv, constructor_replay.txt, SHA256SUMS, replay.py | Decisions, constructor results, payload hashes and replay entry point |

The v0.9 results were visible in advance. The timing probes and perturbation examples were developed after examining the local columns. The fourth-derivative and pressure-junction tests were added after observing the first three derivatives. They are exploratory mathematical results with exact finite checks. No preregistered measurement, external timestamp, blind validation or non-constructor receipt is asserted.

### Source register

- UD Cosmological Closure v0.9 §§1–5, CC09-04, CC09-09 and CC09-11, ZIP SHA-256 ae3cd438ccd1d3b00f10a05d0d02ab36adc57ba6cbeed7c56114f9f100d34d36. All 48 payloads passed the prior manifest and its default replay. Its source register pins v0.8 §§1–2, 4–5 and v0.7 §§1–2, 5. This addendum retains v0.9-A time direction and v0.9-B separate continuations.
- UD Cosmological Closure v0.2 §§1–4 and §6 source register, ZIP SHA-256 075f0ea092227c2cb9a4f20e1024f0cb13eeda44d171b21ea6dfeb26bc08e401. All 11 payloads and the four replay calculations passed. The quoted two-packet spatial block and the v2.7 §5 split are treated as supplied hypotheses. No claim of full primary-source recovery of those formulas is made.
- Supplied UD Coefficient Provenance Ledger v0.39 Q165–166, Q169–173 and Q177–179, SHA-256 1281aa8454013fbbdbcf8ada07af0aefe81014003f25a27f3929ad43afffae63. CRL-2 subdivision proposal v1.0 §§1–2, SHA-256 8e9e8159fe2e5c4bdc234712e02db0151fc77f4a92c140372279a1e9717689a4.
- QT1.txt, World-Favoring Normalization Principle and follow-up passages at lines 60739–60743, 60927–60943 and 64819–64835, SHA-256 678ad4f7e05d9aa3576b3eb0b708a19d1eda8c90fef3c233a278cd342eb637b2. The normalization proposal supplies no weights for the transfer charts studied here.
- [UD project portal](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/), current edition checked 28 December 2026, Papers I–III v1.1.1 and IV v0.1. [UD-Physics state transport v0.1](https://github.com/ud-tetra/UD-Physics/blob/main/experiments/pachner-state-transport/README.md), Objects and exact questions, blob 0523255744e43cb3849730eb44d5faed5a505077. [UD-Physics trigger lift v0.1](https://github.com/ud-tetra/UD-Physics/blob/main/experiments/pachner-trigger-lift/README.md), Objects, rule, and event domain, blob cc3eac76373e35cbe784ea67799f0b441955c762. The trigger and map choices in those local tests do not specify a sampling measure on the present 18 destinations.
- [S. M. Carroll, The Cosmological Constant](https://ned.ipac.caltech.edu/level5/Carroll2/Carroll.html), §§1–2, especially §2.1 for critical density and §2.2 for matter plus vacuum. These equations enter only as FLRW comparisons under §7. The finite contact and derivative results are new calculations.

**Disposition.** Retain the exact finite witnesses, conditional identification bounds and regularity obstruction. Freeze claims of a unique probability law from the tested symmetries, a universal sign predictor from the incoming history, and a smooth cosmological identification under the tested readout. Reopen with an independently specified transition or preparation law, additional measurements or a different stated junction model. Prior manuscripts and ledgers are preserved. Physical Promotion = 0.
