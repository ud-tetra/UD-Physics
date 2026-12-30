# Frozen binding on the periodic Kuhn graph

**SPH research addendum v0.2 | 29 December 2026 | Development, no registry entry**

## 1. Does the larger binding gap survive the omitted momenta?

**RESULT — YES, conditional on the stated model and rebuilt local certificate.** In the zero-total-momentum relative fiber, the periodically extended relaxed links bind the conjugate pair more strongly than the all-$\pi$ reference. Each gap is measured from its **own** free-pair threshold. All momenta and all $26^2$ internal channels are covered. Physical promotion = 0.

| Quantity | Proved bound in native energy units | Method |
|:--|:--|:--|
| Reference gap $\Delta_0$ | $0<\Delta_0 \le 0.0002993648125$ | Full-domain upper bound |
| Relaxed gap $\Delta_R$ | $\Delta_R>0.000355025$ | Trial-state lower bound |
| Difference | $\Delta_R-\Delta_0>0.0000556$ | Opposite bounds |
| Ratio | $\Delta_R/\Delta_0>1.185$ | At source strength |

These are one-sided bounds, not estimates of the true gap values. In particular, 18.5% is a floor. The earlier 28.42% increase on one finite window is neither used nor validated as the exact percentage. Its relaxed gap estimate, $0.000325887$, lies below the new lower bound. A small residual in that window did not bound the error outside it.

**Mechanism.** Phase relaxation leaves the bare graph attraction fixed. It changes the moving pair's kinetic energy. The same four-step symmetry forces the two band Hessians to have the same shape, but the relaxed scale is smaller. This explains the **leading** weak-attraction effect (§9). The inequality at full strength needs a global calculation (§§4–8); curvature alone cannot establish it.

**What is fixed.** The finite input is the stationary point isolated by the *rebuilt* $L=4$, $a=1$, $\kappa=1/100$ certificate, not an exact identification with a different archived center or the floating-point iterate. Freeze the link orbits, extend periodically to $\mathbb Z^3$, and remove the extensive constant magnetic background separately in each case. No active infinite-volume stability, physical calibration or independent replication follows.

**Proof dependencies.** The finite certificate and the source action enter through §3. Sections 4–8 also work for any exactly covariant centered phases within the stated error of that center, without assuming the mechanism that selected them. The new nodal inequalities have a fixed-point integer replay (§10). Input provenance, exposure and limits are in §11.

## 2. Carrier, phases and energy convention

Generate the six Kuhn tetrahedra by partial sums of permutations of $e_1,e_2,e_3$. Take all nonempty faces modulo integer translation. This gives 26 types and 74 cover links $e=(i,j,o_e)$ from a simplex to a facet displaced by $o_e$. Keep parallel links. Write $R$ for the edge-by-type matrix with row $e_i^T-e_j^T$, deleting the vertex column, and $O$ for the offsets. In this section $R$ is an incidence matrix; a subscript $R$ elsewhere labels the relaxed state. Define
$$
 Q=I+\mathbf1\mathbf1^T,\quad \chi=(R^TR)^{-1}R^TO,\quad d=O-R\chi,\qquad
 R^Td=0,\quad d^Td=\tfrac{21}{10}Q .
$$
The final identities are exact matrix products in geometry.py. Insert zero for the deleted type in $\chi$. Conjugating by type phases changes offsets to $d_e=o_e+\chi_j-\chi_i$. Use this harmonic gauge on the covering space, with the associated diagonal transition phases at seams.

Let $p=Q^{1/2}q$, $Z=dQ^{-1/2}$, $Q^{-1/2}=I-\mathbf1\mathbf1^T/6$. Equivalently use the isometry to $x=(q_1,q_2,q_3,-\sum q_i)$ in the zero-sum hyperplane. The period lattice there is $2\pi A_3$, with $A_3$ the zero-sum integer vectors. Let $r$ denote distance to the nearest lattice point. Use a nearest representative. Haar probability is
$$
 d\mu=\frac{d^3q}{(2\pi)^3}=\frac{d^3p}{16\pi^3}.
$$
The nearest cell is $\max x_i-\min x_i\le2\pi$: a longer spread permits a root subtraction; otherwise $x\cdot m\le\pi\sum|m_i|\le\pi |m|^2$ for $m\in A_3$. Thus its inradius is $\pi\sqrt2$ and $r\le2\pi$ by the range bound on variance.

Write $L(p)$ for the bare Laplacian, with graph degrees on the diagonal and entries $-e^{iZ_e p}$ plus adjoints, summed on links. Set $G(p)=L(p)^{-1}$ off the origin and $g_i=\int G_{ii}\,d\mu$. At $k_0=0$ take $w_e=1$ for the all-$\pi$ magnetic reference; at $k_R=(\pi/2)\mathbf1$ take $w_e=\bar u_e e^{ik_R\cdot o_e}$, $u_e=e^{i\theta_e}$. The centered one-body matrix $B$ has diagonal $g_i/2$, hopping $-w_e e^{iZ_ep}$ and adjoints. This sign corresponds to the source magnetic term $1+\cos(C\theta)$.

For $F\in L^2(d\mu;\mathbb C^{26\times26})$ with Frobenius norm, define
$$
 \begin{aligned}
 \epsilon&=\min_p\lambda_{\min}B(p),\\
 \mathcal D F&=BF+FB-2\epsilon F,\qquad
 (\mathcal V F)_{ij}(p)=\int G_{ij}(p-s)F_{ij}(s)\,d\mu(s),\\
 \Delta(\lambda)&=-\inf\sigma(\mathcal D-\lambda\mathcal V).
 \end{aligned}
$$
Use consistent lifts in the convolution. Only the hopping is centered; the kernel uses **differences**. Section 4 gives integrability. Fourier coefficients of each kernel vanish at infinity, so the interaction is compact in this fiber. The free minimum zero is the essential threshold. Source strength is $\lambda=1$; §9 separately varies attraction at fixed self-energy.

## 3. Why the relaxed symmetry is exact, conditionally

**Input.** The rebuilt v0.1 enclosure (§11) uses all 64 fibers. At the rational center $c$ its center matter residual is below $10^{-13}$; all excited eigenvalues exceed the center Rayleigh quotient $e_c$ by $3/25$ or more. The reduced configuration gradient is below $3\cdot10^{-13}$, the Hessian floor is $149/114005$, and a third derivative cap is $67062/25$. The qualifications of that arithmetic certificate carry through here.

The chart uses projective matter coordinate $y=(y_c+w)/\sqrt{1+\|w\|^2}$, $w\perp y_c$, and a full link displacement in the cycle space. Within radius $4\cdot10^{-7}$ the Hessian remains positive by subtraction of the derivative cap times the radius. In the smaller $10^{-8}$ ball it exceeds $9/10000$; the quadratic boundary increase exceeds the linear gradient loss. Thus the root is unique in the larger ball and lies within $1/(3\cdot10^9)$ of the center. Translation invariance follows by uniqueness because translations fix the center. Exchange conjugation works the same way.

**The additional step.** Permute the four steps $(e_1,e_2,e_3,-\mathbf1)$ by a unimodular $A$. Each type becomes a type $p(i)$ plus translate $t_i$; $o_{e'}=Ao_e+t_j-t_i$ and $d_{e'}=Ad_e$. These permutations preserve the simplex flags, diamond cosines and bare resistance by relabeling. The centering character at $k_R$ is a legal periodic gauge on side four. Test $w_{e'}/w_e=z_i\bar z_j$ at the rational center by propagating type phases on a tree. The center is **not assumed fixed**. Its maximum residual chord is strictly below $10^{-14}$ in all $24\cdot74$ exact Gaussian-rational comparisons.

After this gauge alignment each angular residual has magnitude below $2\cdot10^{-14}$. Projecting onto cycles removes a gradient by a further type gauge. The uniform lift has norm multiplier $8$; permutations preserve the cycle space. The transformed root therefore admits a link displacement of norm at most
$$
 \rho=\frac1{3\cdot10^9}+8\cdot9\cdot2\cdot10^{-14}.
$$
The matter eigenvalue at the original root is the ground one: closeness of the ray to $y_c$, $\|K\|<30$ and $\|\delta K\|\le3\rho$ place it far below $e_c+3/25-3\rho$. The transformed state is unitarily equivalent, hence also ground. Project its eigen-equation on the excited space of $K_c$; its eigenvalue is at most $e_c+3\rho$ by the trial $y_c$. The sine of its angle to $y_c$ is bounded by
$$
 s\le(3\rho+10^{-13})/(3/25-3\rho)<10^{-8}.
$$
Here the second numerator term bounds the angle contribution of $y_c$ itself before division. The chart norm is the tangent of that angle, below $2s$. The transformed stationary point lies inside the uniqueness ball. It must equal the original point there. The chosen gauges after centering are type gauges, so equality gives the required **infinite-stencil** phase covariance, not just equality of a finite list of spectra.

Consequently $E(A^{-T}q)=E(q)$ for the centered lowest band, by diagonal unitary conjugation. No nonzero vector is invariant in the zero-sum representation. At a simple center, the gradient vanishes and $AHA^T=H$ for its Hessian. Coordinate permutations give common diagonal and off-diagonal entries; exchanging a coordinate step with the fourth forces their ratio to be $2:1$ in that order, i.e. $H=bQ$. Equivalently, the Hessian in $p$ is $bI$. This is exact tensor shape, not an assumed metric of spacetime.

## 4. The singular Green kernel

Write $A=10/21$ from here on. The following estimates control **all** internal channels, not an assumed one-channel interaction. For any vector $s$ and nonzero nearest $p$,
$$
 s^*G(p)s\ \ge\ A|\mathbf1^*s|^2/r^2,\qquad
 |G_{ij}(p)|\ \le\ A/r^2+1/2 .
$$
Indeed $L$ is a phase incidence Gram. Zero energy forces constant modulus and trivial accumulated phase on every loop. Paths connecting a vertex to each coordinate neighbor then force trivial momentum modulo periods. Thus $L$ is positive off zero. Its constant-vector energy is $\sum_e2(1-\cos Z_ep)\le(21/10)r^2$, giving the lower bound by Cauchy in the $L$ metric. Positivity reduces the upper bound to diagonal entries.

**Near zero.** Pin type $j$ to one and eliminate the rest, indexed by $S$. The reciprocal of $G_{jj}$ is the minimum energy and is
$$
 \mathbf1^*L\mathbf1 - (L\mathbf1)_S^*L_{SS}^{-1}(L\mathbf1)_S .
$$
The absolute entries of this Dirichlet inverse are bounded by $L_{SS}(0)^{-1}$: expand the killed walk in paths, discard unit phases, and use connectivity to the pinned type for convergence. Harmonicity cancels all linear terms of $L\mathbf1$. For $n=p/r$ and $v=\mathrm{vec}(nn^T)$ let $J_i=\tfrac12\sum_{e\ni i}\mathrm{vec}(Z_e^TZ_e)^T$. Then $|(L\mathbf1)_i|\le r^2 J_i v$.

The exact matrix check in local.py bounds $v^TB_jv<1.38$ for $B_j=J_S^TL_{SS}(0)^{-1}J_S$. In detail, write $t=\mathrm{vec}(I)$ and $P=I-tt^T/3$. Then $\|Pv\|^2=2/3$, and the code checks $PB_jP\prec .011I$ and
$$
 t^TB_jt/9+\sqrt{8/27}\|PB_jt\|+(2/3)\,.011<1.38
$$
by squaring the nonnegative comparison. This covers all directions. Since $\max\|Z_e\|\le1/2$, the cosine lower bound gives
$$
 G_{jj}^{-1}\ge 2.1 r^2-(1.38+2.1/48)r^4 .
$$
For $0<r\le .66$ inversion gives the stated diagonal bound.

**Derivative control.** For $L$ or either $B$, the first four directional operator derivatives in any unit direction have norm at most $1.77,.725,.363,.182$. Group even and odd simplex dimensions: the derivative has norm equal to that of one rectangular block. Bound by the block Frobenius norm. For each link, multiply the squared contribution by its type-pair multiplicity $m_e$ before summing (Cauchy). The two exact tests are
$$
 Z^T\mathrm{diag}(m)Z\prec1.77^2I,\qquad
 U^T\mathrm{diag}(m)U\prec.725^2I,\quad U_e=\mathrm{vec}(Z_e^TZ_e)^T.
$$
The higher orders follow by an extra factor $1/2$ per order. These estimates include parallel links. Section 5 completes the upper bound away from zero.

## 5. From 304,241 classes to the full torus

Use $h=2\pi/192$ in the zero-sum hyperplane. The integer 192 is a resolution choice here, unrelated to any exposure carrier. Sort four residues with sum zero modulo 192 and subtract 192 from the largest entries until the sum vanishes. The spread is at most 192, so these are nearest representatives. Weight by $24/\prod m_i!$ for residue multiplicities. The weights sum to $192^3=7{,}077{,}888$. The five type orbits have sizes $1,4,3,12,6$.

**Interpolation lemma.** Split $x/h$ into integer floors and fractions $f_i$. Their sum of fractions is an integer. Express $f$ as a mixture of zero-one vectors of that weight: the cube cut by this sum has only integral vertices since two fractional coordinates admit a perturbation and one is impossible. Choose the unique minimum squared-norm probability vector among such mixtures to preserve translation and inversion symmetry. The nodal distribution reproduces $x$, has distances at most $2h$ and mean square distance $h^2\sum f_i(1-f_i)\le h^2$. Its integrated mass at each node is $192^{-3}$ by translation. Conditional on a node, the mean displacement vanishes by inversion and the mean square is at most $h^2$ by translation and averaging. Use local lifts at seams.

Hence matrix interpolation costs at most $.725h^2/2$ in either direction, below $\delta=.000390$ with slack for §10. The inverse inequality $(\sum t_iH_i)^{-1}\preceq \sum t_iH_i^{-1}$ on positive matrices follows by maximizing $2\Re z^*y-y^*Hy$ over $y$. At nodes with $r>.56$ the inverse of the rounded matrix approximating $L-\delta I$ is tested with the rounding convention of §10 and has diagonal at most $A/r^2+.34$. At $r\ge .66$ every interpolation node qualifies. In estimating the interpolation of $r^{-2}$, a seam matters: the nearest lift can switch. Outside the seam neighborhood use the Hessian bound $6/(r-2h)^4$ along a common lift. The excess is at most $3Ah^2/(.66-2h)^4<.16$. If a lift switches, the center and all vertices have torus radius at least $\pi\sqrt2-4h>4.30$, so even the entire term $A/4.30^2$ fits the spare $.16$. This proves §4 globally.

**Self-energy.** Lower-bound the integral at each type by conditioning on a node and applying inverse convexity to its mean matrix, bounded above by $L_{\rm node}+\delta I$. Upper-bound by interpolating the shifted inverses (rounded in the matrix before inversion, with the preceding slack), retaining all nodes with $r>.20$ and adding the entire near-cell region. If any omitted node participates, $r<.267$; its contribution is bounded by $(A\cdot.267+.5\cdot.267^3/3)/(4\pi^2)$. Overlap only enlarges the upper bound. Summation gives:

| Type | Lower, down | Upper, up | Comparison diagonal $g^0$ |
|:--|--:|--:|--:|
| Vertex | .115481 | .117986 | .11677776 |
| Edge, orbit of four | .193986 | .196531 | .19530576 |
| Edge, orbit of three | .243124 | .245682 | .24445198 |
| Triangle | .299094 | .301692 | .30044366 |
| Tetrahedron | .374106 | .376753 | .37548284 |

Thus $|g_i-g_i^0|<.0014$ uniformly. The rational phase center, the reported dyadic approximation to it and the enclosed root change the one-body stencil by less than $10^{-8}$ in norm (maximum degree 14). Use $.000701$ as the combined one-body allowance.

## 6. Local band witnesses and global minima

**Center.** In local.py, floating eigenvectors only propose rational witnesses. For nominal $\widehat B$ at zero using $g^0$ and phases rounded at $2^{-44}$, put $K=\widehat B-\hat e$. The direction for the witness is $q=(1,0,0)$, of length $\sqrt2$ in $p$. The code uses unscaled derivatives along that $q$ and divides the quadratic expressions by two. Below $J,L_2$ and $y$ denote the unit-direction derivatives and response. The rational tests certify
$$
 \begin{gathered}
 |\|v_0\|^2-1|<10^{-11},\quad
 \|Kv_0\|,\ \|Ky+Jv_0\|,\ |v_0^*y|<10^{-10},\\
 K+5v_0v_0^*\succ mI,\qquad
 |v_0^*L_2v_0+2\Re(y^*Jv_0)-\hat b|<10^{-6}.
 \end{gathered}
$$

| Background | $m$ | $\hat e$ within $10^{-6}$ of | $\lVert Jv_0\rVert$ below | $\lVert y\rVert$ below | $\hat b$ |
|:--|--:|--:|--:|--:|--:|
| Reference | 4.43 | −6.740946 | .045 | .0066 | .332893 |
| Relaxed | 1.51 | −4.530494 | .538 | .094 | .250030 |

By min-max the second nominal eigenvalue is at least $\hat e+m$; the small residual isolates the ground. With $u=.000701$ allowing rounding and perturbation, the true center ground $v$ is simple, $|E(0)-\hat e|\le u$, the gap exceeds $m-2u$, and projecting the residual gives sine at most $u/(m-u)$. After phase alignment $\|v-v_0\|\le V$, with $V=.00016,.00047$ respectively. Use $Y,j$ for the response and derivative caps in the table.

The true directional response $x$ solves $(B-E)x=-B'v$ on $v^\perp$ since the first derivative vanishes. The error of $y$ projected there is bounded by its residual over the gap; the remaining component uses $|v^*y|$. Specifically
$$
 D_x=\frac{1.77V+2uY+10^{-8}}{m-2u}+VY+10^{-9}\ \ge\ \|x-y\|.
$$
Differentiating the eigen-equation again gives $b=v^*B''v+2\Re x^*B'v$. Its error against the nominal expression is at most $2(.725)V+2[1.77VY+(j+1.77V)D_x]+10^{-8}$, below $.00025,.0016$. The derivative perturbation itself is below $10^{-9}$ because the $g$ error is constant in momentum. Include $10^{-6}$ for the witness rounding. Consequently
$$
 .3326<b_0<.3332,\qquad .248<b_R<.252,\qquad \|x_R\|<.096.
$$
The norms of $B'v$ and $x$ are independent of unit direction: their squared norms are invariant quadratic forms by the same covariance as in §3, with the response projected orthogonal to $v$. Write $X$ for the real-linear derivative map with $Xn=x$.

### 6.1. Matching the small ball to the exterior

**Reference ball.** For $r\le.65$, in the positive ground vector $v$ the Rayleigh increase is at least $.333(1-r^2/48)r^2/2$ and at most $.17r^2$. Use the cosine bounds and $v^*B''v\in(.333,.34)$ from the direct witness $.333476\ldots$ and §6 perturbation. The off-diagonal coupling to $v^\perp$ is at most
$$
 r(.046+.13r+.061r^2).
$$
For the second-order term, local.py verifies that the map $\mathrm{vec}(nn^T)\mapsto P_{v_0}^\perp B''[n,n]v_0$ has norm below $.256$ via its $9\times9$ Gram matrix. Replacing the vector and its projection costs less than $.004$ on unit directions by §6. Use $.363/6$ for the remainder. The complement at the Rayleigh level has floor $4.42-1.77r-.17r^2$. Completing the square yields
$$
 \frac{2(E_0(p)-E_0(0))}{r^2}\ge .333(1-r^2/48)
 -\frac{2(.046+.13r+.061r^2)^2}{4.42-1.77r-.17r^2}
 > \frac{.325}{1+.1r^2}.
$$
The last comparison uses 65 rational subintervals, evaluating the decreasing left side at the right endpoint and the decreasing target at the left.

**Relaxed ball and trial vector.** Let $u(p)=(v+Xp)/\sqrt{1+\|Xp\|^2}$ and $T(p)=2u(p)^*(B(p)-E_R(0))u(p)$. Before normalization the quadratic term is $b_Rr^2$ by the response equation. With $x_*=.096$, the odd remainder has magnitude at most $.30r^3$, from $2(.363/6+.725x_*+1.77x_*^2)$. For the even remainder the cap is $.046r^4$, from $2(.182/24+.363x_*/3+.725x_*^2/2)$. These follow by Taylor expansion in the two factors $v+Xp$ and the hopping exponential. In particular the even part of $T$ is bounded above by $.252r^2+.046r^4$.

For $r\le.28$, a lower bound before normalization is $(.248-.30r)r^2$: use the **full** third-order remainder after the quadratic term, with the same $.30$ derivative bound. The residual at $E_R(0)$ is at most $(.725/2+1.77x_*)r^2$ by cancellation of the first-order term. The second eigenvalue relative to $E_R(0)$ exceeds $1.50-1.77r$. On the spectrum of $D=B(p)-E_R(0)$, the polynomial $z-z^2/(1.50-1.77r)$ is nonpositive on all but possibly the lowest level. Its expectation in $u(p)$ is strictly positive for $0<r\le.28$ by these bounds (bounds.py). Thus $D\succ0$ there.

**Exterior.** For nodal $r>.58$ (reference) or $r>.21$ (relaxed), the verified nominal pair lower test is $2(\widehat B-e_{\rm tab}I)\succeq(f+.00390)I$, up to less than $10^{-8}$ in norm. Here $f=.325r^2/(1+.1r^2)$ for the reference and zero for the relaxed case. Above $4.31$ the integer test uses radius $6.30$ to cover seam changes. Any changing lift crosses a face with torus distance at least $\pi\sqrt2$, so its vertex qualifies. If the center has $r>5$, all contributing nodes qualify for the cap and directly dominate the target. Otherwise every contributing lift has length below $5+2h<6.30$.

Along any lift the reference profile Hessian is bounded below by $-.163I$ (its radial eigenvalue is $.65(1-3s)/(1+s)^3$, $s=.1r^2$). The profile interpolation loss is at most $.082h^2$. Beyond either ball all nodes meet their cutoff. The reserve $.00390$ exceeds $4(.000701)+.000002+2(.363)h^2+.082h^2+10^{-8}$. This covers the operator and threshold shifts, nominal energy rounding, both interpolations and matrix rounding. Thus both centers are unique global minima modulo periods and
$$
 \mathcal D_0(p)\succeq\frac{.325r^2}{1+.1r^2}I
$$
on the entire reference fiber.

## 7. Upper bound: even the omitted reference modes are covered

Let $k(p)=r^{-2}$ and $w(p)=(r^2+t^2)^{-1}$. Use the scalar envelope $Ak+1/2$ on the Frobenius norm from §4. Set
$$
 \beta=.325,\quad t=.03035,\quad \delta_*=\beta t^2,\quad
 a_*=1/\beta,\quad d_*=.31,\quad K=7,\quad W=w+K .
$$
By §6 the reciprocal shifted kinetic floor is at most $a_*w+d_*$ (use $.1/\beta<.31$). It suffices to show
$$
 (Ak+1/2)*[(a_*w+d_*)W]<W.
$$
Indeed with $h_0=(a_*w+d_*)W$, integrate $2f(p)f(s)\le f(p)^2h_0(s)/h_0(p)+f(s)^2h_0(p)/h_0(s)$ against the symmetric positive envelope for $f=\|F\|_F$. The convolution is then dominated in form by $\mathcal D_0+\delta_*$. This argument excludes an unseen, more strongly bound reference channel as well as an omitted scalar tail.

**Convolution facts.** Write $S=1/(16\pi t)$ and $U=1/8$. We have $\int w^2d\mu\le S$ by extending to space, and $\int w\le\int k<U$ by replacing the cell with a centered ball of the same volume (radius $(12\pi^2)^{1/3}$). On the full Euclidean cover in the same measure,
$$
 k*w=\frac{\arctan(r/t)}{8\pi r}\le\frac{\sqrt{w}}{16},\qquad k*w^2=S w .
$$
To derive the first identity combine the two denominators by $1/(ab)=\int_0^1[za+(1-z)b]^{-2}dz$, translate, and integrate the squared denominator radially. The remaining integral is $\int_0^1[(1-z)(t^2+zr^2)]^{-1/2}dz/(16\pi)$. Use $\sin u\ge2u/\pi$ and differentiate in $t$ for the second identity.

**Torus control.** Put $N=a_*K+d_*$ and $C=(a_*S+NU+d_*K)/2+A d_*K U$. If $r\le R=2.2$, the convolution with input radius $\le R$ has no wrap since $2R<\pi\sqrt2$. Extend that part to space. On the rest bound $w$ by $1/R^2$. The left side is at most
$$
 A a_*S w+\frac{AN}{16}\sqrt{w}+C+AU(a_*/R^4+N/R^2).
$$
The quadratic in $\sqrt w$ obtained by subtracting this from $W$ has positive leading coefficient and minimum above $.46$. If $r>R$, split the input at $l=1.1$. On the inner part $k(p-s)\le l^{-2}$ by torus distance; on the outer part $w(s)\le l^{-2}$. The upper bound is then
$$
 C+A[a_*(S/l^2+U/l^4)+2NU/l^2]<K-.34 .
$$
The rational checks in bounds.py use outward bounds on $\pi$. Therefore $\Delta_0\le4789837/16000000000$. The proof is global, without any hypothesis on the fraction of norm retained in a window.

## 8. Lower bound: one admissible relaxed state suffices

Take $t=.037$, cutoff $R=.60$, and $w=(r^2+t^2)^{-1}$ anew. On the nearest cell use
$$
 F(p)=\mathbf1_{\{r\le R\}}w(p)^2 u(p)u(p)^*,
$$
where $u$ is the normalized, first-order response vector of §6.1. This trial in the full matrix space is only for a **lower** bound on binding. A sharp cutoff is allowed in this bounded momentum-space form. Differences on its support do not wrap.

The map $x\mapsto(v+x)/\sqrt{1+\|x\|^2}$ on $v^\perp$ has differential norm at most one (orthogonal projection onto the real tangent divided by the norm). Hence $|\langle u(p),u(s)\rangle|^2\ge1-.096^2|p-s|^2$. In the matrix attraction form the relevant vector has entries $u_i(p)\overline{u_i(s)}$. The lower metric Cauchy bound in §4 therefore gives the scalar kernel floor $A/|p-s|^2-A(.096)^2$. No assumption of entrywise positivity of the complex matrix kernel is needed.

Let $I_j=\int_{\mathbb R^3}w^j\,d\mu$ in the cover measure. Direct radial integration (put $r=t\tan u$) gives
$$
 I_2=\frac1{16\pi t},\qquad I_4=\frac1{128\pi t^5},\qquad
 I_3=2t^2I_4,\qquad
 \frac{\int(r^2,r^4)w^4\,d\mu}{I_4}=(t^2,5t^4).
$$
By §7 the full scalar attraction numerator is $A I_2 I_3$. Removing pairs with one or both arguments outside the support costs at most $2A I_2\int_{r>R}w^3d\mu$; bounding $w^3$ by $r^{-6}$ gives a relative loss of at most $32(t/R)^3/(3\pi)$. The overlap loss is at most $A(.096)^2 I_2^2$. The odd kinetic term integrates to zero by reflection of the **trial support**; no time reversal of the relaxed background was assumed. The even bound in §6.1 applies throughout the support.

Subtract the kinetic cost. The resulting numerator is positive, so using $I_4$ as an **upper** bound on the actual squared norm preserves a lower bound:
$$
 \Delta_R\ge\frac{At}{8\pi}
 \left(1-\frac{32}{3\pi}(t/R)^3\right)
 -\frac{A(.096)^2t^3}{2\pi}-.252t^2-5(.046)t^4
 >.000355025 .
$$
The lower bound on attraction before overlap loss is $.0007004798$ rounded down, the overlap loss is below $3.54\cdot10^{-8}$, and the kinetic allowance is $.00034541905703$. Section 7 and this inequality decide the ordering at $\lambda=1$.

## 9. What curvature predicts, and when

**DERIVED — weak-attraction theorem.** Fix the one-body stencil, including its self-energy. Multiply only $\mathcal V$ by $\lambda>0$. For either background here, or under the same kernel estimates, simple unique quadratic minimum and smooth band assumptions,
$$
 \lim_{\lambda\downarrow0}\frac{\Delta(\lambda)}{\lambda^2}
 =\frac{A^2}{256\pi^2 b},\qquad
 \lim_{\lambda\downarrow0}\frac{\Delta_R(\lambda)}{\Delta_0(\lambda)}
 =\frac{b_0}{b_R}.
$$

**Lower limit.** Use §8 with any fixed sufficiently small cutoff and $t=\lambda A/(16\pi b)$. For a simple twice differentiable band the trial response gives kinetic $br^2+o(r^2)$; here the even remainder is $O(r^4)$. The normalized upper cost is $bt^2+o(t^2)$ by the moments in §8. The attraction yields $\lambda At/(8\pi)$ at leading order; cutoff and overlap losses are $o(\lambda^2)$. This proves the required lower limit and also strictly positive reference binding for small $\lambda$. The trial has positive attraction, so evaluating that same trial at $\lambda=1$ proves $\Delta_0>0$.

**Upper limit.** Fix $0<\beta<b$ and $\zeta>0$. The global free kinetic floor dominates $\beta r^2$ near zero and has positive infimum off a neighborhood by compactness and uniqueness. Thus its shifted inverse is at most $\beta^{-1}w+d$ for some finite $d$ independent of $t$, with shift $\beta t^2$. Repeat §7 with $t=(1+\zeta)\lambda A/(16\pi\beta)$ and multiply the convolution by $\lambda$. The leading coefficient is $1/(1+\zeta)<1$. As $\lambda$ decreases, the remaining constant terms tend to finite limits independent of the fixed $K$: only terms containing $\lambda S$ survive. The square-root coefficient is $O(\lambda)$ for fixed $K$; its completed-square penalty tends to zero. Choose $K$ first above both limiting constants, then $\lambda$ small. This gives the upper limit after $\zeta\downarrow0$ and $\beta\uparrow b$.

**Interpretation.** The bounds on $b$ enclose the limiting ratio between $1.3198$ and $1.3436$. The numerical central value is about $1.3314$. It cannot be substituted for the full-strength ratio. Under $D_G=(21/10)Q$, the relative kinetic coefficient in graph coordinates is $b/(21/10)$; the one-body Taylor coefficient includes one extra factor of $1/2$. The calculation agrees with the v0.32 §2 reference comparator after that conversion. The new result supplies a limiting proof and a different, global argument at source strength.

No dynamical screening, active field response or clock conversion is used. The branch in this section is a diagnostic deformation of the frozen pair problem, not an inferred change in a microscopic parameter.

## 10. Arithmetic certificate and independent checks

**Finite premise.** All 51 payload digests in the v0.1 rebuild passed. We executed the incidence, saved center, saved response and budget scripts against a fresh extraction. The center and all saved-response receipts matched the supplied checksums. Results: 64 graph inverses, 128 one-body inertia tests, 36 response blocks covering 64 frequencies. The largest inflated compact response residual was below $.000667$ and the largest shifted-factor residual below $6.0\cdot10^{-17}$. This reuses the rebuild's IEEE operator-error model and its supplied witnesses. It is constructor replay, not independent authentication or a new exact-integer proof of every finite Hessian entry.

**New infinite-domain checks.** geometry.py uses exact fractions for all gauge chords. local.py uses exact Gram inequalities and rational Schur complements, realifying Hermitian matrices when necessary. Two nodal routes were run: floating proposals with residual checks (grid.py and exterior.py), and a separate fixed-point proof (integer_grid.py and fixed.cpp). The latter alone is sufficient for the nodal inequalities. Symmetry is used on the **true** matrices; no exact symmetry of the rounded numerical center is required.

1. Set $S=2^{46}$. The exact offsets satisfy $20d\in\mathbb Z^{74\times3}$. Grid phases use $3840$th roots. Bound $\pi$ using $16\arctan(1/5)-4\arctan(1/239)$ and alternating remainders. Quarter-turn reduction and rational Taylor terms through degrees 24 and 25 give error below $10^{-19}$ before fixed-point rounding. The rounded sine/cosine components are within $1/S$. Round the rational center similarly, multiply and truncate. Per entry the error of a single link component is below $6/S$; summed operator error, including diagonal rounding, is below $10^{-10}$ by the degree bound 14. Profile radii use rational outward bounds. The Green shifts are $\pm.000390$, leaving more than $10^{-6}$ beyond the interpolation requirement.
2. To certify positivity of a rounded matrix, subtract $4096/S$ times the identity. In each trailing Hermitian Schur block, truncate each component of the rank-one update towards zero at scale $S$. This equals perturbing just that trailing block of the original matrix by less than $\sqrt2/S$ per entry: previous pivots and columns are unchanged. The sum of operator errors is below $26^2\sqrt2/S<4096/S$. All computed pivots must be positive. Thus the unshifted rounded test matrix is strictly positive. Component bounds of $32S$ on elimination entries, $20S$ on inputs and $2000S$ on inverse proposals keep products and sums within signed 128 bits; all retained entries fit signed 64 bits.
3. For the two inverse tests, round a proposed inverse to a Hermitian matrix $X$. Verify $MX-I$ directly with integer products, below $10^{-9}$ per real or imaginary component. The spectral radius is below $4\cdot10^{-8}$. Since $MX$ is similar to $M^{1/2}XM^{1/2}$, multiplying the proposed diagonals by $.999999$ and $1.000001$ brackets the true inverse diagonals. Exact integer orbit sums and the near-cell allowance give §5. The nodal regular cap uses $.3399$ before inflation and radius rounding, below $.34$ afterwards on the tested domain.
4. The fixed-point run retains all $7{,}077{,}888$ lower shifted tests by multiplicity, $7{,}077{,}429$ upper tests, $7{,}066{,}039$ reference exterior tests and $7{,}077{,}333$ relaxed exterior tests. Exact rational sums and counts are in integer_grid.json. These are not independent observations.

## 11. Source trail and decision record

**Version boundary.** This addendum extends the private Priority 96 replay v0.1, §§3–5 (source archive). It replaces the open ordering status **only for the frozen relative problem defined in §2**. It does not alter the earlier results or claim that the floating and rational centers coincide. The source results and earlier windows were known. Trial scales, comparison constants and grids were selected during proof development, not from a blinded prediction. They are proof witnesses, not fitted interaction parameters.

**Source dependencies.**

- SPH quantitative v0.32, §§1–2 (source archive): frozen reference, conductivity tensor, trial comparison and earlier effective-mass estimate. The graph builder periodic_v031.py is byte-identical to the copy in the rebuilt archive. The correction to the offset uses the sign of the stated directed link.
- [SPH full torus v0.34, §§1–4 and §6](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_FULL_TORUS_ENCLOSURE_v0.34.md): action, reduced chart, arithmetic premises, conjugate pairing, unmodified Green operator and conditional existence result. Draft [UD-Physics PR 493](https://github.com/ud-tetra/UD-Physics/pull/493), pinned commit 1069e2023896. The earlier common lower bound did not order the two gaps.
- Rebuilt finite-torus certificate v0.1, README and saved center (source archive) and Priority 99 response v0.1, rounding audit (source archive): finite premise and exact center used here. This is a distinct archive from the original v0.34 witness sets. Its SHA-256 and exact file names are in the bundle. Conditional enclosure addendum v0.1, derivation (source archive) supplies the enlarged uniqueness ball formula, applied here to the rebuilt bounds.
- Project governance: UD Governance CRL-2 Subdivision v1.0, §§2–5, and Coefficient Provenance Ledger v0.39, canonical ledger. Only a development claim is made. The project [public reading edition](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/) is context, not the operator source. Document links to private files require access.

**Decision.** Accept the symmetry implication, strict ordering and weak limit subject to their premises for development review. Freeze extrapolation of a fixed finite-window percentage, identification of the weak limit with the source ratio, active infinite stability, and physical interpretation. A failure in the finite certificate removes the identification of the exact relaxed state; it does not change the abstract inequalities for a stencil satisfying the explicit hypotheses.

**Next discriminant.** Reverse the proof directions to enclose both exact gaps on both sides. A relaxed upper bound is especially informative because it would test whether the weak-limit ratio persists at unit strength. Independent reproduction should target the gauge-to-uniqueness step, the integer Schur rounding proof and the momentum measure.

