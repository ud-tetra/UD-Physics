# One pair can support a localized field

**SPH research addendum v0.4 · 30 December 2026 · Development review · Physical promotion 0**

## 1. Question and result

Can one conjugate pair sustain a *local* change of flux, even though it cannot sustain the repeated side-four pattern? In the finite-magnetic-energy completion below, yes. The links can share the cost of a distortion between the two particles. A finite trial and a separation argument are both needed: a trial below the vacuum does not by itself rule out two individually dressed particles.

**DERIVED, conditional on §2.** Write $E_j$ for the joint infimum including the field, and $\Sigma$ for the cost of separating the particles. In native energy units,

$$
 E_2 < -9006258/10^6 < -9 < -2\sqrt{20},\qquad E_2<\Sigma=2E_1 .
$$

The infimum is attained. Modulo translations, minimizing sequences have subsequences with strong convergence of matter and flux defects and pointwise convergence of links. The minimizing pair decays exponentially in both coordinates. Its supporting field costs strictly positive finite energy, tends to the vacuum **in flux**, and satisfies the local static equations. The coupled Hessian is nonnegative but has **no uniform positive floor** in the unweighted link norm even after gauge reduction (§8).

The first number is a one-sided bound, not the energy of the minimizer or a numerical dissociation gap. This result does not identify the localized state with the repeated pattern, prove Lyapunov stability in link norm, select a preparation protocol or give a physical calibration.

## 2. Objects and scope

Take the infinite Kuhn triangulation of $\mathbb R^3$: for every lattice translate and permutation of the coordinate steps, form the tetrahedron of successive partial sums starting at zero. Sites $X$ are its nonempty simplices; orient a cover from the larger simplex $a$ to a facet $b$. Count each unoriented link once; the unit is graph conductance one. The anchor $z(x)$ is the componentwise smallest vertex. There are $1+7+12+6=26$ anchor types from nonempty ordered disjoint subsets of the three steps (the vertex uses no step). Neighbors differ by at most one in each anchor coordinate. A diamond is the two deletion paths between ranks differing by two, counted once. $C$ takes path difference.

On complex counting $\ell^2(X)$, let $L$ be the unsigned graph Laplacian and $G_{xy}=\lim_{\mu\downarrow0}(L+\mu I)^{-1}_{xy}$, $g_x=G_{xx}$. A link $U_{ab}$ is a complex unit, with reverse its conjugate. Write $W_d=e^{i\Phi_d}$ for the product around a diamond. Set

$$
 M(U)=\tfrac1{100}\sum_d(1+\Re W_d)=\tfrac1{200}\sum_d |1+W_d|^2,\quad
 (h_U)_{ab}=-U_{ab},\quad (h_U)_{ba}=-\bar U_{ab},\quad H_U=h_U+\tfrac12\operatorname{diag}g .
$$

All other hopping entries vanish. Set $K_U=H_U\otimes I+I\otimes\overline{H_U}-\operatorname{diag}_{xy}G_{xy}$ on the full ordered product $\ell^2(X^2)$, no exchange projection or momentum restriction. Thus the pair diagonal is $R_{xy}/2=(g_x+g_y-2G_{xy})/2$. Choose $a=1$, $\kappa=1/100$, one unit of norm, zero transverse momentum. Interchanging conjugate slots relabels the problem.

**New scope assumption.** Vary *all* link fields with $M<\infty$, modulo site phases, with compact link variations allowed. This is not a prescribed periodic tail of link angles or an assumed square-summable gauge potential. With $A_1=H$, $A_2=K$ define

$$
 E_j=\inf_{U,\ \|\psi\|=1}\big(M(U)+\langle\psi,A_{j,U}\psi\rangle\big).
$$

$E_1$ is an auxiliary fragment functional, not a separately postulated charged physical sector. For $d(x,y)=\|z(x)-z(y)\|_\infty$, restrict $E_2$ to support $d\ge R$ to define $\Sigma_R$, and put $\Sigma=\lim_{R\to\infty}\Sigma_R$. This separation concerns relative positions, not common translation.

**Green facts.** The Bloch form of $L$ is a sum of squared phase differences on a finite cell. Two-link paths joining the origin vertex to each coordinate translate bound $\sum_j|1-e^{iq_j}|^2|v_0|^2$ by a constant times the form. Paths to the other 25 types similarly bound the full cell norm squared by a constant times $|v_0|^2$ plus the form. Thus on $[-\pi,\pi]^3$ the form dominates $c|q|^2 I$ for some $c>0$. Its inverse is integrable in dimension three. Fourier inversion and dominated convergence give bounded entries, a positive kernel in quadratic form and decay at large anchor separation (Fourier coefficients of an integrable function, uniformly for finitely many types). Entrywise nonnegativity also follows by expanding the massive inverse about $(14+\mu)I$, since $14I-L$ is entrywise nonnegative of norm at most 14. In particular $R_{xy}\ge0$. No bounded inverse on all of $\ell^2$ is assumed.

For any finitely supported real current $f$ with divergence $\delta_x-\delta_y$, $R_{xy}\le\|f\|^2$. Indeed the absolute pairing with any test potential is at most $\|f\|$ times its gradient norm by summation by parts. Apply this to the massive solution for that divergence and pass to the limit. This inequality removes the need for any imported numerical Green table.

## 3. Zero-cost fields and the escape comparison

Give each simplex its increasing vertex order. Put $\sigma_{ab}=(-1)^j$ when the deleted vertex has zero-based index $j$. The two deletion orders have opposite signs, so $W_d=-1$ everywhere and $M(\sigma)=0$. A uniform angle $\pi$ on every link instead has diamond product **+1**. It can be gauged to all positive hoppings in the link convention and costs $2(72)/100$ per cell. It is the frozen reference of v0.2 §2, not this vacuum.

All zero-cost fields are gauge-equivalent. Their ratio to $\sigma$ has trivial diamond products. Extend the path products to all comparable pairs by saturated chains: changing deletion order is a sequence of adjacent interchanges, hence leaves the product unchanged. On the barycentric subdivision each nested triangle now has trivial product. The subdivision triangulates simply connected $\mathbb R^3$, so transport from a basepoint defines the needed site phases. The same argument applies locally inside a filled rectangular union of cubes.

For $\sigma$, $-h_\sigma=\partial+\partial^*$ with $\partial^2=0$. On each grade the two positive terms of the square have orthogonal ranges, so its norm is the maximum squared norm of the individual boundaries $B_j$. Vertex degree is 14 (seven positive and seven negative steps); an edge of span one, two or three coordinates is in respectively 6, 4 or 6 triangles by extending its chain before, between or after the endpoints. A triangle is in two tetrahedra. This also gives the global maximum graph degree 14. Absolute row times column sums bound $\|B_2\|^2\le6\cdot3$ and $\|B_3\|^2\le2\cdot4$.

The vertex symbol of $B_1B_1^*$ is
$$
 16-2\Re\prod_i(1+e^{iq_i})
 =16-16\cos(\textstyle\sum_i x_i)\prod_i\cos x_i,\qquad x_i=q_i/2.
$$
If the first cosine is negative, log-concavity of cosine on $(-\pi/2,\pi/2)$ bounds the product above by $\cos^3(\sum x_i/3)$. The signed product is therefore at least $4c^6-3c^4\ge-1/4$ with $c=\cos(\sum x_i/3)$; use continuity at endpoints. Equality occurs at all $q_i=\pi/2$. Thus $\|h_\sigma\|=\sqrt{20}$, $H_\sigma\ge-\sqrt{20}$, $K_\sigma\ge-2\sqrt{20}$. The last two are bounds, not asserted exact interacting thresholds.

## 4. Exact finite witness

Change only the root incidences from an edge $[0,v]$ to the origin vertex. Multiply $\sigma$ there by $\zeta=(-12+35i)/37$ for $\sum v_i=1\bmod 4$, its conjugate for residue 3, and 1 otherwise. This changes eight links. The 36 triangles containing the origin give all possibly changed diamonds. Counting phase differences gives
$$
 M=(24\cdot49/37+12\cdot2450/1369)/100=18228/34225 .
$$
On the radius-three cover-graph ball $B$ about the root (235 sites, 390 links), let $h_B$ be the compression and $u=[37(5I-h_B)]^{50}\delta_0$ extended by zero. This vector is Gaussian integral. Put $q=u^*u$, $p_x=|u_x|^2/q$, $Y=u\otimes\bar u/q$. Its kinetic expectation is $T=2u^*h_Bu/q$.

On the radius-four graph, choose a real unit current $j_x$ from each $x$ to zero, $j_0=0$. Then §2 gives
$$
 \tfrac12\sum_{x,y}p_xp_y R_{xy}
 \le \tfrac12\sum_{x,y}p_xp_y\|j_x-j_y\|^2
 =\sum_xp_x\|j_x\|^2-\|\sum_xp_xj_x\|^2=:V .
$$

**Integer construction.** Generate the tetrahedra with anchors in $\{-2,-1,0,1\}^3$ and their faces. Up to four cover steps one can add at most two new exterior vertex steps along a path that ends at a vertex; intermediate simplices can grow by adding vertices but stay within one cube until an old extremum is deleted. More directly, reaching coordinate 2 from 0 requires adding a 1, deleting the 0 and adding a 2; reaching 3 needs at least five steps. The same applies negatively. All simplices with coordinates in $[-2,2]$ have a containing cube in the enumeration. The fourth ball has 585 sites and 1,232 links.

With $b=10^8(\delta_x-\delta_0)$ and initial integer potentials zero, perform 110 simultaneous steps on this induced graph:
$$
 z'_i=\left\lfloor\frac{\deg(i)z_i+b_i+\sum_{k\sim i} z_k}{2\deg(i)}\right\rfloor .
$$
Use the gradient $z_i-z_j$ as provisional current. On the breadth-first tree rooted at zero (neighbors sorted by the script), send the residual divergence demand at each child to its parent in reverse breadth-first order. Total demand zero makes the last equation automatic. Check every divergence and divide by $10^8$. There is **no convergence assumption** on the iteration. The finite graph is used only to construct admissible currents, never to approximate an infinite eigenvalue by an uncontrolled truncation.

The fractions in [result.json](result.json), computed by [witness.py](witness.py), give $T\simeq-9.696762955800$, $V\simeq0.157911748311$ and **$M+T+V<-9.006258$** by integer comparison. As a second check only, the five upper diagonals of v0.2 §5 and $G_{xx}\ge1/14$ (test potential $\delta_x/14$) with entrywise positivity imply $M+T+\sum p_x g_x^+-\sum p_x^2/14<-8.9786$. The trial is not assumed stationary. Its phase and numerical search history are disclosed in §9.

## 5. Separating the two particles

**Localization estimates.** For each translate of an anchor cube of side $\ell$ (integer sites), multiply by its indicator divided by $\ell^{3/2}$. The sum of squares is one. For an adjacent pair of anchors the sum of multiplier products is at least $(1-1/\ell)^3$. Thus the absolute change between a quadratic form and the sum of localized forms is at most $42/\ell$ per unit norm squared per hopping slot: use $1-(1-1/\ell)^3\le3/\ell$, degree 14 and $2|ab|\le |a|^2+|b|^2$. Diagonals are unchanged. Use the product partition for two slots, costing $84/\ell$. Allocate the single scalar $M$ with the squared masses.

For any fixed cube and $\epsilon>0$, there is a finite neighborhood and tolerance such that if all its $|1+W_d|$ are below tolerance, the compressed hopping is bounded below by $-\sqrt{20}-\epsilon$. Otherwise counterexamples on successively larger neighborhoods with defects tending to zero would have a pointwise convergent subsequence by compactness of a countable product of circles. The limiting field is flat relative to $\sigma$; finite matrix continuity contradicts §3. Translation gives uniform constants.

**Lower bound $\Sigma\ge2E_1$.** Take normalized near minimizers with separations tending to infinity. Field costs are bounded since $K_U\ge-28$. Fix $\ell$. Some normalized localized component has total energy no greater than the original plus $84/\ell+o(1)$. The two occupied boxes separate. Translate each to the origin and extract simultaneous pointwise limits $U_1,U_2$ of the two translated fields, a limit of the scalar costs and a norm limit of the localized finite vector in the two translated coordinates. Any fixed finite diamond sets around the two centers eventually do not overlap. Taking increasing sets yields $M(U_1)+M(U_2)\le\lim M$. The cross Green term vanishes uniformly. Each slot expectation, even for an entangled vector, is at least $E_1-M(U_i)$ by taking slices (use conjugation for slot two). Thus $\Sigma+84/\ell\ge2E_1$; let $\ell\to\infty$.

**Upper bound.** Use a compactly supported normalized one-body near optimizer $(U,\phi)$; compact approximation costs arbitrarily little since $H_U$ is bounded. Write $U=\sigma V$. For a large translation $a$, take $\sigma V(\tau_aV)$. For $f=W(V)-1\in\ell^2$, the new relative defect is $f+\tau_a f+f\tau_a f$. The cross inner product tends to zero by finite-support approximation; the last product tends to zero in $\ell^2$ by boundedness and pointwise escape. Hence the cost tends to $2M(U)$. Near each fixed support the other factor tends in flux to flatness. Along a subsequence its link limits there are pure gauge by §3, and can be absorbed by rephasing the local vector. Take these two vectors in conjugate product. The cross Green term tends to zero. Their supports separate arbitrarily, giving $\Sigma\le2E_1$ by near optimality.

**Strictness without computing $E_1$.** For any normalized one-body trial with energy $e=M+\langle\phi,H_U\phi\rangle$ put both slots in the same field using $\phi\otimes\bar\phi$. Then
$$
 E_2\le2e-M-\sum_{x,y}|\phi_x|^2G_{xy}|\phi_y|^2\le2e-M .
$$
If $E_2\ge2E_1$, the costs on a one-body minimizing sequence must tend to zero. All diamond defects then tend uniformly to zero. The cube bound, first with fixed $\ell,\epsilon$ and then letting the errors vanish, yields $E_1\ge-\sqrt{20}$ since the one-body diagonal is nonnegative. This contradicts §4. Consequently $E_2<2E_1$. No assumption of a one-body minimizer enters.

## 6. Existence, not just a low trial energy

For a minimizing sequence $(U_n,Y_n)$, $M_n$ is bounded. Use a two-part squared partition $\chi_R=\cos t$, $\eta_R=\sin t$, $t=\frac\pi2\operatorname{clamp}((d-R)/R,0,1)$. Hopping changes $d$ by at most one, so the localization error is at most $28\pi^2/(8R^2)$ by $1-\cos s\le s^2/2$. If the energies are $e_n$,
$$
 (\Sigma_R-E_2)\|\eta_RY_n\|^2\le e_n-E_2+28\pi^2/(8R^2).
$$
By §5 the denominator is eventually positive. This gives relative tightness: the limiting upper mass beyond $2R$ tends to zero.

Choose $\ell$ large and $\epsilon$ small so the vacuum comparison in §3 still strictly exceeds $E_2$ after subtracting $84/\ell+2\epsilon$. Call a cube bad if its §5 neighborhood contains a defect above tolerance. Only a bounded number of cubes are bad, uniformly in $n$, since each such defect costs at least tolerance squared divided by 200 and belongs to only finitely many neighborhoods of this fixed size. A localized pair in two good cubes has expectation at least $-2\sqrt{20}-2\epsilon$ by nonnegative pair diagonal. Others have expectation at least $-28$. Hence a fixed positive mass must have at least one slot in a bad cube. Some single cube and slot carry a fixed positive marginal mass. Relative tightness then puts positive joint mass in a fixed finite box after common translations.

Extract $U_n\to U$ pointwise, $Y_n\rightharpoonup Y\ne0$, $M_n\to m_0\ge M(U)$ and set $m=\|Y\|^2$. Uniform boundedness and convergence on finite vectors imply $K_{U_n}\to K_U$ strongly. Split off $Y$; cross terms vanish. The residual has limiting squared norm $1-m$, and its form is at least $(E_2-M_n)\|Y_n-Y\|^2$. Therefore
$$
 E_2\ge m_0+\langle Y,K_UY\rangle+(1-m)(E_2-m_0)
 \ge E_2+m(m_0-M(U)).
$$
Equality forces $M(U)=m_0$ and $Y/\sqrt m$ attains the infimum. Its cost is positive by §§3–4.

Pointwise convergence of defects and convergence of their squared norms give strong $\ell^2$ convergence, so the tails are uniformly small along the subsequence. The residual $Y_n-Y$ is relatively tight and weakly zero. Its mass with one slot in any fixed finite region therefore tends to zero: bound the other slot first by relative tightness, then use finite dimensionality. For fixed cube parameters all bad cubes now lie in a fixed finite region. Applying §5 and sending the cube errors to zero bounds the limiting residual form from below by $-2\sqrt{20}(1-m)$. Equality above requires $(E_2-m_0)(1-m)$ instead. The strict vacuum inequality forces $m=1$. This proves the compactness assertion; it does not prove norm convergence of link angles.

## 7. Spatial localization of the matter state

At a minimizing field the normalized $Y$ satisfies $K_UY=\lambda Y$, $\lambda=E_2-M(U)$. For fixed $U$ there is a strict exterior form gap above $\lambda$. In fact the lower limit of the form on unit vectors supported outside growing product boxes is at least
$$
 \min\{\Sigma-M(U),-2\sqrt{20}\}>\lambda .
$$
To see this, split in relative distance as in §6. For fixed $R$, the far part has bound $\Sigma_R-M(U)$. On the near part both anchors tend outside every fixed region as the product box grows. Apply §5 there, since the finite-cost flux defects tend to zero. First increase the product box at fixed $R,\ell,\epsilon$, then remove the localization errors and increase $R$.

Here is a weighted proof, to specify what decays. Let $\rho$ be the maximum of the two anchor sup norms, and $D$ an interior box large enough for an exterior gap $2b>0$. Splitting a vector into interior and exterior parts and absorbing the cross term by $2uv\le b u^2+v^2/b$ gives
$\langle v,(K_U-\lambda)v\rangle\ge b\|v\|^2-C_D\|1_Dv\|^2$
for a finite constant. Put $w=e^{\alpha\min(\rho,N)}$. Subtract the real pairing of the eigen-equation against $w^2Y$ from the form on $wY$. Each unoriented hopping term is bounded by $(w_i-w_j)^2|Y_iY_j|$, and $(w_i-w_j)^2/(w_iw_j)\le2(\cosh\alpha-1)$. Degree at most 28 gives a total bound $28(\cosh\alpha-1)\|wY\|^2$. Choose a positive $\alpha$ making this smaller in coefficient than $b$. The interior term stays bounded uniformly in $N$, so $e^{\alpha\rho}Y\in\ell^2$. No rate for field tails or measured length follows.

## 8. Local force balance and the long-wave obstruction

For a compact real link increment $v$ write $U(s)=Ue^{isv}$. Let primes on $K$ mean derivatives along this path. For every such $v$ and $Z\perp Y$, variation along $(Y+sZ)/\|Y+sZ\|$ gives
$$
 \langle Y,K'Y\rangle=\kappa\sum_d \sin\Phi_d\,(Cv)_d ,
$$
$$
 2\langle Z,(K_U-\lambda)Z\rangle+4\Re\langle Z,K'Y\rangle+
 \langle Y,K''Y\rangle-\kappa\sum_d\cos\Phi_d\,(Cv)_d^2\ \ge0 .
$$
These are a first derivative equal to zero and a second derivative nonnegative at a joint minimum. Testing one link gives the pointwise balance with the correct sign. This does not assert strict positivity.

**NO-GO: no uniform quadratic lower bound in the unweighted link metric, even modulo gradients.** Write $d_e$ here for the first-coordinate difference of the head and tail anchors, so $Cd=0$. Let $v_e=f(z(a)/N)d_e$ using the larger simplex $a$, where $f$ is compactly supported Lipschitz, equals one on $[0,2]\times[0,1]\times[0,1]$ and zero for second coordinate at least two. These are compact variations with $\|Cv\|^2=O(N)$: each diamond has variation $O(1/N)$ over $O(N^3)$ terms. At $Z=0$ the matter second derivative is bounded in magnitude by $28\|f\|_\infty^2$ independent of $N$.

For $0\le j,k<N$ take lattice rectangles at height $k$ with corners at horizontal coordinates $x=j,j+N$ and $y=j,j+2N$. Realize each unit step as two Hasse links via its edge. These $N^2$ loops are link-disjoint: at a given height all horizontal levels and all vertical columns respectively are distinct. Each uses $12N$ links. Its circulation has magnitude $N$, since horizontal steps telescope on the bottom, the top vanishes and the vertical steps have zero first-coordinate change. Subtracting any site gradient leaves the circulation unchanged. Cauchy–Schwarz therefore gives squared distance at least $N^3/12$ from gradients. Even allowing simultaneous changes of matter gauge cannot reduce the link part below that. The Hessian divided by this squared distance tends to zero. This obstruction is to that **metric and test**, not to stability in a flux metric.

**Static consequence.** The set of minimizing states is stable in *energy sublevels* in the joint matter and relative-flux norm, allowing translations and gauge: if states with energies decreasing to $E_2$ stayed a fixed positive distance away, §6 would give a contrary subsequence. Any norm- and energy-conserving evolution on this domain with an additional nonnegative squared momentum term would inherit this set trapping for sufficiently small excess energy. Well-posedness, the actual dynamical phase space, individual-orbit stability and timescales remain open.

## 9. Provenance, checks and limits

- [SPH full torus v0.34](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_FULL_TORUS_ENCLOSURE_v0.34.md), §§1–6, development commit 1069e2023896: source action, conjugate slots and bare graph. [Frozen binding v0.2](https://github.com/ud-tetra/UD-Physics/blob/f1d69bf8a70c1c53d7646507486cd22ec0c56d08/artifacts/20261230-codex-sph-24446ab4/milestones-v1/files/SPH_Frozen_Binding_v0.2.md), §§2, 4–5, 10: graph, Fourier convention and optional table check. [Binding and stability v0.3](https://github.com/ud-tetra/UD-Physics/blob/f1d69bf8a70c1c53d7646507486cd22ec0c56d08/artifacts/20261230-codex-sph-24446ab4/milestones-v1/files/SPH_Binding_and_Stability_v0.3.md), §§10–12: coupled test, repeated-pattern exclusion and finite-energy question. Both earlier addenda pinned to f1d69bf8a70c. These are project sources, not independent peer review.
- This addendum specifies a new static infinite-volume admissible class. No use of the relaxed torus root, extrapolation of its numerical energies, or periodic background subtraction in the proof. The change does not reverse the v0.3 exclusion. No link-angle tail sector, additional charges, finite density, time calibration or exchange constraint is inferred.
- **Exploratory selection.** Existing targets known. [explore.py](explore.py) minimized a product surrogate with nominal diagonals and attraction omitted. Vertex-centered (matter radius, link radius) $(3,1),(4,2),(5,4)$; five starts per pair, generator seed 5; lowest sampled surrogate about $-9.09716$. This is not a bound or the proved energy. The root-link pattern motivated a rational half-angle tangent $7/5$, hence $(1-(7/5)^2+2i(7/5))/(1+(7/5)^2)=(-12+35i)/37$. The modular rule just tabulates the selected orientation. There is no clock or physical significance to 37, the iteration counts, or the energy cutoff. Power depths 20, 50, 100 were explored. For the final power 50, 16 current iterations gave an inadequate upper estimate near $-8.9253$, 55 about $-8.9949$, and 110 gave the quoted strict comparison. The integer experiment tests a proposed witness, not a best-possible bound.
- [Ledger](ledger.json) and [receipt](mathematical_receipt.json) identify dependencies. The exact arithmetic replay checks §4; the infinite-domain proofs are analytic, not machine-verified. A useful independent attack is to test §5's fragment gluing, §6's mass splitting, and the loop construction in §8. Next research question: construct the Gauss-reduced infinite-volume flow in a topology where the compactness result controls trajectories.

