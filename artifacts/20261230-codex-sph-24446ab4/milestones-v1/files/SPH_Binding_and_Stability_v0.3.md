# Binding, localization and active stability on the Kuhn graph

**SPH addendum v0.3 | 29 December 2026 | Development, no registry entry**

## 1. Binding versus the cost of sustaining the background

**RESULT — EXACT CONDITIONAL.** On the infinite periodic graph, the frozen relaxed background binds the conjugate pair between 27.9% and 43.0% more strongly than the frozen reference. One normalized pair cannot sustain that same background as a static active solution in infinite volume. These statements concern different operators.

| Frozen background | Lower bound | Upper bound | RMS separation |
|:--|--:|--:|--:|
| Reference | .00026928 | .000278 | $35<R_0<619$ |
| Relaxed | .00035563 | .000385 | $20<R_R<486$ |

The energy intervals are measured from separate free thresholds in the zero-total-momentum fiber. They contain every internal channel and all momenta. The radius uses harmonic graph coordinates. The two radius intervals overlap. The energy difference lies strictly between .00007763 and .00011572.

$$
 \frac{35563}{27800}<\frac{\Delta_R}{\Delta_0}<\frac{875}{612}.
$$
The weak-attraction ratio near $1.3314$ is compatible with the full-strength result. Equality is unproved. Neither these intervals nor the earlier finite-window estimates are measurements.

**Why the distinction matters.** Holding the links fixed changes the kinetic price of localizing the pair. Allowing them to evolve adds a separate requirement: the matter current must balance the magnetic force. Repeating the same nonstationary magnetic pattern increases the required current in proportion to volume. The total current available from one normalized pair stays bounded. The first cubic side excluded by this test is six translation cells.

**Disposition.** The supplied scalar witnesses B and C omit a necessary global inequality. A replacement proof passes below .000400 without increasing the earlier relaxed curvature floor. The finite-state premise is the rebuilt certificate used by v0.2. This is a constructor calculation; independent replication and physical correspondence remain open. Physical promotion = 0.

## 2. Model and dependencies

**Geometry.** Use the 26 nonempty simplex types, 74 upper-to-lower cover links (plus their reverses) and 72 diamond orbits of the translated three-dimensional Kuhn complex. A translation cell has six tetrahedra. Keep the source parameters $a=1$ and $\kappa=1/100$. Write $o_e$ for a link displacement and $R$ for the edge-by-type signed incidence with vertex column removed. In the harmonic gauge of v0.2 §2,
$$
 \chi=(R^TR)^{-1}R^TO,\quad d=O-R\chi,\quad
 Q=I+\mathbf1\mathbf1^T,\quad Z=dQ^{-1/2},\quad Z^TZ=(21/10)I.
$$
The deleted row of $\chi$ is zero. The metric is the norm of $p=Q^{1/2}q$, or equivalently that of $(q_1,q_2,q_3,-\sum q_i)$ in the zero-sum hyperplane. The period lattice is $2\pi A_3$, the inradius is $\pi\sqrt2$, $r$ is distance from the closest period, and $d\mu=d^3p/(16\pi^3)$ has mass one. Relative positions in §8 are dual to this convention.

**Energy.** The bare Laplacian $L$ has entries $-e^{iZ_ep}$ and their adjoints, plus the degree diagonal. Put $G=L^{-1}$ off zero, $g_i=\int G_{ii}d\mu$. The centered one-body operator $B$ uses the same hopping factors times $w_e$ and diagonal $g_i/2$. Use $w_e=1$ for the reference and $w_e=\bar u_e e^{i(\pi/2)\mathbf1\cdot o_e}$ for the relaxed state. Here $u_e$ is the link phase in the source chart. Define $E(p)=\lambda_{\min}B(p)$, $\epsilon=E(0)$ and $D(p)=2(E(p)-\epsilon)$.

For a square-integrable matrix field with Frobenius norm, the relative operator and gap are
$$
 \begin{aligned}
 (\mathcal D F)(p)&=B(p)F(p)+F(p)B(p)-2\epsilon F(p),\\
 (\mathcal V F)_{ij}(p)&=\int G_{ij}(p-s)F_{ij}(s)\,d\mu(s),\\
 \Delta(\lambda)&=-\inf\sigma(\mathcal D-\lambda\mathcal V).
 \end{aligned}
$$
The source uses $\lambda=1$; $1.3$ is a proof parameter at fixed one-body terms. The attraction is compact in the relative fiber. A positive gap therefore gives a normalized ground eigenstate.

**Imported premises.** v0.2 §§3–6 establish the unique center minima, $S_4$ covariance, Green bounds, self-energy intervals and center response estimates for the rebuilt state. Each use below is conditional on those premises. §§10–11 instead use the active source action. Changing magnetic sign, pair normalization or site density changes that problem.

## 3. Audit of the proposed upper bounds

**EXACT — scalar arithmetic.** With $A=10/21$, $a_*=1/\beta$, $U=1/8$, $S=1/(16\pi t)$ and $N=a_*K+d_*$, the two scalar checks in v0.2 §7 have positive margins for the supplied inputs. The exact products exceed the pasted decimals, which are too small to serve as outward bounds.

| Witness | $\beta,c$ | $d_*$ | $K,t$ | Exact $\beta t^2$ |
|:--|--:|--:|--:|--:|
| B | .242, .02 | $5121/60500$ | 6.85, .04132 | .0004131768608 |
| C | .246, .01 | $10246/246000$ | 6.50, .04044 | .0004023068256 |

For output radius at most $R$, choosing the same input radius requires $2R\le\pi\sqrt2$. Thus $2.2$ is convenient, not maximal; $2.22$ also works. For output radius above $R$, splitting the input at $0<l<R$ gives the outer contribution
$$
 A\left[a_*\left(\frac{S}{(R-l)^2}+\frac{U}{l^4}\right)
 +NU\left(\frac1{(R-l)^2}+\frac1{l^2}\right)\right].
$$
The near-origin part is at distance at least $R-l$, while the tail weight is bounded using $l$. Replacing both by $l$ is a special choice at $R=2l$. With $R=2.2$, reducing $l$ from $1.1$ to $1.095$ **increases** the outer margin: approximately .01219 to .01600 for B and .13859 to .14249 for C. Even the coarser symmetric formula is continuous with strict slack at $1.1$, precluding failure for every smaller value.

**NO-GO — global use of the two kinetic floors.** Take $q=(36/125)(1,1,1)$, so $r^2=15552/15625$. In directions.py a rational vector proposed by a numerical eigenvector gives a negative form for $\widehat B(q)+4.428I$. The exponential is expanded through degree 18 at arguments of absolute value below $1/2$; the remainder per edge is at most $2^{-19}/19!$. The phase and diagonal allowances of v0.2 bound the total perturbation by .000701 per matrix. With the nominal center energy above $-4.530495$,
$$
 D_R(p)<2(-4.428+4.530495+2\cdot.000701)<.209 .
$$
At this same point the proposed $\beta r^2/(1+cr^2)$ values exceed $.236$ and $.242$. Even the shifted inverse cap $(D_R+\beta t^2)^{-1}\le a_*/(r^2+t^2)+d_*$ fails here (audit.py). A local proof on .020 or .0066 supplies no exterior estimate. This rejects the proposed **proofs**, not the loose conclusions, which §7 now implies independently.

The value $t=A/(16\pi\beta)$ zeros one leading coefficient in a sufficient scalar test. It is not a pole of the underlying pair Hamiltonian.

## 4. A kinetic floor that permits directional asymmetry

Let $v$ be the normalized relaxed center ground vector, $n$ a unit direction in $p$, $J=B'[n]$, $L_2=B''[n,n]$, $T=B'''[n,n,n]$. Solve $(B(0)-\epsilon)x=-Jv$, $x\perp v$; write $x=Xn$. The quadratic form on $v+rx$ is
$$
 2\langle v+rx,(B(rn)-\epsilon)(v+rx)\rangle
 = b_Rr^2+c(n)r^3+e_4,\qquad |e_4|\le .046r^4 ,
$$
where
$$
 c(n)=2\Re\left[v^*Tv/6+x^*L_2v+x^*Jx\right],
 \quad y_2(n)=L_2v/2+Jx .
$$
The remainder follows from the four operator derivative bounds $1.77,.725,.363,.182$ and $\|X\|<.096$ in v0.2. A third-order invariant is allowed: the permutation group does not contain inversion in this representation.

**Two directions suffice.** In zero-sum four-coordinates $z$ of unit norm, the normalized harmonic gauge makes the symmetry unitary independent of local momentum. Thus $c$ is an invariant cubic and $\|y_2\|^2$ an invariant quartic. By symmetry and $\sum z_i=0$, the cubic is proportional to $\sum z_i^3$; the quartic is affine in $\sum z_i^4$ on the sphere. A constrained cubic extremum has at most two distinct coordinates by its quadratic multiplier equation. The maximum absolute value occurs at the $3+1$ partition. The fourth moment ranges from $1/4$ to $7/12$: its lower bound is Cauchy, and $\sum z_i^4=1/2-4\prod z_i$. For a negative product the lone opposite magnitude $a$ satisfies $a^2\le3/4$ and $|\prod z_i|\le a^4/27$. Equality cases are the $2+2$ and $3+1$ partitions.

| Direction in $q$, before normalization | Nominal cubic | Nominal residual norm |
|:--|--:|--:|
| $(1,1,1)$ | −.040925 | .159686 |
| $(1,1,-1)$ | near zero | .206207 |

The rational forms in directions.py bound the displayed magnitudes by $.041,.207$. With vector errors $.00047,.00069$ from the residual comparison, the true caps are $.045,.21$. For example, the residual change is at most $.725(.00047)/2+1.77(.00069)+10^{-8}$; the cubic uses a product difference on each term.

The normalized trial residual at $\epsilon$ is at most $(.21+.096r)r^2$. Every excited level relative to $\epsilon$ exceeds $m=1.50-1.77r$. On $0\le r\le.30$, test $z-z^2/m$ on the shifted operator: excited contributions are nonpositive and the ground term is at most its eigenvalue. Since $b_R>.248$, subtracting the residual penalty $2(.21+.096r)^2r^4/m$ and normalizing gives
$$
 D_R(p)\ge f_1(r)=r^2(.248-.045r-.18r^2).
$$

## 5. The intermediate region and the external response

Set $R=2.2$ and $h=2\pi/192$. We reuse the interpolation lemma of v0.2 §5: the interpolating vertices have mean displacement zero, second moment at most $h^2$ and maximum distance $2h$. Weights integrate to $192^{-3}$. The integer checker uses all 304,241 sorted representatives of the $192^3$ nodes. Equivalence is applied to the **true** stencil, with the perturbation allowance at each representative.

**Intermediate region.** For $.20\le r\le R$ we certify
$$
 D_R(p)\ge f_2(r)=r^2(.248-.060r)-.004.
$$
At nodes covering this range, kinetic.py tests twice the nominal centered one-body matrix against $f_2+.00390$ by a positive shifted form. The threshold used for the nominal matrix is $-4.530494$. All participating nodal radii lie in $(.13,2.28)$. No lift crosses a seam. In this ball the Hessian of $f_2$ is bounded below by $-.36I$ (radial entry $.496-.36r$). Interpolation costs at most $.18h^2$ for the profile and $.725h^2$ for the pair operator. Together with $4(.000701)+.000002$ for the input and threshold and $10^{-8}$ for arithmetic, this is below $.00390$.

Use a monotone floor $f_R$ on $[0,R]$. Take the minimum of $f_1$ and $.016$ through $.30$, continuing at $.016$ above $.30$. Take the larger of this function and $f_2$ where $r\ge .20$. Both pieces are increasing up to their caps and $f_2(.30)>.016$. For the reference use $f_0=.331r^2/(1+.15r^2)$. Through $.65$ the v0.2 §6.1 reference formula dominates this by 650 monotonic interval comparisons, and above $.65$ the previous global floor dominates it.

**Exterior.** Write $e(p)=\mathbf1_{r>R}/(D(p)+\delta)$ for any positive test shift. For relaxed nodes above $2.13$ the code verifies individual reciprocal caps $j/256$ by requiring the nominal pair cost to exceed $256/j+.00390$. The interpolated lower bound on $D$ transfers to an upper bound on $e$ by convexity of the reciprocal. Summing with all nodal weights, even if only some cells touch the exterior, yields
$$
 \|e_R\|_\infty\le450/256<1.76,\qquad
 \int e_Rd\mu\le1133316973/1811939328<.626 .
$$
For the reference, integrate $(r^{-2}+.1)/.325$ on the exterior, using $\int r^{-2}d\mu<1/8$ and subtracting $R/(4\pi^2)$ for the interior singular part. The corresponding caps are $.95$ and $.524$. These bounds control the whole exterior, including the unfavorable directions from §3.

## 6. A scalar comparison using radial shells

Let $k=r^{-2}$ and $A=10/21$. The v0.2 Green estimate gives $|G_{ij}|\le Ak+1/2$; for $r\ge1$ the regular allowance can be reduced to $.345$. Indeed the nodal allowance $.34$ plus $3Ah^2/(1-2h)^4$ suffices on a common lift. A seam switch has $r>4.30$, where the change in $Ak$ going to a node is below $.005$ by the torus triangle inequality.

**Exterior contribution.** Let $B$ and $M$ be the sup and integral caps from §5. Filling a centered ball at density $B$ until mass $M$ bounds the integral against any translate of $k$ by $B^{2/3}M^{1/3}/8$: exchanging mass from larger to smaller radii only increases it, and the full unit-mass ball has radius $(12\pi^2)^{1/3}$. Thus for all outputs, the exterior weight $e$ contributes at most
$$
 C_e=.345M+.155B/118+A U,\qquad
 U_0=.099,\quad U_R=.157.
$$
Here the unit ball has measure $1/(12\pi^2)<1/118$ and $U$ rounds the singular integral bound up.

**Inside.** On the ball of radius $R$ use a decreasing positive step function $g$ on 1,800 shells, continued by zero. On the torus take $H=g+e$. For $m_g=\int g\,d\mu$, its regular contribution is bounded by $m_g/2$. If the output radius is at most $R$, no wrapping occurs and the singular convolution is an ordinary radial integral. For a ball of input radius $s$, angular integration followed by radial integration gives
$$
 J(r,s)=\int_{|y|\le s}\frac{d\mu(y)}{|p-y|^2}
 =\frac{s+(s^2-r^2)\log((s+r)/|s-r|)/(2r)}{8\pi^2}.
$$
Use continuous values at $r=0,s$. This is decreasing in $r$ by concentric-layer intersection or differentiation. If $s_j$ are the right edges, $g_j$ the heights and $g_{1801}=0$, the singular potential on the cover is $P(r)=\sum_j(g_j-g_{j+1})J(r,s_j)$.

For $r>R$ choose a nearest output representative. Where the difference wraps, both the original and closest translated difference have length at least $\pi\sqrt2-R$: the input is within $R$ of the origin and any nontrivial translate of the output is outside its nearest cell. The wrapped term is therefore bounded by $.20$. Consequently $P(R)+.20m_g$ bounds the exterior singular convolution. This avoids the assumption that all outer modes have their worst possible kinetic cost.

## 7. Verified upper and lower bounds

**Upper bounds.** For every interior shell with left edge $r_i$ require
$$
 \lambda[C_e+m_g/2+A P(r_i)] < (f(r_i)+\delta)g_i .
$$
For the exterior require $\lambda[C_e+m_g/2+A(P(R)+.20m_g)]<1$. These imply $\lambda(|G|_{\max}*H)\le (D+\delta)H$. Apply the scalar inequality $2ab\le a^2 H(y)/H(x)+b^2 H(x)/H(y)$ to the Frobenius norms in the interaction form. Since $\mathcal D\ge D$, this proves $\Delta(\lambda)\le\delta$ without projecting out channels. Values at shell boundaries of measure zero are immaterial.

| Background | $\lambda$ | $\delta$ | Maximum left/right, up |
|:--|--:|--:|--:|
| Reference | 1 | .000278 | .99783481 |
| Relaxed | 1 | .000385 | .99847325 |
| Reference | 1.3 | .000500 | .97441300 |
| Relaxed | 1.3 | .000730 | .97981471 |

**Arithmetic.** shells.py proposes weights by positive iteration, then verifies the saved rational weights without trusting convergence. With $z=\min(r,s)/\max(r,s)$, the bracket in $8\pi^2 J/s$ is $1\pm(1-z^2)\operatorname{atanh}(z)/z$, plus for $r\le s$. The additional factor decreases from one to zero by its power series. Round $z$ down for plus and up for minus on a grid of 8,192 subdivisions. Reduce log arguments by powers of two; use 12 rational terms for the log via $2\operatorname{atanh}(y)$, $0\le y\le1/3$, bounding the tail by $2y^{25}/(25(1-y^2))$. Brackets round up at scale $10^{10}$. Integer sums and fractions verify all 7,204 inequalities; this grid is a proof parameter.

**Lower bounds.** Use the response trial of v0.2 §8 with support radius 2. Its normalized internal vector is $(v+Xp)/\sqrt{1+\|Xp\|^2}$ and the matrix field is its rank-one projector times $(r^2+t^2)^{-2}$ inside the ball. The support has diameter below $\pi\sqrt2$. In the notation $(t,b^+,x_*)$, take $(.0284,.3332,.007)$ and $(.0375,.252,.096)$ respectively. The overlap loss follows from the Lipschitz constant $x_*$, and odd kinetic terms cancel. The same moment integrals give
$$
 \Delta\ge\frac{At}{8\pi}\left(1-\frac{32}{3\pi}(t/2)^3\right)
 -\frac{Ax_*^2t^3}{2\pi}-b^+t^2-5Ct^4,
$$
where $C=2(.182/24+.363x_*/3+.725x_*^2/2)$. The outward rational lower bounds exceed $.00026928$ and $.00035563$. This proves §1.

## 8. From a binding interval to spatial decay

**Observable.** The relative harmonic position $X_{\rm pos}$ in the coordinate dual to $p$ is $Q^{-1/2}(z-\chi_i+\chi_j)$ on relative translate $z$ and type pair $(i,j)$, in the Fourier convention with factor $e^{iq\cdot z}$. Put $s=|X_{\rm pos}|$. We bound $R_{\rm rms}=\sqrt{\langle s^2\rangle}$ for any normalized ground state of each frozen relative operator. This differs from the uncorrected anchor radius on a finite torus. The single-hop range is at most $1/2$ by the exact $Z$ bound.

**A potential estimate by finite propagation.** In relative position space $\mathcal V$ is the diagonal multiplier given by Fourier coefficients of the bare Green matrix. For $s>0$ we prove
$$
 |V_{ij}(z)|\le .14321/s+12.21/s^2 .
$$
Write $D_g$ for the degree diagonal and $\mathcal L=D_g^{-1/2}LD_g^{-1/2}$. Its spectrum lies in $[0,2]$ by the edge-square inequality. At eigenvalue $u=1-\cos\theta$ define
$$
 F_n(u)=\left|n^{-1}\sum_{j=0}^{n-1}e^{ij\theta}\right|^2
 \le\min(1,2/(n^2u)).
$$
It is a polynomial of degree $n-1$ in $u$, equal to one at zero. Hence $(1-F_n)/u$ has degree at most $n-2$. After degree conjugation its Fourier coefficient vanishes at displacement $s>(n-2)/2$, since no such walk reaches it. Take $n=\lceil 2s\rceil+1$.

For the remaining inverse, $M=A/r^2+C(r)$ bounds each diagonal of $G$, with $C=.5$ inside the unit ball and $.345$ elsewhere. The trace of $\mathcal L^{-1}$ is at most $148M$. By the spectral bound on $F_n$, positivity and Cauchy, each entry of the conjugated remainder is bounded by $M\min(1,296M/n^2)$. Split off $(A/r^2)\min(1,296A/(n^2r^2))$, leaving at most $296(2AC/r^2+C^2)/n^2$. The first term integrates on the cover to $A\sqrt{296A}/(2\pi^2n)$; use $n\ge2s$.

For the second term use $\int r^{-2}d\mu<1/8$, $\int_{r<1}r^{-2}d\mu=1/(4\pi^2)$ and unit ball mass $1/(12\pi^2)$. implications.py verifies both outward constants. The result is uniform over all 676 channels. No assumed continuum Coulomb law or experimental length scale enters.

## 9. Two-sided bounds on relative separation

Write $H=\mathcal D-\mathcal V$, $H\psi=-\Delta\psi$ with $\|\psi\|=1$. All pairs of constants below are in reference, relaxed order.

**Exponential tail.** Set $(s_0,\alpha)=(1250,.003)$ or $(1000,.0035)$. By §§7–8, $|V|\le \Delta/2$ on $s\ge s_0$. Use the bounded multiplier $h=\exp[\alpha\min((s-s_0)_+,M)]-1$ with $M>0$. Since $h\psi$ is supported there and $\mathcal D\ge0$,
$$
 \begin{aligned}
 \frac{\Delta}2\|h\psi\|^2&\le\langle h\psi,(H+\Delta)h\psi\rangle
 =\tfrac12\langle\psi,[h,[H,h]]\psi\rangle\\
 &\le28(\cosh(\alpha/2)-1)\|(1+h)\psi\|^2 .
 \end{aligned}
$$
Indeed neighboring values satisfy $(h_x-h_y)^2\le 2(\cosh(\alpha/2)-1)(1+h_x)(1+h_y)$, and the pair has degree at most 28. The coefficient is less than $\Delta/8$. Hence $\|h\psi\|\le1$ uniformly. Monotone convergence gives all polynomial moments and, for $y>0$,
$$
 \Pr(s>s_0+y)\le \min\{1,(e^{\alpha y}-1)^{-2}\}.
$$

**RMS upper.** Repeat the commutator identity with the three position components. In momentum variables each double commutator equals the corresponding second derivative of $\mathcal D$; the two one-body terms contribute at most $2(.725)$ in norm. Dropping the nonnegative kinetic form and summing gives
$$
 \Delta R_{\rm rms}^2\le\langle s^2 V\rangle+2.175
 \le .14321R_{\rm rms}+12.21+2.175 .
$$
The positive roots lie below $619,486$ respectively.

**RMS lower.** Evaluate the same vector at $\lambda=1.3$. With $T=\langle\mathcal D\rangle$, the variational inequality $\Delta(1.3)\ge1.3\Delta(1)+.3T$ gives $T\le9371/18750000,89227/10^8$. By §§4–5, $D\ge c\min(r^2,.04)$ with $c=.327,.231$. Use the vector field $Y=p$ through $.2$, $p(2-5r)$ to $.4$, zero beyond. Its divergence is 3 inside and at least $-2$ elsewhere; $|Y|^2\le D/c$. Outside $.2$ the mass is at most $T/(.04c)$. Integration by parts against the momentum density and Cauchy give
$$
 3-5T/(.04c)\le\langle\operatorname{div}Y\rangle\le 2R_{\rm rms}\sqrt{T/c}.
$$
This yields $R_{\rm rms}>35,20$. These intervals do not order the radii.

## 10. Active stability starts with force balance

**Model and criterion.** Use SPH v0.34 §§1–5. On $V=L^3$ translation cells, take a normalized complex pair $Y$ on the full graph times its conjugate, link phases $\theta$ and transverse momentum $p_T$ on the cycle space. Work modulo common matter phase and local gauge. With unit hopping $h_\theta$, bare effective resistance $R_{\rm eff}$ and diamond curl $C$,
$$
 \begin{aligned}
 K_\theta&=h_\theta\otimes I+I\otimes\bar h_\theta+
         \operatorname{diag}(R_{\rm eff}/2),\\
 \mathcal H&=\langle Y,K_\theta Y\rangle+
 \kappa\sum_d[1+\cos(C\theta)_d]+\tfrac12\|p_T\|^2 .
 \end{aligned}
$$
The dynamics are the projective Schrödinger flow for matter and Hamilton's equations for the transverse links, with the longitudinal field reconstructed by Gauss. They conserve norm and energy. A static state requires $K_\theta Y=eY$, $p_T=0$ and, for every real transverse link test $l$,
$$
 \langle Y,\partial K_\theta[l]Y\rangle
 =\kappa\langle l,C^T\sin(C\theta)\rangle .
$$

At a stationary solution let $\Pi=I-YY^*$, $D_m=\Pi(K_\theta-e)\Pi$ on $Y^\perp$, $Wl=\Pi\partial K_\theta[l]Y$, and $M$ the fixed-matter link Hessian including magnetism. For $z\perp Y$ the configuration Hessian is
$$
 2\langle z,D_mz\rangle+4\Re\langle z,Wl\rangle+\langle l,Ml\rangle .
$$
If $D_m$ has a positive gap, completing the square at $z=-D_m^{-1}Wl$ leaves
$$
 S=M-2\Re(W^*D_m^{-1}W).
$$
Thus $S\ge0$ is necessary for an energy minimum. Uniform positive lower bounds on both blocks with bounded response imply coercivity. With a smooth local chart, a quadratic Taylor remainder of smaller order and a well-posed energy-conserving flow, this traps sufficiently small disturbances by the positive boundary energy. This is a sufficient Lyapunov test on the reduced space.

**Infinite volume.** Require stationarity first against compact variations. The same form applies on a specified finite-energy quotient under these domain and regularity hypotheses. A gapless block requires a direct form analysis; failure of coercivity alone does not prove dynamical instability. In particular the frozen relative gap supplies neither a full-space matter gap nor the sign of $S$. For the pattern at issue, stationarity already fails.

## 11. One pair cannot sustain the repeated pattern

**NO-GO — fixed total norm, no external source.** Repeat the links of the rebuilt side-four stationary root. In the zero-based ordering of geometry.py choose
$$
 (0,1,2,3,6,7,12,13),\qquad v=(+1,-1,+1,-1,+1,-1,-1,+1)
$$
on these links per translation cell and zero elsewhere. The periodic test is divergence-free. At the rational center, active.py reconstructs all 72 diamonds. Since $CO=0$, the centering character cancels and conjugating the hopping factors recovers the link fluxes. Each chosen component of $C^T\sin(C\theta)$ has the sign shown and magnitude above $.6913$. Each link occurs at most six times, each diamond has four terms, and the root displacement is below $1/(3\cdot10^9)$ by v0.2 §3. Thus the force components at the root exceed $.00691$ in signed magnitude. The magnetic energy per cell is in $(.00221,.00222)$; a constant subtraction cannot remove its derivative.

The test hopping derivative connects only vertices and edge types. Its rectangular block has absolute row and column sums at most 8 and 2. Its norm is at most $\sqrt{8\cdot2}=4$; both matter slots together give at most 8 for every normalized state. Force balance would require
$$
 8\ge\langle Y,\partial K[v]Y\rangle >8(.00691)V,\qquad V\le144 .
$$

| Cubic side | Cells | Magnetic demand exceeds | Matter cap | Decision |
|:--|--:|--:|--:|--:|
| 4 | 64 | 3.53792 | 8 | Undecided by this test |
| 5 | 125 | 6.91 | 8 | Undecided by this test |
| 6 | 216 | 11.94048 | 8 | Excluded |

**Infinite-volume proof.** Set $b=\kappa C^T\sin(C\theta)$ on periodic orbits. If $Cb=0$, pairing with the sine gives $\|b\|^2=0$, a contradiction. Choose one diamond with $(Cb)_d\ne0$. The compact transverse test $C^T\mathbf1_d$ and its translates therefore have the same nonzero magnetic pairing. The matter response of any fixed normalized full-space pair tends to zero along distant translates: each derivative is uniformly bounded and supported on those endpoints in at least one slot, whose marginal mass vanishes. This contradicts stationarity. A relative fiber eigenstate is not a normalized full-space pair.

For additive currents from $N$ separately normalized pairs the same test would require $N/V>.00691$. This is a necessary condition under that extension, not a many-body model or a sufficient density.

## 12. A finite-time consequence and review record

**Exit test.** As long as the phases stay within $\eta$ radians of the repeated root on every link after a gauge choice, a diamond argument changes by at most $4\eta$. Thus a magnetic force component changes by at most $.24\eta$. Since $v$ is transverse, the exact Hamiltonian equations imply
$$
 \frac{d}{d\tau}\langle v,p_T\rangle
 \ge J_\eta=8[(.00691-.24\eta)V-1].
$$
This is positive at $\eta=.009$ for $L\ge6$. Norm and energy conservation give $\|p_T\|^2\le2(\mathcal H+28)$ from the hopping bound and nonnegative remaining energy. With $p_T(0)=0$, the duration of continuous residence from the start is bounded by
$$
 \tau\le\frac{\sqrt{8V}\sqrt{2(\mathcal H+28)}}{J_\eta}\qquad(J_\eta>0).
$$

**Side six.** At the exact repeated phases, with zero transverse momentum and any normalized pair, $\mathcal H<29+.00222(216)$. To check this on the new torus, the zero-mode bare pseudoinverse is $(L(0)+P)^{-1}-P$ with $P=\mathbf1\mathbf1^T/26$. Its largest diagonal is $172843/621920$. On the other 215 modes sum $A/r^2+.345$ from §6, using the nearest zero-sum residues scaled by $\pi/3$. Including zero and dividing by 216 gives a diagonal cap below $.392$ by active.py. Positivity bounds $R_{\rm eff}/2$ by twice that cap. With $\eta=.005$, $J_\eta=1.86688$, the solution therefore exits before **239 native time units**. This is an analytical upper bound, not a simulation, a dissociation time or a physical clock.

**Sources and status.** [SPH v0.34, §§1–6, commit 1069e2023896](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_FULL_TORUS_ENCLOSURE_v0.34.md) specifies the active action and frozen comparison. Frozen binding v0.2, §§2–10 (source archive) supplies the inherited conditional finite root, graph and interpolation lemmas. The unmodified v0.2 bundle is included. The user-supplied B/C calculation is the proposal audited in §3. Proof constants were chosen after exposure; no blind empirical test is claimed. See ledger.json and the reproduction guide for provenance, exact checks and dependencies.

**OPEN.** Seek a finite-energy deformation tending to a force-free background at infinity. Compare it with its own separated-pair threshold and test the coupled Hessian. Keep fixed density separate. The side-four local result stands. No independent review, physical promotion or registry change.

