# Can the localized pair persist?

**SPH research addendum v0.5 · 30 December 2026 · Development review · Physical promotion = 0**

## 1. Result and interpretation

[Active localization v0.4](https://github.com/ud-tetra/UD-Physics/blob/af34a5a458072d862bf7832a227e057177066daf/artifacts/20261230-codex-sph-24446ab4/active-v04/files/SPH_Active_Localization_v0.4.md), §§2–8, asked whether the field could adjust locally to one pair. The answer depended on a static variational problem. Here the field moves. Two different questions must be answered: can energy escape down an unaccounted channel, and is the evolution defined for all native times?

**DERIVED, conditional on the model in §2.** For the specified conservative infinite graph dynamics there is a unique global flow in a fixed transverse frame. It reconstructs Gauss' law. The **set** of joint ground states is orbitally stable in the gauge-invariant metric in §9. Motion along that set, including translation, is allowed. The argument needs no uniform link Hessian gap.

| Quantity | Bound | What it means |
|:--|:--|:--|
| $E_2$ | $<-9.007846$ | One-sided variational upper bound, not a ground-energy measurement |
| $\Sigma-E_2=2E_1-E_2$ | $>0.00466$ | Minimum energy excess needed for complete spatial separation, even after reoptimizing both fields |
| $M(U)+2\inf\sigma(H_U)-E_2$ | $>1/7701$ for every admissible $U$ | Cost floor when the cross-attraction is removed at the same field |
| Ground-pair RMS distance | $9/28<d_{\mathrm{rms}}<6906$ | Graph hops between the two occupied sites, not a radius of the field |
| Stronger conditional RMS cap | $d_{\mathrm{rms}}<2388$ | Requires the separate Bloch bound specified in §7 |

For excess energy $\varepsilon=\mathcal H-E_2$, the fraction of probability arbitrarily far apart, uniformly in time, is bounded by $\varepsilon/(\Sigma-E_2)$. In particular, $\varepsilon<0.00466$ excludes complete separation. This is not a kinetic rate, an external driving threshold, or a promise that a particular trial already lies in that energy window. An upper bound on $E_2$ alone cannot certify the latter.

**Evidence.** A new implementation reproduces the four exact v0.4 witness fractions and improves the current bound. The proof audit below makes separate arguments for escape, localization and metric stability. It is same-project analytical review with different code, not third-party peer review. The finite evolution test is a sign and consistency check. No empirical map is proposed.

## 2. Carrier, forms and Green kernel

Use the full infinite Kuhn graph. Include every lattice translate of each tetrahedron of successive partial sums of a permutation of the coordinate steps, with every nonempty face. Sites $X$ are these simplices. A cover link $e:a\to b$ runs from a simplex to an immediate facet. Use counting inner products, complex matter and real fields; take the first argument conjugate-linear. $D:\ell^2(E)\to\ell^2(X)$ has column $\delta_b-\delta_a$. Each diamond row of $C$ subtracts the two paths deleting the same two vertices. Thus $CD^*=0$. All degrees are bounded, each link meets at most six diamonds, and $\|C\|\le\sqrt{24}$.

Take unit hopping and conductance, $\kappa=1/100$. Set $U_{ab}=e^{-i\theta_e}$, $h_{ab}=-U_{ab}$, $h_{ba}=-\bar U_{ab}$, zero elsewhere, and $\Phi=C\theta$ modulo $2\pi$. Thus forward hopping from tail to head has entry $-e^{i\theta_e}$. All $U(1)$ links are allowed if
$$
 M=\kappa\sum_d(1+\cos\Phi_d)=\|1+e^{i\Phi}\|_2^2/200<\infty.
$$
A real global lift of finite norm is **not** required. Gauge changes add $D^*\chi$ to $\theta$ and multiply $Y_{xy}$ by $e^{i(\chi_x-\chi_y)}$.

Write $L=DD^*$, $G_{xy}=\lim_{\mu\downarrow0}(L+\mu I)^{-1}_{xy}$, $g_x=G_{xx}$. Put
$$
 H_U=h_U+\operatorname{diag}(g)/2,\qquad
 K_U=H_U\otimes I+I\otimes\bar H_U-\operatorname{diag}_{xy}G_{xy}.
$$
The pair diagonal is half the resistance $R_{xy}=g_x+g_y-2G_{xy}$. The matter state is a unit vector $Y\in\ell^2(X\times X)$, also viewed as a Hilbert-Schmidt matrix. There is no exchange projection, fixed momentum, background subtraction or prescribed density. $E_1,E_2$ are the infima of $M+\langle\psi,A\psi\rangle$ over all such fields and unit vectors in one and two slots, respectively, $A=H_U,K_U$. $E_1$ is a comparison functional. With $d$ the shortest cover-graph distance, $\Sigma_R$ restricts the pair to $d\ge R$, and $\Sigma=\lim_R\Sigma_R$. The v0.4 anchor convention has the same limiting threshold: anchor distance is at most $d$, and $d\le6+6\|\Delta z\|_\infty$ by passing through two anchor vertices and using two covers per lattice step.

**Counts and elementary bounds.** For vertices, edges spanning one or three coordinates, edges spanning two, triangles and tetrahedra, respectively, neighbor counts by type are
$$
 A=\begin{pmatrix}
 0&8&6&0&0\\2&0&0&6&0\\2&0&0&4&0\\0&2&1&0&2\\0&0&0&4&0
 \end{pmatrix}.
$$
Generate the six chains, shift every nonempty face to its minimum corner, deduplicate, then count all facets with their offsets. This gives multiplicities $(1,4,3,12,6)$ and 148 directed neighbors per cell. [bounds.py](bounds.py) performs this enumeration. The positive vector $(100,52,45,26,15)$ satisfies $Aw\le7w$. Weighted Cauchy on each edge therefore bounds the absolute hopping norm by 7 and the absolute pair hopping by 14.

The Bloch form off zero is positive. Paths to the three translated vertices bound $|q|^2$ times the squared vertex amplitude by a constant times the form on a fundamental cube. Each other amplitude is controlled through a path to that vertex. Thus the inverse is bounded by a constant times $1/|q|^2$, integrable in three dimensions. Fourier inversion gives uniformly bounded Green entries tending to zero as $d\to\infty$. The massive kernel is positive as a form and entrywise nonnegative (expand about $(14+\mu)I$); both properties pass to finite tests. No bounded $\ell^2$ inverse of $L$ is postulated.

For each $x$, test a potential equal to one at $x$, $1/\deg y$ at its neighbors and zero elsewhere. Neighbors are mutually nonadjacent. Its Dirichlet energy is $\deg x-\sum_{y\sim x}1/\deg y$. Inverse-form Cauchy, first with mass and then without, gives
$$
 g_x\ge(\deg x-\sum_{y\sim x}1/\deg y)^{-1}.
$$
The resulting five lower bounds are $1/12,35/233,35/177,12/49,5/16$.

## 3. Independent implementation of the finite witness

We kept the field and matter trial of v0.4 §4 fixed. The vacuum link is the oriented deletion sign $(-1)^j$ with zero-based deleted vertex in increasing order. At the eight affected edge-to-origin covers multiply by $(-12+35i)/37$ if the other endpoint has coordinate sum 1 modulo 4, and its conjugate for residue 3. Keep all other signs. Each diamond had product $-1$ before this change. The 36 potentially affected costs give $M=(24\cdot49/37+12\cdot2450/1369)/100=18228/34225$.

Generate sites by starting at the origin and adjoining or removing a vertex. A candidate is a simplex precisely if its vertices are pairwise comparable and within one coordinate step. Indeed the vertices form a chain in a unit cube, extendible to a maximal chain by ordering the intervening steps. This is independent of the earlier finite cube enumeration. The radius-three and radius-four balls give 235 and 585 sites, 390 and 1,232 internal covers. With the smaller ball compression $h_B$, take $u=[37(5I-h_B)]^{50}\delta_0$, $q_0=\|u\|^2$, $p_x=|u_x|^2/q_0$, $Y=u\otimes\bar u/q_0$. The action on real and imaginary integer arrays gives $T=2u^*h_Bu/q_0$.

For a current of unit divergence difference $\delta_x-\delta_y$ the squared norm dominates $R_{xy}$ by pairing with the massive response, applying Cauchy and taking the limit. Construct currents $j_x$ to the origin. Their differences yield
$$
 \langle R/2\rangle_Y\le V=\sum_x p_x\|j_x\|^2-\|\sum_x p_x j_x\|^2 .
$$
[Independent code](independent.py) constructs all columns simultaneously. Use source $b=10^8(\delta_x-\delta_0)$, zero initial potential, and integer floor iteration $z'=\lfloor(\deg\,z+b+A_Bz)/(2\deg)\rfloor$ on the larger induced graph, where $A_B$ is its adjacency. Correct the gradient by routing the remaining demand up a breadth-first tree. Divide by $10^8$ only after verifying all divergence columns exactly. The code checks magnitude limits before accumulation; the final variance and comparisons use unbounded integers. Convergence of this iteration is unnecessary.

| Same trial | $M+T+V$ (rounded) | Conclusion |
|:--|--:|:--|
| 110 iterations | −9.006258073815 | $M,T,V,M+T+V$ equal the published fractions exactly |
| 700 iterations | −9.007846721215 | $E_2<-9.007846$ by rational comparison |

[Full new fraction](independent.json) · [original fractions](parent-rationals.json). The earlier result was known. The longer solve was selected to improve a proof witness, not to tune a law. A changed current improves a resistance estimate, not the wavefunction.

## 4. A quantitative estimate for the energy of one slot

This is the key step missing from a vacuum-only comparison. Write $B_j$ for the block of $-h_U$ from grade $j$ to grade $j-1$. Let $x_1=\|B_1B_2\|_{\mathrm{HS}}$ and $x_2=\|B_2B_3\|_{\mathrm{HS}}$. Each nonzero candidate entry is a sum of the two unit path products through one diamond. Consequently $x_1^2+x_2^2=200M$ exactly.

For any unit vector $\phi$ (also allowed to have a spectator Hilbert space at each site), write $p_x=\|\phi_x\|^2$ and
$$
  I=I(\phi)=\sum_{x,y}p_xG_{xy}p_y .
$$
This is finite and nonnegative. We will prove
$$
 \langle H_U\rangle_\phi\ge-4.4201-\sqrt{1290MI},\qquad
 \langle h_U\rangle_\phi\ge-\sqrt{20}-\sqrt{1290MI}. \qquad\text{(1)}
$$
We repeatedly use $I\ge 2\langle p,w\rangle-\|D^*w\|^2$ for any real square-summable site test $w$. This follows by completing the massive square and taking the mass to zero. All local form estimates may first be taken on finite support, then extended by norm continuity.

**Vertex block.** Write $B_1B_1^*=14I_{\mathrm{op}}-A_V$ with unit vertex transports $V_{ij}=-(B_1)_{ie}\overline{(B_1)_{je}}$ over the unique edge $e=ij$. Denote the triangle defect by $F_f=|1-V_{ij}V_{jk}V_{ki}|$. At a vertex of $f$, the two paths through the incident edges have ratio of modulus one. Multiplying their three cyclic ratios cancels the edge-to-triangle factors. With a minus sign per ratio the product is the vertex holonomy or its inverse. The chord triangle inequality gives $F_f^2\le3\sum_{i\in f}|(B_1B_2)_{if}|^2$.

Order a tetrahedron cyclically by its chain. Its opposite pairs have span two; its four sides have span one or three. Form a matrix with diagonal and opposite entries $1/4$ and side entries $1/6$. Its eigenvalues are $0,0,1/6,5/6$. Gauge it by a star with center $k$ so that off-diagonal phases are $V_{ik}V_{kj}$, with $V_{kk}=1$. Average over its four centers and sum these positive forms over tetrahedra. The diagonal is 6 since 24 tetrahedra meet a vertex. For each edge the multiplicity $s_e$ is 6 or 4, also the number of triangles containing it. Its weight per tetrahedron is $1/s_e$.

The resulting matrix differs from $6I_{\mathrm{op}}+A_V$ by a Hermitian error $R$ with
$$
 |R_{ij}|\le(2s_e)^{-1}\sum_{f\supset e}F_f,\qquad
 \|R\|_{\mathrm{HS}}^2\le\tfrac12(2/6+1/4)\sum_f F_f^2\le\tfrac78 x_1^2.
$$
Indeed a triangle occurs in two tetrahedra, two star centers on $ij$ have no error, and the Hilbert-Schmidt sum counts both edge directions. For the vertex part $v$ of $\phi$ set $W=\sum_{i\sim j}p_i p_j$ over **ordered adjacent vertices of the triangulation**. The vertex form is bounded by $20\|v\|^2+\sqrt{7/8}\,x_1\sqrt W$ by Cauchy on the supported entries.

**The correction that matters.** A provisional estimate replaced $W$ by $\sum_v p_v^2$. On the four vertices of a tetrahedron, equal unit entries give $12$ versus $4$; normalization rescales both alike. Rectangular incidence sums have the same pitfall. The provisional gap 0.00791 and RMS caps 2518 and 930 are **withdrawn**, not ruled out as possible values. They are not deductions from the argument. The following two potential tests keep the incidence sums.

Let $Z=\sum_{v\in f}p_vp_f$ over vertex-triangle flags. The cross term between vertex and triangle slots is at most $2x_1\sqrt Z$ by Cauchy, because $(B_1B_2)_{vf}$ is supported on these flags. Define a test with vertex values $t p_v$ and extend to every simplex by averaging its vertex values. Its energy is
$$
 t^2\sum_{ij\ {\mathrm{unordered}}}\left(\tfrac12+s_{ij}/9\right)(p_i-p_j)^2.
$$
Indeed the two endpoint covers give $1/2$ per edge; each triangle contributes $1/12$ per vertex pair and each tetrahedron $1/36$, by subtracting face averages from the simplex average. There are $s_{ij}$ of each. The resulting vertex weights sum to $8(7/6)+6(17/18)=15$. Write $P_v=\sum_vp_v^2$. All test entries are nonnegative. Therefore
$$
 I\ge2t(P_v+Z/3)-t^2(15P_v-17W/18).
$$
With $t=2/15$, the $P_v$ term cancels. A weighted Cauchy inequality gives
$$
 (\sqrt{7W/8}+2\sqrt Z)^2
 \le(63/68+4/5)(17W/18+5Z)
 \le (26415/272)I. \qquad\text{(2)}
$$

**Triangle block.** On triangles put $A_2=B_2^*B_2$, $A_3=B_3B_3^*$, $S=A_2+A_3$. Absolute row and column sums give $\|A_2\|\le18$, $\|A_3\|\le8$. Expand $(S-18I_{\mathrm{op}})^2\ge0$ and use $A_j^2\le18 A_j$. This yields $S\le18I_{\mathrm{op}}+(A_2A_3+A_3A_2)/18$. For triangle vector $f$ the error is at most $x_2\sqrt P/9$, where
$$
 P=\sum_{e\subset\tau}\|(B_2 f)_e\|^2\|(B_3^* f)_\tau\|^2
$$
sums over triangulation edges in tetrahedra, the support of $B_2B_3$. Write $r$ for the vector of triangle probabilities and $B=|B_2|$, $T=|B_3|$. Each edge meets at most six triangles, each tetrahedron has four, and $(BT)_{e\tau}=2$ on the flags. Thus
$$
 P\le12\langle B^*Br,TT^*r\rangle\le144\sqrt{ab},
 \qquad a=\|Br\|^2,\quad b=\|T^*r\|^2.
$$
Here $12=6\cdot4/2$; the next factor is $\sqrt{18\cdot8}$. Test the Green form with triangle values $sr$, zero vertices and the sum of neighboring triangle values divided by the full degree at edges and tetrahedra. Its energy is at most $s^2(5\|r\|^2-a/8-b/4)$ by eliminating those edge and tetrahedron values. At $s=2/5$, the square term in $\|r\|$ cancels from the dual bound. Hence
$$
 P/81\le(144/81)\sqrt8(a/8+b/4)\le(283/9) I , \qquad\text{(3)}
$$
using $\sqrt8<2.83$.

**Combining.** Split the normalized vector into even grades $u=(v,f)$ and odd grades $o$. With $Q$ the squared norm of $h_Uu$, (2)–(3) and $26415/272+283/9<129$ imply
$$
 Q\le20\|u\|^2+\sqrt{129\cdot200MI}.
$$
Since $\langle h_U\rangle\ge -t\|o\|^2-Q/t$, take $t=\sqrt{20}$ for the bare bound. For $H_U$ use $t=4.4826$ and the even and odd self-energy floors $1/24$ and $1/16$. Both $20/t-1/24$ and $t-1/16$ are at most $4.4201$, and $25800/t^2<1290$. This proves (1), also for vector-valued slots by taking norms in each supported Cauchy estimate. [Incidence stress test](incidence_check.py) checks (2), (3) and the two block combinations on 96 periodic cases; it does not use a torus pseudoinverse for the infinite Green form.

## 5. Two thresholds, two different bounds

For any unit one-body vector write $h=\langle H_U\rangle_\phi$. Testing $\phi\otimes\bar\phi$ in the *same* field gives
$$
 E_2\le M+2h-I.
$$
Set $d_0=9.007846-2(4.4201)=0.167646$. By (1), $s=2(M+h)-E_2$ and $t=M+2h-E_2$ satisfy
$$
 s\ge M+I,\quad s>d_0+2M-2\sqrt{1290MI},\qquad
 t\ge I,\quad t>d_0+M-2\sqrt{1290MI}.
$$
The largest eigenvalue of the matrix with diagonal $(-2,0)$ and off-diagonal $\sqrt{1290}$ is $\sqrt{1291}-1$. Consequently $s>d_0-(\sqrt{1291}-1)s$. For $t$, complete the square in $\sqrt M$ to get $t>d_0-1290t$. Taking infima preserves the following strict **rounded** bounds because both rational cutoffs have slack:
$$
 2E_1-E_2\ge d_0/\sqrt{1291}>0.00466,\qquad
 M+2\inf\sigma(H_U)-E_2\ge d_0/1291> \gamma:=1/7701 . \qquad\text{(4)}
$$
The second bound holds for every $U$. A separate field for each fragment costs more in the comparison than deleting attraction from a pair still sharing one field. Neither bound gives a transition rate.

**Audit of the separation limit.** For a fixed side $l$, use the translates of anchor cubes with multiplier $l^{-3/2}$ times their indicators, independently on each slot. Squared multipliers sum to one. Neighbor overlaps are at least $(1-1/l)^3$. Summing localized forms changes pair energy by at most $42/l$ using the absolute pair hopping bound 14. Assign $M$ in proportion to squared masses, once. For a sequence with support $d\ge R\to\infty$ and energy approaching $\Sigma$, select a normalized occupied pair of cubes of energy at most the original plus $42/l+o(1)$. Their anchor centers separate. Translate each to zero, passing to a subsequence on which the two fields converge pointwise, costs converge, and the finite matter vector converges. Field costs are bounded since $K\ge-14$. Disjoint finite diamond tests give $M(U_1)+M(U_2)\le\lim M$ by exhaustion. The cross kernel vanishes uniformly. Slicing over the spectator index bounds each slot below by $E_1-M(U_i)$, without assuming a product. Hence $\Sigma\ge2E_1$ as $l\to\infty$.

Conversely approximate an $E_1$ trial by one with compact matter support at the same field. Divide its links by the oriented vacuum $\sigma$ to get $V$. Use $\sigma V(\tau_aV)$ at large translation $a$. The relative flux defect of the product is $f+\tau_a f+f\,\tau_a f$, $f=W(V)-1\in\ell^2$ with $W$ the diamond product. The product term tends to zero in norm and the two translated terms become orthogonal, first on finite support and then by approximation. The cost tends to $2M$. On either fixed support the other relative connection tends along a subsequence to flatness. Flat links are pure gauge: products between comparable simplices are independent of deletion order by diamond interchanges, and define a flat connection on the simply connected barycentric subdivision of $\mathbb R^3$. Rephase each compact vector separately, take the conjugate product, and use Green decay. Thus $\Sigma=2E_1$. No fragment ground state or compactly supported *field* is presumed.

## 6. Localization audit and attainment

Here is another route to the nonvanishing step of v0.4 §6. Set $r=d/2$, so a hop changes $r$ by $1/2$. For a normalized pair of energy $e=M+\langle K\rangle$ the two-slot bare estimate (1) and nonnegative resistance give
$$
 e\ge -2\sqrt{20}+M-2\sqrt{1290M\bar I}\ge -2\sqrt{20}-1290\bar I,
$$
where $\bar I$ averages the two marginal Green forms. Thus on a minimizing sequence $\liminf\bar I>1/21000$. A uniformly spreading marginal would have vanishing Green form: split the kernel at a fixed distance, bound the near contribution by the uniform ball cardinality times the largest atom times $\sup G$, and use uniform decay on the rest. Some slot therefore has a nonvanishing atom after a subsequence and a translation.

Relative tightness follows from (4) even without identifying $\Sigma$. On $r\ge r_0$ the total form is at least $E_2+\gamma-\sup_{r\ge r_0}G_{xy}$. A partition $\cos u,\sin u$, with $u$ rising linearly from zero to $\pi/2$ on $[r_0,r_0+L]$, changes the form by at most $14\pi^2/(32L^2)$: use $1-\cos(\Delta u)\le(\Delta u)^2/2$ and the absolute hopping bound. The inner part costs at least $E_2$ per squared mass. Taking $r_0$ large enough for $\sup G\le\gamma/2$ gives
$$
 \Pr(r\ge r_0+L)\le (2/\gamma)\left(e-E_2+14\pi^2/(32L^2)\right). \qquad\text{(5)}
$$
The translated pair sequence therefore has a nonzero weak limit $Y$. Take subsequences with pointwise link limit $U$, $M_n\to m_0\ge M(U)$ and $m=\|Y\|^2>0$. Bounded finite hopping implies strong operator convergence by testing finite vectors and using density. For the residual $Y_n-Y$, the lower bound on its matter form is $(E_2-M_n)\|Y_n-Y\|^2$. Cross terms vanish, so
$$
 E_2\ge m_0+\langle Y,K_U Y\rangle+(1-m)(E_2-m_0)
 \ge E_2+m(m_0-M(U)).
$$
Hence $M(U)=m_0$ and $Y/\sqrt m$ attains the infimum. The defect vectors converge strongly by norm convergence and pointwise convergence. The minimizer has $M>0$ by (1) and §3.

To rule out norm loss, the residual is relatively tight and weakly zero. Its marginal mass on each fixed finite region tends to zero by first cutting the other slot to finite distance. Outside a large region, each fixed-size cube has hopping bounded below by $-\sqrt{20}-\delta$: otherwise translate offending cubes outward and extract a flat limiting field by the strong flux tails. A flat relative connection is gauge-removable and (1) applies with $M=0$. The cube partition of §5 and the nonnegative pair diagonal therefore bound the limiting residual form below by $-2\sqrt{20}(1-m)$. Equality in the preceding split requires $(E_2-m_0)(1-m)$, strictly smaller unless $m=1$. This proves strong matter compactness after translation and subsequence selection, with pointwise links and strong flux. No convergence of unwrapped angles is needed.

## 7. Explicit size and tail bounds

**A self-contained Green estimate.** For Bloch momentum $q$, represent it by the nearest zero-sum lift $y=(q_1,q_2,q_3,-\sum q_i)$ modulo $2\pi$ times the zero-sum integer lattice. Write $s=|y|$. The lift has coordinate spread at most $2\pi$ by subtracting a root if needed. Its measure is $d^3y/(16\pi^3)$ on the hyperplane: the embedding has volume factor 2. At the vertex type with amplitude $v$, complete the two endpoint squares at each edge. The vertex part of the Bloch form is
$$
 8(1-\prod_{j=1}^4\cos(y_j/2))|v|^2 .
$$
Indeed it is half the sum of squared differences to the seven positive binary neighbors. The remaining endpoint terms are twice the squared deviations of edge amplitudes from endpoint averages. If any coordinate has absolute value above $\pi$, only one can do so by spread and zero sum, hence the cosine product is nonpositive. Otherwise $\log\cos u\le-u^2/2$ for $|u|<\pi/2$. The inverse vertex coefficient is at most $1/s^2+1/8$ by $e^z\ge1+z$.

An amplitude at another type is a phased vertex average plus telescoping deviations. Descend uniformly via facets to edges, then use endpoint averages. In the energy left after the vertex term, the squared dual costs are $1/2$ at an edge, $1/3+1/6$ at a triangle, and $1/4+1/12+1/12$ at a tetrahedron. For instance the last case uses four upper covers at weight $1/4$, twelve middle covers at $1/12$, and six midpoint deviations at $1/6$ with energy weight two. The relevant edges have distinct translation types within a Kuhn tetrahedron, as their increments are different contiguous step subsets. The other required cover rows are likewise distinct. By Cauchy on the separate square terms, each diagonal of the Bloch inverse is bounded by $B=1/s^2+5/8$.

Let $D_g$ be the degree diagonal. For the normalized Laplacian $D_g^{-1/2}LD_g^{-1/2}$, every eigenvalue $u=1-\cos\theta$ lies in $[0,2]$ by the edge-square bound. The polynomial
$$
 F_n(u)=\left|n^{-1}\sum_{j=0}^{n-1}e^{ij\theta}\right|^2
 \le\min(1,2/(n^2u))
$$
has degree $n-1$ and equals one at zero. For $d>0$ take $n=d+1$. Then $(1-F_n)/u$ reaches only $d-1$ steps, hence contributes nothing to this kernel entry. The inverse normalized Bloch trace is at most $148B$. By positivity and Cauchy, the remaining inverse after degree conjugation is bounded entrywise by $B\min(1,296B/n^2)$.

For $B=A/s^2+C$, the leading term $(A/s^2)\min(1,296A/(n^2s^2))$ integrates over the entire hyperplane to $A\sqrt{296A}/(2\pi^2 n)$. The remainder is at most $296(2AC/s^2+C^2)/n^2$. The integral of $s^{-2}$ is below $1/8$ by comparison with the equal-volume ball of radius $(12\pi^2)^{1/3}$. Since $n\ge2r$, the following uniform bounds hold:

| Premise | $G_{xy}\le c/r+b/r^2$ for $r>0$ | $r_0$ giving $G\le\gamma/2$ | RMS cap in **hops** |
|:--|:--|--:|--:|
| This proof, $A=1$, $C=5/8$ | $0.436/r+40.5/r^2$ | 6810 | 6906 |
| Additional v0.3 Bloch estimate | $0.14321/r+12.21/r^2$ | 2290 | 2388 |

The second line imports only $A=10/21$, $C=1/2$ for $s<1$ and $0.345$ outside from [v0.3 §§6,8](https://github.com/ud-tetra/UD-Physics/blob/f1d69bf8a70c1c53d7646507486cd22ec0c56d08/artifacts/20261230-codex-sph-24446ab4/milestones-v1/files/SPH_Binding_and_Stability_v0.3.md) and [v0.2 §§4–5,10](https://github.com/ud-tetra/UD-Physics/blob/f1d69bf8a70c1c53d7646507486cd22ec0c56d08/artifacts/20261230-codex-sph-24446ab4/milestones-v1/files/SPH_Frozen_Binding_v0.2.md). Its reciprocal-space certificate was not regenerated. Integrate the extra inner terms using $\int_{s<1}s^{-2}d\mu=1/(4\pi^2)$ and inner mass $1/(12\pi^2)$. We have rederived the finite propagation step for **graph hops**, not relabeled the earlier harmonic distance.

**Ground-state estimates.** Write $\lambda=E_2-M$, $K_UY=\lambda Y$. For bounded real multiplier $w$, subtract the real pairing of this equation against $w^2Y$ from the form on $wY$. The remainder is at most the sum over unordered hops of $(w_i-w_j)^2|Y_iY_j|$. For $w=\min(r,N)$ this is at most $14/8=7/4$. By (4), writing $R_N=\|wY\|$,
$$
 \gamma R_N^2\le \langle w^2G\rangle+7/4\le cR_N+b+7/4.
$$
Take the increasing limit and recall $d=2r$. Conversely $r_i+r_j\ge1/2$ at every hop, since the cover graph is bipartite and a slot changes distance by one. Thus the magnitude of the hopping expectation is at most $4\cdot14\|rY\|$. It exceeds 9 by nonnegative diagonal and field energy, giving $d_{\mathrm{rms}}>9/28$.

Set $w=e^{0.003\min((r-r_0)_+,N)}-1$. The same identity and (4) give
$\gamma\|wY\|^2/2\le14(\cosh(0.003/2)-1)(1+\|wY\|)^2$.
The coefficient is below $\gamma/8$, hence
$$
 \Pr(d\ge2r_0+2z)\le\min\{1,(e^{0.003z}-1)^{-2}\}\quad(z>0).
$$

**Absolute matter localization.** Fix an origin and let $\rho=\max(d(x,0),d(y,0))$. Outside growing product balls, the lower limit of the matter form is at least
$$
 \min\{-2\sqrt{20},\ a_U-\sqrt{20}+1/24\},\qquad a_U=\inf\sigma(H_U).
$$
To see this, partition into fixed cubes as in §5, then take a sequence of localized boxes approaching the lower limit. At least one box escapes. If both escape, their local fluxes approach vacuum and the pair diagonal is nonnegative. Otherwise the distant slot has the additional $1/24$ diagonal floor, the other contributes at least $a_U$, and $G$ between them vanishes. Pass to subsequences as needed, then increase the cube size. By $2a_U\ge\lambda$ from the product trial and $\lambda<-9.007846$, the gap over $\lambda$ exceeds $0.0635$ in either case. Hence some finite radius $R_U$ gives that exterior gap. With $w=e^{0.095\min((\rho-R_U)_+,N)}-1$, use the same multiplier proof, now with step one. Since $14(\cosh(0.095)-1)<0.0635$, $\|wY\|$ stays bounded, and $e^{0.095\rho}Y\in\ell^2$. The exponent concerns the amplitude. It supplies neither a uniform center nor an explicit onset radius for the absolute tail.

## 8. Global constrained evolution

**Source and added domain.** Use the transverse canonical normalization of [SPH v0.34 §§1,3,5](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_FULL_TORUS_ENCLOSURE_v0.34.md) and [v0.3 §10](https://github.com/ud-tetra/UD-Physics/blob/f1d69bf8a70c1c53d7646507486cd22ec0c56d08/artifacts/20261230-codex-sph-24446ab4/milestones-v1/files/SPH_Binding_and_Stability_v0.3.md). Extend the static class in §2 by real transverse momentum $p\in\ker D\subset\ell^2(E)$. Use native time and $\mathcal H=M+\langle Y,K_UY\rangle+\|p\|^2/2$. The real phase increments over any finite time belong to $\ell^2(E)$ even though the initial link angles need not. This is a declared infinite-volume continuation, not a proof that arbitrary periodic preparations converge to it.

For site charge $q_x=\sum_y(|Y_{xy}|^2-|Y_{yx}|^2)$ we have $\|q\|_1\le2$ and total zero. For any $q\in\ell^1$, $V=Gq\in c_0$. Define $Bq=D^*V$. In fact
$$
 Bq=\lim_{\mu\downarrow0}D^*(L+\mu I)^{-1}q\quad\text{in }\ell^2,\qquad
 \|Bq\|^2=\langle q,Gq\rangle,\quad DBq=q .
$$
Indeed the massive quadratic forms converge by the uniform kernel bound and absolute summability. In the spectral measure of $q$ this says $\int t^{-1}d\nu_q(t)<\infty$. Dominated convergence with multiplier $\sqrt t/(t+\mu)$ gives the strong limit. Coordinate limits identify it with $D^*V$. There is no square-summability assumption on $V$. The result belongs to the closure of the gradient range, orthogonal to $\ker D$. Hence for current $J\in\ell^1(E)$, $BDJ=(I-P)J$ where $P$ is the orthogonal projection onto $\ker D$.

**Equations and sign.** The Hamiltonian gradients in the transverse tangent space give, with the usual Schrödinger phase lift,
$$
 i\dot Y=K_UY,\qquad \dot U_e=-ip_eU_e,\qquad
 \dot p=P J+\kappa C^*\sin\Phi,\qquad
 J_e=-\partial_{\theta_e}\langle Y,K_UY\rangle .
$$
In matrix notation the two hops are $hY+Yh$. If $a$ is tail and $b$ head, write $A_e=\sum_j\bar Y_{bj}Y_{aj}$ and $B_e=\sum_i\bar Y_{ib}Y_{ia}$. Then
$$
 J_e=-2\Im(e^{i\theta_e}A_e-e^{-i\theta_e}B_e),\qquad \dot q=DJ .
$$
The two terms are the head row probability change minus the head column change. The diagonal interaction has no effect on charge. In a one-edge test with first-slot amplitudes $(1,i)/\sqrt2$ at $(a,b)$, zero phase and a spectator localized on one site, the head charge derivative is $+1$. Reversing the sign of forward hopping phase while keeping the same Gauss law and momentum kick would give the wrong current. The v0.4 static convention uses the matrix entry, not a signed choice of lift.

**Existence.** Fix initial $U^0$, write $U=U^0e^{-i\ell}$ and $\ell(0)=0$. The right side on complex matter viewed as real, $\ell^2$ increments and $\ker D$ is locally Lipschitz. The hopping variation is bounded by $14\|\delta\ell\|_\infty$ per pair via the absolute hopping estimate. Cauchy over edges gives $\|J\|_1\le28\|Y\|^2$; polarization gives the analogous Lipschitz bound on bounded matter sets, and a phase change contributes at most $28\|Y\|^2\|\delta\ell\|_\infty$. Moreover $\sin\Phi^0\in\ell^2$ and the magnetic force is Lipschitz with constant at most $24\kappa$. The local integral equation is a contraction on a bounded ball for sufficiently short time.

Self-adjointness conserves matter norm. The magnetic term is differentiable along the chart since $1+e^{i\Phi}$ is square summable and its increments are controlled by $C\ell$. Its derivative is $-\kappa\langle C^*\sin\Phi,p\rangle$. The matter contribution is $-\langle J,p\rangle$; both cancel the momentum derivative since $Pp=p$. Thus energy is conserved and $Dp=0$ persists. In particular $\|p\|^2/2+M\le\mathcal H+14$ and $\|\ell(s)\|\le|s|\sqrt{2(\mathcal H+14)}$. No bounded time interval can reach a blowup, so the flow exists uniquely for all real native times. At a minimizer the matter phase rotates, $p=0$ and the force vanishes by compact phase variations.

**Gauss reconstruction.** Put $\mathcal E=p+Bq$. Then $D\mathcal E=q$ and $\dot{\mathcal E}=J+\kappa C^*\sin\Phi$. With $\dot\chi=Gq$, $\chi(0)=0$, pass to $\theta'=\theta+D^*\chi$ and $Y'_{xy}=e^{i(\chi_x-\chi_y)}Y_{xy}$. One obtains
$$
 \dot\theta'=\mathcal E,\qquad
 i\dot Y'=(K_{U'}-\operatorname{diag}_{xy}(V_x-V_y))Y' .
$$
The corresponding unreduced energy adds $\|\mathcal E\|^2/2-\langle q,Gq\rangle/2$ to the static functional. Orthogonality reduces that addition to $\|p\|^2/2$. This explains the missing longitudinal term without discarding it twice. A change in the covariance subtraction would be a different model.

## 9. What stays stable

A distance built from fluxes and an independent minimization of matter phases need not control the hopping energy: at fixed links a relative phase change between two neighboring amplitudes may reverse their hopping expectation. Link information must be compared **with** the matter phases.

For every oriented pair-graph path $\eta=(i_0,\ldots,i_k)$ use the product $T_\eta(U)$ of the unit entries of the negative hopping from each next site to the previous one. Use each pair neighbor path including repetitions, and the empty product at $k=0$. Define a feature array
$$
 F_k(U,Y)_\eta=T_\eta(U)Y_{i_k}.
$$
It transforms by the pair gauge at the starting site only. Give the state the Hilbert distance of the three coordinates
$$
 \big(p,\ 1+e^{i\Phi},\ (56^{-k/2} F_k)_{k\ge0}\big),
$$
minimized over a single site gauge and one global matter phase for the whole array. Since $\|F_k\|^2\le28^k\|Y\|^2$, the series converges. The weight 56 is a convenient choice greater than the maximal pair degree, not a coupling. The gauge infimum is attained by pointwise compactness and dominated convergence. The isometric action gives the triangle inequality. For separation, equal fluxes allow alignment of links by flatness of their ratio. After alignment, equality of the arrays along paths starting at one fixed diagonal site $(x,x)$ forces equality of all matter coordinates up to one global phase. Thus this is a metric on gauge classes. Translations act by isometries. The $k=0,1$ arrays control the hopping form by Cauchy, so $\mathcal H$ is continuous in this metric.

To check compatibility with the evolution, strong matter and momentum convergence, strong defect convergence and pointwise link convergence imply feature convergence by truncating the path length and the matter support. Conversely for a convergent sequence in this metric align the arrays, extract pointwise convergent links, and use $k=0$ for strong matter convergence. Any resulting limit lies in the given gauge class. On bounded times the integral equations then yield convergence: the changes at fixed initial increments on the limiting solution tend to zero by dominated convergence for hopping and current, and strong flux convergence for the sine. Integrate these errors and apply the common Lipschitz estimate of §8. Static gauge equivariance and the subsequence criterion give continuous dependence on the quotient.

**Set stability.** Let $\mathcal S$ contain every joint minimizer with zero transverse momentum. The positive energy excess bounds the momentum norm by $\sqrt{2\varepsilon}$. By §6 and feature convergence, any sequence with $\varepsilon\to0$ approaches $\mathcal S$ in this metric: otherwise translate a subsequence to a convergent one to contradict the supposed distance. Energy continuity is uniform near $\mathcal S$ because it is compact modulo translations (also directly by the quadratic forms). For every tolerance there is therefore a neighborhood of $\mathcal S$ whose trajectories remain in that tolerance for all time. The statement is Lyapunov stability of a set. It gives neither asymptotic convergence nor an explicit initial-distance tolerance.

For any finite energy orbit (5) holds at every time. Replacing the far-form floor in its proof by $\Sigma_{2r_0}$, then sending the cutoff and width to infinity, also gives
$$
 \lim_{R\to\infty}\sup_{s\in\mathbb R}\Pr_s(d\ge R)
 \le\min\{1,\varepsilon/(\Sigma-E_2)\}.
$$
This probability conclusion is weaker than a uniform RMS bound along excited trajectories. A small mass can travel very far.

**Hessian audit.** The earlier obstruction concerns a different metric and remains valid. For a compact Lipschitz cutoff taking value one on $[0,2]\times[0,1]^2$ and zero at second coordinate at least two, multiply its evaluation at the tail anchor divided by $N$ by the first-coordinate anchor increment on each link. The uncut increment is a gradient. Its cutoff has squared curl $O(N)$ by finite range and bounded amplitude, so the field second variation is $O(N)$ and the fixed-matter one $O(1)$. At heights $k=0,\ldots,N-1$ take rectangles $[j,j+N]\times[j,j+2N]$ for $0\le j<N$. Distinct horizontal levels and vertical columns give disjoint links even where paths cross at vertices. Each of the $N^2$ loops uses $12N$ covers, has circulation magnitude $N$ and keeps it after any gradient subtraction. Squared distance to gradients is at least $N^3/12$. Hence the joint Hessian cannot dominate a positive multiple of the unweighted link norm squared on the quotient. This is consistent with the different stability metric above.

## 10. Reproducibility and disposition

- **EXACT, finite arithmetic.** [Independent trial](independent.py) · [rational bounds](bounds.py) · [bounds output](bounds.json). Bounds use rational comparisons; the upper energy test uses the full saved fraction. This does not mechanically certify the functional analysis.
- **NUMERICAL.** [Finite equations](flow_check.py) · [output](flow_check.json). A single tetrahedron has 15 sites, 28 links and 18 diamonds. Seed 53034, all 225 complex pair entries, real time interval $[0,1]$, classical fourth-order Runge–Kutta at 32, 64, 128 and 256 steps. No corrective projection during the temporal evolution. Continuity residual about $9.3\times10^{-17}$, reversed-sign control $0.518$, central-difference force discrepancy $2.1\times10^{-11}$. At 256 steps the maximum frame discrepancy was $7.8\times10^{-11}$ and Gauss residual $1.12\times10^{-10}$. These are sampled diagnostics, not rigorous time error enclosures. The separate [96-case test](incidence_check.json) covers the counting amendment in §4.
- **OPEN.** The actual gap, typical RMS size, a certified excess for a specified preparation, uniqueness, stability of one orbit, asymptotic relaxation and a physical measurement map are unresolved. Reducing a trial's upper bound is not a lower bound on the ground energy. No change to the earlier periodic no-go, the frozen ordering or accepted registry.

[Calculation receipt](mathematical_receipt.json) · [Claim ledger](ledger.json) · [Reproduction instructions](README.md)

