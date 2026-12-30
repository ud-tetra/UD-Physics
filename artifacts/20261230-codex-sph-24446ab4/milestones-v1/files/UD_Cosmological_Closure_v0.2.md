# Packet stress at a Pachner move and curvature in the 600-cell scale model

**Unified Dynamics · Cosmological closure v0.2 · 18 December 2026**  
**Development amendment · no registry entry · Physical Promotion = 0**

**RESULT.** The same two-cell patch can absorb or release support at a flip. A local, symmetric stress–energy tensor can be constructed once a spatial embedding, density and current are specified. In the construction below its stress is anisotropic and its energy requires an event source. A fixed Gram trace cannot balance both test states by itself. On a finite round closed slice the reported matter and vacuum numbers can be used as *composition shares* at a reference epoch. This changes the deceleration formula. Keeping the reported deceleration instead imposes a different ratio or a further contribution.

**Claim boundary.** The exact results concern finite chain algebra and explicit conditional models. The pressure functional and the local tensor are separate test constructions. The native physical stress tensor, cosmological clock, metric scale, event law and autonomous Friedmann dynamics remain **OPEN**. No construction below measures time, energy, pressure or acceleration. The original v0.1 is preserved. Sections 1–3 address the live interface, §4 addresses spatial curvature, and §5 tests whether the incoming state selects the response.

## 1. Source boundary and state

The quoted two-packet interface $U_{012}$ supplies a spatial stress in the request. Its full source formula was unavailable. Write its spatial block as $\Pi_{ij}$. In signature $(-,+,+,+)$, zero shift, lapse $N>0$ and slice metric $h$, the possible symmetric extensions have the form

$$
T_{\tau\tau}=N^2\rho,\qquad T_{\tau i}=-Nj_i,\qquad
T_{ij}=\Pi_{ij}=p h_{ij}+\pi_{ij},\qquad
p=\tfrac13 h^{ij}\Pi_{ij},\quad h^{ij}\pi_{ij}=0.
$$

A spatial block leaves four functions free. A vacuum stress requires $j_i=0$, $\pi_{ij}=0$ and $p=-\rho$. For a separately conserved vacuum $T_{\mu\nu}=-\rho g_{\mu\nu}$, metric compatibility gives $\partial_\nu\rho=0$. An interacting vacuum must specify the exchange four-vector. The test below gives a concrete completion for a stated density, plus an integral test the original spatial block would have to pass under the same boundary conditions. Equality to the original block has not been assumed.

**Native state.** For real oriented chain coefficients $c=(u,x,y,z)$ on vertices, edges, faces and tetrahedra, set $B=\sum_{k=1}^3 B_k$ with $B_k:C_k\to C_{k-1}$ the oriented simplicial boundary. Use $c'=Ac$, $A=B-B^\top$, and $S_\mu=c^\top c$ on each fixed complex. Here $s$ is the generator parameter. Q165, Q166 and Q169–Q172 give skewness, support and adjacent-degree incidence balances. Q177–Q179 apportion shared simplex support. The orientation convention for $A$ follows the switch ledger. The opposite overall sign used in the UD reduced-dynamics note reverses time and preserves second derivatives. A finite move is prescribed externally at $s=0$. In the local example the outer boundary has no coupling to an exterior complex. Section 5 uses the whole closed carrier instead.

### 1.1 Exact switch and reverse control

Use the integer-coordinate bipyramid of the boundary-observability audit. Equator vertices are $(1,-1,0),(0,1,-1),(-1,0,1)$ and apices are $\pm n$ for $n=(1,1,1)^\top$. Old cells are 0123 and 0124. New cells are 0134, 0234 and 1234. Physical calibration of this chart is absent. Determinants give volumes $(3/2,3/2)\to(1,1,1)$. Both totals are 3. In particular $-\Delta E/\Delta V$ at this event is undefined.

Let $U,D$ be the positively oriented old tops and $F_3$ the sum of the three positively oriented new tops. The rational boundary-fixed map $M$ of the state-transport note has $M_3 U=M_3 D=F_3/2$. Vertices and old edges survive unchanged, with new edge 34 initialized to zero. The common old face maps to the mean of its two oriented caps. The six shell faces are fixed. The switch ledger already records the indefinite change in support and the two-dimensional kernel.

**CANDIDATE reverse.** A symmetric rational map $R$ sends each positive new top to $(U+D)/3$, the oriented edge $34$ to the mean of paths $3j+ j4$ for equatorial $j$, and each oriented face $i34$ to the mean of $i3j+ij4$ with repeated vertices zero. It fixes the shell. Exact checking on every basis simplex gives $B^+ M=MB^-$ and $B^-R=RB^+$, and both maps preserve the respective fundamental chains. The reverse map here is an explicit control. It cannot recover $U-D$, since $M(U-D)=0$. Combinatorial reversal does not imply state reversal.

### 1.2 The event energy that must be explained

**CANDIDATE readout.** Let $e_\sigma=\epsilon c_\sigma^2/2$ with an uncalibrated positive energy standard $\epsilon$. For a top-only state $u_T U+d_T D$ with all lower grades zero, direct substitution gives

$$
E_-=\frac{\epsilon}{2}(u_T^2+d_T^2),\quad
E_+=\frac{3\epsilon}{8}(u_T+d_T)^2,\qquad
\frac{\Delta E}{E_-}=\frac{3C-1}{4},\quad
C=\frac{2u_Td_T}{u_T^2+d_T^2}
$$

for nonzero incoming state. Thus the signed cross term controls the sign. A gain requires $C>1/3$. This threshold is obtained from the map, independently of any cosmological target. In a top-only ensemble the corresponding mean-energy test uses the ratio of the expected numerator to the expected denominator, conditional on an event.

| Preparation | $E_-/\epsilon$ | $E_+/\epsilon$ | $\Delta E/\epsilon$ |
|---|---:|---:|---:|
| $U+D$ | 1 | $3/2$ | $1/2$ |
| $U-D$ | 1 | 0 | $-1$ |
| $F_3$ under the proposed reverse | $3/2$ | 1 | $-1/2$ |

**NO-GO, scoped.** A fixed scalar payment per flip or a one-directional loss from the patch cannot cover both forward states. For any positive definite metrics $G_\pm$, an event isometry would require $M^\top G_+M=G_-$. Evaluation on $U-D$ makes this impossible on the full state space. A reservoir, extra state memory, a restricted event domain, or a different map changes the hypotheses. The release summary supplies $\operatorname{Tr}Q_T=(7/192)^2$ as a dimensionless quantity. Its use as a universal signed energy payment fails this test. A state-dependent coupling to a bath remains possible.

## 2. A constructive 3+1 interface test

**CANDIDATE, with exact weak balances.** Work in a local Cartesian test chart, $N=1$, and choose the length and time standards so the coordinate speed unit is one. Use $t=s$ in these units. The position $r_\sigma$ is the barycenter of simplex $\sigma$. Set $\rho=\sum_\sigma e_\sigma\delta_{r_\sigma}$ with spatial point mass $\delta_r$. Assume the isolated patch has zero energy dipole for the smooth segment, $\sum e_\sigma r_\sigma=0$. This holds for the three symmetric initial states in §1.2. Equator rotations and apex exchange preserve their signed states up to a global sign. The skew flow commutes with those actions. Squared amplitudes are invariant and the only invariant vector in the chart is zero.

One explicit realization distributes flux on radial segments from the origin. Define on each open time interval

$$
\begin{aligned}
T^{00}&=\rho,\\
T^{0i}=T^{i0}=j^i&=\sum_\sigma \dot e_\sigma r_\sigma^i
\int_0^1\delta_{\lambda r_\sigma}\,d\lambda,\\
T^{ij}=\Pi^{ij}&=\sum_\sigma \ddot e_\sigma r_\sigma^i r_\sigma^j
\int_0^1(1-\lambda)\delta_{\lambda r_\sigma}\,d\lambda .
\end{aligned}
$$

Here $\dot e_\sigma=\epsilon c_\sigma(Ac)_\sigma$ and $\ddot e_\sigma=\epsilon[(Ac)_\sigma^2+c_\sigma(A^2c)_\sigma]$. These derivatives are set by incidence currents. Routing them along radial segments is an additional choice. No causal speed, local energy condition or propagation law is inferred. Convolution with a fixed smooth spatial averaging kernel commutes with the balance equations.

**Proof.** Use $r\cdot\nabla\delta_{\lambda r}=-\partial_\lambda\delta_{\lambda r}$. Integration of the first kernel produces $\delta_0-\delta_r$, and of the weighted kernel produces $\delta_0-\int_0^1\delta_{\lambda r}d\lambda$. The origin terms vanish since $\sum\dot e_\sigma=0$ by skewness and $\sum\ddot e_\sigma r_\sigma=0$ by the dipole condition. Hence $\partial_t\rho+\nabla\cdot j=0$ and $\partial_t j^i+\partial_j\Pi^{ji}=0$ in distributions on each side.

**Junction.** Join the one-sided tensors with step functions, with no separate surface stress. The distributional source is

$$
\partial_\mu T^{\mu\nu}=\delta(t)[T^{0\nu}],\qquad
[X]=X_+-X_- .
$$

For the tested top-only states all $\dot e_\sigma$ vanish at the switch, so $[j]=0$. The energy source is the signed spatial measure $[\rho]$, whose integral is exactly §1.2. The table gives, for example, $[\rho]/\epsilon=\tfrac12\sum_{\text{new tops}}\delta_{r_\sigma}-\tfrac12(\delta_{n/4}+\delta_{-n/4})$ for $U+D$. A compensating sector needs the opposite four-source for total conservation. Even a zero integrated change would require a local redistribution rule. A finite jump of spatial stress alone supplies no temporal impulse of energy.

### 2.1 A check independent of the chosen routing

For any symmetric conserved tensor of compact spatial support on a smooth interval in this chart, define $I^{ij}=\int r^i r^j\rho\,d^3r$. Two integrations by parts, with no exterior flux or traction terms, give

$$
\dot I^{ij}=\int(r^i j^j+r^j j^i)d^3r,\qquad
\int\Pi^{ij}\,d^3r=\tfrac12\ddot I^{ij}.
$$

This is a necessary stress test for any proposed $U_{012}$ extension using the same density, boundary and time convention. Spatially integrated stress is fixed even if one reroutes the flux. Let $\int\Pi/\epsilon=\alpha I_3+\beta nn^\top$, $\bar p=\mathrm{tr}\int\Pi/(3V)$ and $\bar\rho=E/V$. Values below use unit length and time standards.

| One-sided snapshot | $\alpha$ | $\beta$ | $\bar p/\bar\rho$ |
|---|---:|---:|---:|
| Old $U+D$ | $1/3$ | $5/144$ | $53/144$ |
| Old $U-D$ | $1/3$ | $-13/144$ | $35/144$ |
| New $F_3$ | $7/48$ | $41/144$ | $31/108$ |
| New zero state | 0 | 0 | undefined |

The ratios are spatial trace diagnostics. All three nonzero snapshots have anisotropy. To recover the entries, the six shell-face dyads sum to $(2/3)I_3+(4/9)nn^\top$. The old top dyads sum to $nn^\top/8$ with respective loss factors 3 and 5. The internal old face is at the origin. The three new top dyads sum to $(3I_3-nn^\top)/16$ with loss factor 2. Subtract the weighted top dyads and divide by two. The replay separately contracts currents over incidence pairs.

**NO-GO, isolated fixed shell.** Under the above compact-support and conservation hypotheses, $I'$ remains bounded for a finite fixed skew flow. The long-time mean of $\int\Pi$ therefore vanishes by the endpoint formula $[I'(T)-I'(0)]/(2T)$. A persistent positive-energy vacuum stress on this isolated patch contradicts that identity. The result excludes no homogeneous cosmological vacuum with different boundaries, curved geometry, repeated source events or dynamical volume. A finite vacuum-filled region can have boundary stresses, which must enter this balance.

## 3. Independent metric test for pressure

**DERIVED under a declared work law.** For a homogeneous comoving material cell take $V(b)=V_* b^3$, $b>0$ an independent metric dilation, and a differentiable positive quadratic form $G(b)$ on the fixed chain space. Hold the material coefficients fixed when varying $b$. Let

$$
E=\frac{\epsilon}{2}c^\top G(b)c,\qquad \rho=E/V,\qquad
p=-\left.\partial_V E\right|_c=-\frac{\epsilon}{6V}c^\top bG'(b)c.
$$

Along $\dot c=A c$ and $H_b=\dot b/b$, ordinary differentiation gives

$$
\dot\rho+3H_b(\rho+p)=\frac{\epsilon}{2V}c^\top(A^\top G+GA)c .
$$

At a switch at fixed $V$, the additional integrated energy defect is $\epsilon c^\top(M^\top G_+ M-G_-)c/2$. This splits smooth work, dynamical exchange and the event payment. The metric probe $b$ is independent of the edge observable in §5. Equating the two would change what is held fixed in the derivative.

**EXACT, scope of the ambiguity.** For the unchanged skew incidence matrix and positive diagonal $G$, the vanishing of the smooth right side for all states implies $A_{ij}(G_{ii}-G_{jj})=0$. Connected simplex incidence forces $G=g(b)I$. Fixed-carrier conservation still allows every positive $g$. For $g(1)=1$,

$$
w=-\tfrac13\frac{d\ln g}{d\ln b},\qquad
w=-1\ \text{for every dilation}\iff g=b^3 .
$$

The native choice held independent of $b$ gives zero work pressure. The volume-proportional choice imposes the vacuum equation of state. Both agree at $b=1$ for every native state. More generally, for symmetric spatial metric variations $\delta E=-(V/2)\Pi^{ij}\delta h_{ij}$ and $V\propto\sqrt{\det h}$, the condition $\Pi^{ij}=-\rho h^{ij}$ for all $c$ is equivalent to $\delta(G/V)=0$ by polarization. Dilation alone only constrains the trace. A comoving vacuum also needs zero flux and the exchange law. These are additional obligations beyond specifying a scalar metric.

**CANDIDATE alternative.** Identify fixed degree-$k$ coefficients with covariant $k$-form components and set their reference norms to one. Under $h\mapsto b^2h$, the volume factor is $b^3$ and $k$ inverse metrics supply $b^{-2k}$. This gives $G_k=b^{3-2k}I$, hence $w_k=2k/3-1$ for the four grades, and

$$
\rho+p=\frac{2}{3V}\sum_{k=0}^3 k E_k\ge0 .
$$

Equality requires support exclusively in degree zero. Preserving that restriction under $A$ requires $B_1^\top u=0$, a spatial constant on a connected graph with zero edge stock. Also $G_k$ fails the smooth all-state conservation test for the unchanged generator away from $b=1$. At $b=2$, the probe $e_0+e_{01}$ gives $c^\top GA c=-6$. A metric-adjusted generator would be a different dynamics. At $b=1$ equal mean stocks in degrees 0 and 1 yield a pressure-to-density ratio of $-2/3$ for either stationary gradient spectrum in §5. Their acceleration responses still differ. Neither this metric model nor its pressure is identified with the radial construction in §2.

The earlier K4 coupling note §6 gives a quadratic residual $(12/5)Z^2$, with $Z=\Phi_2-\Phi_1-(\Phi_0-\Phi_3)/3$. If one additionally converted that residual to energy with a constant multiplier, vacuum pressure for $Z\ne0$ would require $d\log|Z|/d\log V=1/2$ at fixed data. The displayed residual supplies no such derivative. Likewise a fixed trace can be attached to many functions of volume. It cannot select one by arithmetic alone.

## 4. Curvature amendment to the v2.7 comparison

**Conventions.** A Pachner move preserves the spatial topology here. The *unit round* $S^3$ metric with $k=+1$ is a further FLRW assumption. Use general relativity as a comparator, speed unit one, constant $G_{\rm eff}>0$, no separately counted geometric cosmological constant, and no radiation in the two-component comparison. Put $dt=N ds$, $H=(D_t a)/a$ and $q=-D_t^2 a/(aH^2)$ at $a>0$, $H\ne0$. For $a=a_0\sqrt{S/60}$, with $S$ either the chosen single stock or its specified mean, $H=S'/(2NS)$. A change of time coordinate with corresponding lapse leaves $H$ invariant. The calibration from event count to duration remains open.

Define $\Omega_i=8\pi G_{\rm eff}\rho_i/(3H^2)$ and $\chi=1/(a^2H^2)=60/(a_0^2 S H^2)>0$. The GR equations for dust and vacuum give

$$
\Omega_k=-\chi,\qquad \Omega_m+\Omega_\Lambda=1+\chi,\qquad
q=\tfrac12\Omega_m-\Omega_\Lambda .
$$

Thus the matter and vacuum fractions inferred from a specified geometry would be

$$
\Omega_m=\tfrac23(1+\chi+q),\qquad
\Omega_\Lambda=\tfrac13(1+\chi-2q).
$$

Both densities are nonnegative exactly for $-(1+\chi)\le q\le(1+\chi)/2$. At $H=0$ use the unnormalized Friedmann constraint. The normalized fractions and $q$ become singular.

### 4.1 What can be retained at a reference epoch

| Assumption | $\Omega_m$ | $\Omega_\Lambda$ | $q$ | Status |
|---|---:|---:|---:|---|
| Flat reference | $5/16$ | $11/16$ | $-17/32$ | Supplied split |
| Closed, preserve $5:11$ composition | $(1+\chi)5/16$ | $(1+\chi)11/16$ | $-(1+\chi)17/32$ | Conditional normalization |
| Closed, impose the same $q$ | $5/16+2\chi/3$ | $11/16+\chi/3$ | $-17/32$ | Inverse solution |
| Closed, keep both critical fractions and $q$ | $5/16$ | $11/16$ | $-17/32$ | Requires extra $\Omega_X=\chi$, $w_X=-1/3$ for one added perfect fluid |

For the last row, the constraint fixes the deficit $\chi$ and the extra acceleration contribution $(1+3w_X)\chi/2$ must vanish. Its density would be $3/(8\pi G_{\rm eff}a^2)$. This amounts to canceling curvature in the expansion equation. It supplies no evidence that UD contains such a fluid. One must not count the geometric curvature term twice. All cases agree in the normalized limit $\chi\to0$. In the manuscript's separate flat branch, radiation contributes $\Omega_r$ to both the density sum and $q$ and would need inclusion when present.

**Recommended interpretation for development.** Preserve $5:11$ solely as a proposed composition at one epoch if adopting the closed metric. Preserve $-17/32$ as flat-reference arithmetic. The letters $\Omega$ should denote critical fractions only when the denominator is specified. No numerical value of $\chi$ was fitted.

**Persistence check.** Even the two composition shares cannot remain fixed through expansion for separately conserved dust and vacuum. If conserved total density has constant shares $m=5/16$, $v=11/16$, then $\rho\propto a^{-3m}=a^{-15/16}$. In the convention $\dot\rho_m+3H\rho_m=Q_m$ and $\dot\rho_\Lambda=-Q_m$, keeping both shares fixed forces

$$
Q_m=3mv H\rho=\frac{165}{256}H\rho.
$$

This is an inverse requirement. A dimensionless constant $\operatorname{Tr}Q_T$ alone has neither its sign convention nor its units. Independently, $d\ln\chi/d\ln a=2q$. Even at fixed composition a nonzero $q$ changes $\chi$.

### 4.2 Joint jump test

Suppose the same GR comparison remains valid on both sides, with continuous $a,H$, constant $G_{\rm eff}$ and a smooth common lapse. Then $[\chi]=[\rho_{\rm tot}]=0$. A finite change of one-sided acceleration forces

$$
[q]=-\frac{[D_t^2a/a]}{H^2},\qquad
[\Omega_m]=\tfrac23[q],\qquad
[\Omega_\Lambda]=-\tfrac23[q],\qquad
[p_{\rm tot}]=-\frac{[D_t^2a/a]}{4\pi G_{\rm eff}} .
$$

This requires component exchange or a change of model when the jump is nonzero. Holding both shares fixed at the flip predicts a zero jump. The nonzero examples in §5 rule out that universal continuation under the stated identification. If a local event changes the entire modeled energy in a fixed volume, its nonzero source in §2 must also be compensated to preserve total density. The local patch and the global 600-cell ensemble are separate tests. No identification of one local patch with a homogeneous universe is made.

## 5. Does the 600-cell flow select an accelerating branch?

**Domain.** Start with the closed regular 600-cell boundary with counts $(120,720,1200,600)$. Use $S=\|x\|^2$ on unique edges, equivalent to assigning each occurrence $x_e^2/n_3(e)$ across incident tetrahedra. This is the v0.1 equal-share interpretation of the supplied per-cell sum. Treat $\bar a=a_0\sqrt{\bar S/60}$ with $\bar S=\mathbb E S>0$ as a readout of the mean, distinct from the mean of individual scales. Use a face fixed independently of the initial state. All acceleration comparisons below use the same unit lapse in generator time. A state-selected event needs a conditional ensemble.

### 5.1 Sector evolution and the exact one-edge update

Set $L=B_1 B_1^\top$ and let $L^\dagger$ invert $L$ on mean-zero vertices and vanish on constants. The orthogonal edge projections are $P=B_1^\top L^\dagger B_1$ onto gradients and $I-P$ onto curls $\operatorname{im}B_2$, since the 3-sphere has no harmonic edges. Let $P_y$ project onto $\operatorname{im}B_2^\top$ in the face space and let $u_\perp$ denote the mean-zero part.

Between moves $u'=B_1x$, $x'=-B_1^\top u+B_2 y$, $y'=-B_2^\top x+B_3 z$. Since $B_1 B_2=B_2 B_3=0$, differentiation gives

$$
I_G=\|u_\perp\|^2+\|Px\|^2,\quad
I_C=\|(I-P)x\|^2+\|P_y y\|^2,\qquad I_G'=I_C'=0 .
$$

The cross terms cancel separately. There is no attraction to a common sector allocation on the unrestricted fixed state space. Instantaneous edge fraction $f=\|Px\|^2/S$ obeys

$$
Sf'=-2(1-f)\langle B_1x,u\rangle-2f\langle B_2^\top x,y\rangle .
$$

This is not an autonomous differential law in $f$.

For a forward move let $a,b$ be the apices, $d=e_b-e_a$, $Jx=(x,0)$ in the enlarged edge basis, $\psi=L^\dagger B_1x$, and $\mathcal R=d^\top L^\dagger d$. The graph gains one edge and $L^+=L+dd^\top$, while $B_1^+Jx=B_1x$. Direct multiplication solves the new Poisson equation with potential $\psi^+=\psi-L^\dagger d(d^\top\psi)/(1+\mathcal R)$. Contracting with $B_1x$ yields

$$
\|P^+Jx\|^2-\|Px\|^2=-\frac{(d^\top\psi)^2}{1+\mathcal R}.
$$

Thus at a prescribed insertion, lost gradient *edge* power reappears as curl edge power. $I_G$ is nonincreasing through such insertions and constant between them. Its total loss telescopes and is bounded by its initial value. This does not constrain a general history with deletions, sources or changed metrics. On the original carrier all 1,200 alternative faces give $\mathcal R=14293/75600$. The replay checks every entry of the mean-zero inverse and the projected norm after every independent insertion. These are alternatives starting from the same original graph, not a sequence of 1,200 events.

### 5.2 The sign depends on the spectrum even at fixed gradient fraction

The v0.1 switch result follows from $x''=-(B_1^\top B_1+B_2B_2^\top)x$ and boundary commutation. The new edge has zero position and velocity $-d^\top u$. The old triangle $F$ disappears and three new ones $iab$ appear. With $b_f$ the boundary of face $f$,

$$
[S]=[S']=0,\quad
\tfrac12[S'']=\mathcal J_F=(d^\top u)^2+|b_F^\top x|^2-
\sum_{i\in F}|b_{iab}^\top Jx|^2,\qquad
[\bar a''/\bar a]=\mathbb E\mathcal J_F/\bar S.
$$

For pure gradients $x=B_1^\top\psi$, the removed circulation vanishes and each new one has magnitude $|d^\top\psi|$. Write $D=\mathbb E(d^\top u)^2$, $\ell=\mathbb E(d^\top\psi)^2$. Then $j=\mathbb E\mathcal J_F=D-3\ell$. Here $j$ denotes a scalar jump, unrelated to the spatial current in §2. The missing information is apparent already in this sector. The edge projection loss fixes $\ell$ but leaves $D$ undetermined.

For $LC_0=\lambda C_0$ with $C_0$ positive semidefinite, trace one and $\lambda>0$, take independent centered Gaussian $u,\psi$ of covariances $C_0,C_0/\lambda$, with $y=z=0$. The equations $u'=L\psi,\ \psi'=-u$ preserve this law. Thus $\bar S=1$ and $\mathbb E S_\mu=2$ at all earlier times. The exact jump is $D(1-3/\lambda)$. The threshold 3 counts the new triangles and uses the unit generator, with nonzero response only if $D>0$.

Let $\varphi=(1+\sqrt5)/2$ and $X$ be the doubled 120-by-4 vertex coordinate matrix constructed in the replay. Direct arithmetic in $\mathbb Q(\sqrt5)$ gives $X^\top X=120I_4$, $LX=(12-6\varphi)X$, and squared apex distance 4 at every face. Use $C_0=XX^\top/480$ and its field conjugate, applying the conjugation to the entries while retaining the same graph. Both are positive semidefinite Gram matrices. Both are invariant under the regular polytope symmetry group since the original Gram entries are invariant and conjugation commutes with permutations. A third stationary preparation uses covariances $L/1440$ for $u$ and the mean-zero projector divided by 1440 for $\psi$. Its edge covariance is $B_1^\top B_1/1440$.

| Gradient preparation | Vertex eigenvalue | $D$ | $\ell$ | $j$ |
|---|---:|---:|---:|---:|
| Low | $12-6\varphi$ | $1/120$ | $(1+\varphi)/720$ | $(1-\varphi)/240$ |
| High | $6+6\varphi$ | $1/120$ | $(2-\varphi)/720$ | $\varphi/240$ |
| Broad | Multiple | $1/60$ | $1/720$ | $1/80$ |

The first two preparations have identical incoming mean scale histories, identical mean total support, zero support changes and entirely gradient edge power. Their responses have opposite signs. This limits use of the v0.1 result $(6f-1)/400$ to its original two covariance templates. That formula is unchanged within its domain.

### 5.3 Stronger control with the same outgoing gradient share

Match the mean edge power loss by taking two convex covariance mixtures. The matching weights solve an inverse test design problem. They are not predicted populations.

| Arm | Low weight | Remaining weight on | $D$ | $j$ |
|---|---:|---|---:|---:|
| A | $(13-\varphi)/15$ | High | $1/120$ | $(3-2\varphi)/720$ |
| B | $2/3$ | Broad | $1/90$ | $(5-2\varphi)/720$ |

Both have $\ell=(1+2\varphi/3)/720$, hence the same outgoing fraction $\bar f^+=1-\ell/(1+\mathcal R)$. Here $\bar f=\mathbb E\|Px\|^2/\mathbb E S$ is a ratio of mean powers. The mean total support stays unchanged in both arms because all face and top amplitudes vanish at the move. The opposite signs follow from $3/2<\varphi<2$.

To exclude a zero-rate artifact, replace a fraction $\eta=1/10000$ of each covariance by the same growing preparation $u=\xi/\sqrt{1440},\ x=-B_1^\top u$ for unit covariance vertex $\xi$ and zero higher grades. Its $\bar S=1,\ \bar S'=2,\ \bar S''/2=-12,\ D=\ell=1/720$, and $j=-1/360$ follow from vertex degree 12 and $\mathrm{tr}(L^2)=13\,\mathrm{tr}(L)$. This preserves the equality of the mean gradient fractions on both sides and of the entire incoming mean scale histories. Both incoming logarithmic rates are $\eta$. For the two stationary values $j_A,j_B$ in the table,

$$
A_i^+=\left(\frac{\bar a''}{\bar a}\right)_i^+
=-12\eta-\eta^2+(1-\eta)j_i-\eta/360,\qquad
A_A^+<0<A_B^+,\qquad A_B^+-A_A^+=\frac{1111}{400000}.
$$

The sign for A follows term by term. For B use $j_B>1/720$ and substitute the stated $\eta$. The arithmetic verifier checks both inequalities without floating point. The difference is in inverse squared generator units.

**NO-GO, scoped.** Even matching both mean gradient shares, the entire old mean scale history, mean stock, stock change and event location does not select the acceleration sign for these symmetric ensembles. A state-conditioned trigger or restricted spectrum may exclude one arm. Under the pure-gradient assumptions, the incoming vertex contrast $D$ in addition to $\ell$ suffices for the instantaneous jump. This supplies no autonomous evolution for those two moments.

## 6. Claim control and replay

**Development disposition.** Preserve the v0.1 identities, including its family-specific threshold. Freeze any universal use of a single gradient fraction to infer acceleration, a constant defect payment for all admissible states, or the simultaneous use of both flat critical fractions on finite closed two-component slices. Reopen only with the changed hypotheses identified in the claim ledger. This amendment leaves the original source rows and their status labels untouched. All constructions and tests here are constructor work. Reviewer field is empty. There is no registered promotion, empirical result, held-out trial or independent receipt.

**Reproduction.** Extract the archive and run the following command with standard Python 3.10 or newer. Constructor environment was Python 3.12.16.

~~~sh
python replay.py
~~~

The verifier checks the internal SHA-256 list and compares four fresh JSON results to the saved values. A manifest distributed with its own payload provides integrity checking only. Compare the externally supplied archive digest for identity.

| Script | Verification |
|---|---|
| interface.py | Exact determinant volumes, 23 forward and 27 reverse basis checks, event sources, stress from two contractions, 840 scalar weak identities, metric counterexample and curvature checks |
| sectors.py | All 14,400 entries of the Green equation, all 1,200 individual insertion controls, two conjugate spectra, full signed generator at a reference site and matched preparations |
| verify.py | Unmodified v0.1 geometry, reflection and old localized probe with full carrier rebuild at each of 1,200 sites |
| ensemble.py | Unmodified v0.1 covariance and signed-incidence replay, including growing probe and older two-template threshold |

The 840 weak tests use the 35 monomials of total degree at most four, four balance components, three symmetry classes, and two states per class. The second state is $c+Ac/3$, another initial preparation in the same symmetry class. It is not a time-integration estimate. The distributional identities in §2 hold by proof for arbitrary smooth test functions. The checks establish internal agreement. They do not test physical correspondence.

### Source register and amendments

1. **Project record.** [Unified Dynamics, Tetrahedral Packet Complexes, current edition](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/), Papers I–III v1.1.1 and IV v0.1, consulted 18 December 2026. Supplied UD Coefficient Provenance Ledger v0.39, Q165–Q166, Q169–Q179, SHA-256 1281aa8454013fbbdbcf8ada07af0aefe81014003f25a27f3929ad43afffae63. Supplied governance proposal v1.0 §§1–5, SHA-256 8e9e8159fe2e5c4bdc234712e02db0151fc77f4a92c140372279a1e9717689a4.
2. **Earlier calculation.** UD Cosmological Closure v0.1 §§1–6, 18 December 2026. Original archive SHA-256 aa0c2768ff9c7e5c1830b4077fe24a93b838a2f9f002bf372675a94699084241. Its two scripts and generated JSON are retained here. The development choice of equal-share ownership and constant $a_0$ through the move is carried forward.
3. **600-cell.** UD [600-cell and Hopf-sector assessment v0.1, declared carriers and quaternionic construction](https://github.com/ud-tetra/UD/blob/2eeca91844a381b4ac2d5b604aaaf59e853eff0c/docs/UD_600Cell_Hopf_Sector_Assessment_v0.1.md) and [reduced dynamics v0.1 §1 and spectral analysis](https://github.com/ud-tetra/UD/blob/2eeca91844a381b4ac2d5b604aaaf59e853eff0c/docs/UD_600Cell_Reduced_Dynamics_v0.1.md). These give the carrier and fixed-complex setting. The matched-sector test in §5 is new work.
4. **Local geometry and maps.** UD-Physics [boundary observability, audit.py main](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-boundary-observability/audit.py), [state transport v0.1, equivariant rational map](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-state-transport/README.md), [switch support ledger v0.1, exact finite result](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-switch-ledger/README.md), and [current metric v0.1, metric selector and local current](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-current-metric/README.md). The support signs and diagonal-metric lemma predate this amendment.
5. **Scope of dynamics.** UD-Physics [first-entry trigger v0.1, objects, rule and event domain](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-trigger-lift/README.md), [timing source gate v0.7, source-bound findings](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-timing-budget/SOURCE_GATE_v0.7.md), [G05/G06 energy and clock audit v0.1, source boundary](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/g0506-transport-energy/README.md). The [Pachner thermodynamic specification v1, WBS-2.3h §§2–3](https://docs.google.com/document/d/1_oKeYlQxkWzPa4c236FQ5Rmhq4tZPv7z/edit) supplies a separate burden-trigger and Lindblad model. It does not give a map from the native state here to its stress thresholds, spectral population or energy exchange.
6. **Pressure and curvature sources.** The supplied Distinction Dynamics manuscript, p. 6 §11 Eqs. (30)–(31), uses a flat metric with radiation, SHA-256 909ac4bfbb07ab815d15463648278877a7452989797589bf630564a0afa9f1ef. [v2.7 Technical Manifest Release Summary, Table 1 rows 13–14](https://docs.google.com/spreadsheets/d/14p6LFb_rEQt9aKoupP0OJI0nyXSRdqMHsyY-T2JcJgQ/edit#gid=423898345&range=A13:E14) and [Table 2 rows 16–18](https://docs.google.com/spreadsheets/d/14p6LFb_rEQt9aKoupP0OJI0nyXSRdqMHsyY-T2JcJgQ/edit#gid=2098211410&range=A16:D18), revision dated 14 December 2026, list the positive metric multiple, $q_0$ as structural and the density as a candidate. [K4 Stress-Energy Coupling Normalization v0.1 §§3 and 6](https://docs.google.com/document/d/1_NyAjxrir9m_ZxlOPKm6ZGG9m5lQauOA/edit) records a signed coupling $-1/(9\pi^2)$ while the release summary gives a positive $1/(9\pi^2)$. Keep these source conventions separate pending an explicit action, side and sign dictionary. Under the signature adopted here, a positive geometric $+\Lambda g_{\mu\nu}$ on the left corresponds to $-\Lambda g_{\mu\nu}/(8\pi G)$ on the matter side. No signed K4 coupling was used to set $G_{\rm eff}$.
7. **Limits of retrieval.** The full Discrete_Einstein_Spacetime §§1,3, Higgs_Mass___Dark_Energy and full v2.7 §5 were not available in the materials located. Their quoted scale, interface description and $5/16,11/16$ split were tested as supplied hypotheses. The project packet field and master action Markdown copies contain placeholder text. No hidden stress components, event rates or physical scales were inferred from those filenames.
8. **External comparison.** [S. M. Carroll, The Cosmological Constant, §§1–2](https://ned.ipac.caltech.edu/level5/Carroll2/Carroll.html) for FLRW equations and vacuum stress, and [D. Wands, J. De-Santiago and Y. Wang, Inhomogeneous vacuum energy](https://arxiv.org/abs/1203.6776) for vacuum exchange. These continuum equations are comparison hypotheses. Neither is a derivation of a UD spacetime.

**Next discriminant.** On the smallest closed neighborhood of the bipyramid, include the surrounding support currents and momentum fluxes. Derive the boundary contribution to the second-moment identity and test whether a state-dependent exterior sector can balance both signed impulses while preserving the prescribed shell. Separately, constrain the pre-event vertex and edge-potential contrasts with a documented trigger and test whether the two matched arms remain admissible. A constant trace or an unconstrained adjustable reservoir cannot settle either question.
