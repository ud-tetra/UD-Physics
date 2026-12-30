# What can choose a path through a change of triangulation?

**Unified Dynamics · Cosmological Closure v0.11 · 30 December 2026 · Development addendum · Physical Promotion = 0**

**RESULT.** A rule using only the incoming chain and its possible transfers selects one **reflected pair**, not one site. A finite interval of controlled evolution can carry the stock across either transfer with all derivatives matched. An isotropic preparation makes a quantitative prediction about how often each pair wins. None of these choices is forced by incidence alone.

[Cosmological Closure v0.10](https://github.com/ud-tetra/UD/blob/40e41a51392cd522fc0364a2e672610aa60e24c8/captures/2026-12-30T155527Z-codex-24446ab4-f33b-4f4e-ab1e-dc20af764b58/UD_Cosmological_Closure_v0.10.md) §§1, 2.3, 4–6 defines the carrier, sign alternatives and guard tests. Its [source package](https://github.com/ud-tetra/UD/blob/40e41a51392cd522fc0364a2e672610aa60e24c8/captures/2026-12-30T155527Z-codex-24446ab4-f33b-4f4e-ab1e-dc20af764b58/UD_Cosmological_Closure_v0.10.zip) supplies model.py, interface.py, race.py and guards.py. The [December branch audit v1.0](https://github.com/ud-tetra/UD-Physics/blob/c861067215c79e052ec4dcd3393a3751f642db6f/artifacts/20261230-codex-sync-cc10-b4f9/evidence-v1/files/UD_CC10_Branch_Audit_v1.0.md) §§4–6 concerns smoothness of averages of existing branches. This addendum changes the evolution during a transition; it does not revise that obstruction. Known parent cases are exploratory. See [protocol](protocol.md), [claim ledger](ledger.json) and [replay](README.md).

## 1. Question, state and admissibility

Use ascending real simplicial chains with unit simplex weights on the 600-cell boundary after one active flip. The 2,644 coordinates of $C_X$ evolve by $L_X=B_X-B_X^\top$ in dimensionless generator time. The boundary matrix $B_X$ lowers degree. Total stock is $\|u\|^2$; edge support is $S_1=\|\Pi_1u\|^2$. In the chart of a shared cap decode 2,640 old coefficients and memory $(E,Q,V,H_m)$ with column Gram matrix $\mathrm{diag}(15,3,18,6)$. Do not use the flat memory norm in place of the actual active-chain norm.

At a link of class $h=|X\cap Y|$ put
$$
J=U_Y\big(I\oplus\mathrm{diag}(p_h,p_h,q_h,q_h)\big)U_X^{-1}.
$$
Use the first strictly later zero of $g_J(u)=\|Ju\|^2-\|u\|^2$ with both markers strict and both incoming and reverse derivatives nonzero, as in v0.10 §1. The 16 fixed laws specify $s_1/s_2$ with $s_h=(p_h,q_h)$; the slash separates classes. For a **new candidate** allow all four local alternatives to compete before applying the first-event and tie tests. For an existing fixed law never alter its signs. We always report which experiment is meant.

At $X=A=(0,78,81)$ use the decoded two unit faces $(0,81,87),(78,81,87)$ and memory $(1,2,3,4)$ in the v0.10 §2.3 frame. There are six destinations: $D=(0,80,81)$ of class 2, $F=(0,80,87)$ and $G=(80,81,87)$ of class 1, and their images under the signed reflection $P$ exchanging 0 and 78. Incoming stock is 287 and edge support 15. The two blind controls are exactly model.py:blind(D), blind(F), stock 278 each.

**NO-GO (equivariant selection).** The reflection fixes the incoming chain and commutes with its signed incidence flow. It therefore fixes the full preceding dwell and any covariantly computed memory of that dwell with invariant initialization. A deterministic equivariant single output would obey $Y=PY$. No such destination is in the six. Even one retained **independent** orientation bit, transforming by a swap, could resolve a selected pair; a bit computed equivariantly from this fixed history cannot. The separate blind controls admit four different sign outcomes each for identical incoming data within that control (v0.10 §§5–6). A new preference can prescribe a sign without discovering a hidden one.

## 2. A candidate preference from local displacement and velocity

Embed the two active carriers by zero extension into the orthonormal union of their oriented simplex bases. Write $a=i_Xu$, $b=i_YJu$, $A_0=i_XL_Xi_X^\top$, $A_1=i_YL_Yi_Y^\top$. For **eligible** transfers minimize lexicographically
$$
H=\|a-b\|^2,\qquad K=\|A_0a-A_1b\|^2 .
$$
Keep unresolved ties. $H$ measures stock displacement in squared norm, $K$ has an additional inverse generator-time squared. They are never added. $K$ compares predicted endpoint velocities, not a measured future. Only the changed columns and their incident neighbors are needed for the differences. The minimal action argument in §3 motivates $H$. Cauchy–Schwarz gives $\int_0^T\|w''\|^2dt\ge K/T$ for any smooth connector, motivating a secondary preference; minimizing this bound need not minimize bending cost.

**EXACT calculation.** For fixed markers, decompose the hypothetical output as $b=b_0+p l+q r$ from the old, lower and upper chart columns. Since $l\perp r$, with $z=a-b_0$,
$$
H=\|z\|^2+\|l\|^2+\|r\|^2-2p\langle z,l\rangle-2q\langle z,r\rangle.
$$
When all four are admissible the signs align with the two overlaps, leaving either zero overlap free. Otherwise minimize over the admissible subset. This decision requires no downstream observation.

| Contact | $H$ in order $++,+-,-+,--$ | $K$ in that order |
|---|---|---|
| D, also PD | 566, 566, 574, 574 | 2098, 2102, 2154, 2158 |
| F, also PF | 554, 590, 550, 586 | 2026, 2286, 1970, 2230 |
| G, also PG | 590, 554, 586, 550 | 2264, 2000, 2256, 1992 |
| blind D | 550, 550, 550, 550 | 1975, 1903, 2007, 1935 |
| blind F | 550, 550, 550, 550 | 1953, 1973, 1937, 1957 |

The all-sign rule first keeps $F,PF$ with $(-,+)$ and $G,PG$ with $(-,-)$. The velocity test leaves $F,PF$ with $(-,+)$, corresponding to outgoing edge rate 62, incoming 60. The two blind controls prefer $(+,-)$ at D and $(-,+)$ at F. A velocity-only comparison happens to agree on these inputs. This is no identification of a universal sign law.

**History check.** For $H(s)=\|(i_X-i_YJ)e^{sL_X}u\|^2$ near $0^-$ the two best pairs share $H(0)=550,\ H'(0)=21$. The second derivatives are $-169$ and $-154$, respectively. Hence sufficiently short backward samples or averages favor F over G, even without $K$. These derivatives follow by differentiating a squared norm, with $J$ fixed by the strict markers. Negative-time scores are hypothetical costs, not additional balanced events.

**Structural blindness.** Write $Z:u\mapsto a-b_0$. For each fixed chart test its columns against the four destination memory columns. Only exceptional columns of the decoder or encoder need checking; elsewhere $Z=0$. A zero overlap row for both upper columns proves that $H(u)$ is independent of $q$ for **every** source vector in that chart. This holds in 24 of 432 class-1 and 72 of 216 class-2 combinations at A (18 links times 6 source and 6 destination labels). Both D rows above have this property. No sampling rate or extra derivative of this scalar within that chart can recover $q$. This does not assert that the velocity score or the balance guard is blind. See replay_cc11.py:scan and enumerate_at.

## 3. A conservative transition of positive duration

**DERIVED, controlled model.** During $0\le t\le T$ use the union space above (2,654 coordinates in these tests), a timer, and the selected endpoint data. Lock other switches until release at $b$; restart the first-strictly-later rule there. This is a temporary common carrier, not a claim that both triangulations form one physical manifold. Assume $T>0$ and $\|a\|=\|b\|=R>0$. The zero case is constant. No universal isometric extension of the generally nonisometric $J$ is asserted.

Let $\rho(x)=e^{-1/x}$ for $x>0$, zero otherwise, and $h(x)=\rho(x)/(\rho(x)+\rho(1-x))$. It is smooth, flat at its endpoints, and has integral $1/2$ on $[0,1]$ by reflection. Choose $0<\tau<T/2$.

1. Evolve from $a$ with generator $(1-h(t/\tau))A_0$ for time $\tau$. Arrive at $u_0=e^{\tau A_0/2}a$.
2. Join $u_0$ to $u_1=e^{-\tau A_1/2}b$ in $T-2\tau$ with flat endpoint velocities of every order. Set $e=u_0/R$, $\cos\theta=e^\top u_1/R$, $n=(u_1/R-e\cos\theta)/\sin\theta$. The skew generator is $\dot z\,\theta(ne^\top-en^\top)$, where $z$ is any smooth progress from 0 to 1 flat at both ends, for example $h$ of the fractional middle time. The orbit is $R(e\cos(z\theta)+n\sin(z\theta))$. Use the constant path at coincidence. At antipodes an additional perpendicular direction is required.
3. Evolve from $u_1$ with generator $h((t-T+\tau)/\tau)A_1$ to reach $b$ exactly.

Every stage satisfies $d\|w\|^2/dt=2w^\top\dot w=0$ by skewness. At the two inner joins all positive-order derivatives vanish. At the external joins the generator and its derivatives match those of the incoming and outgoing dwells. Differentiating the evolution repeatedly proves agreement of every endpoint derivative, so $\|\Pi_1 w(t)\|^2$ is smooth as well. It need not be constant. The two original endpoint edge rates may differ because they now occur at different times.

**Sharp cost.** With no bound on control rates or acceleration, the infimum of $\mathcal A=\int_0^T\|\dot w\|^2dt$ for such smooth joins is
$$
\inf\mathcal A=\frac{R^2}{T}\arccos^2\!\left(1-\frac{H}{2R^2}\right).
$$
Indeed the angle from $a/R$ changes at a rate bounded in absolute value by $\|\dot w\|/R$ by projection onto the tangent plane, extended by continuity of arc length at the poles. Apply Cauchy–Schwarz in time. For sharpness let $\tau\downarrow0$. Use a middle progress derivative in fractional time proportional to $h(x/\lambda)h((1-x)/\lambda)$; as $\lambda\downarrow0$ its normalized squared integral tends to 1 by bounded convergence. The two exterior costs vanish and the middle angle tends to the endpoint angle. Equality requires a constant-speed shortest arc. For all 32 rows the incoming velocity is not even collinear with the tangent projection of $b$ (strict squared Cauchy test). Thus the bound is an infimum, not an attained minimum there. It orders $H$ for common $R,T$. It diverges for fixed nonzero displacement as $T\downarrow0$. This functional has units of stock per generator time, not physical energy.

**Incidence-only implementation of the middle stroke.** An alternative avoids the dense plane generator. The face-incidence graph of the union is connected: each active complex is connected and they share vertices. Root any spanning tree. In reverse tree order rotate each parent-child pair $(x,y)$ to $(\sqrt{x^2+y^2},0)$ using angle $\operatorname{atan2}(y,x)$ in the convention $(cx+sy,cy-sx)$. Skip zero pairs. Induction concentrates $u_0$ at the root as $+R$. Reverse the schedule for $u_1$ with opposite angles. At most $2(N-1)$ rotations suffice for $N$ coordinates. Smooth each angle with $h$ on its own time slot. Each pulse uses only one incident pair with a signed controllable rate. This construction proves local coupling suffices **with scheduling**; its cost need not approach the bound. Computing the schedule still requires state information. Neither law is the unmodified incidence evolution.

**NUMERICAL cross-check.** With $T=1/8,\ \tau=T/8$, replay_cc11.py:bridge independently builds incidence by signed deletion. All 32 rows reached the endpoint: maximum norm errors below $3.2\times10^{-15}$ (arc) and $1.2\times10^{-14}$ (tree); maximum sampled absolute stock drift below $3.5\times10^{-13}$. For $F:(-,+)$ the arc midpoint edge support is approximately 15.354598 versus 15 at either end. These are floating point checks of explicit propagators, not a time-step proof. Timing, lockout, signs and controller work remain inputs.

## 4. Frequencies without inserting destination counts

Here keep each **fixed** sign law. Use the six signed private old edges $d_i,d_{Pi}$ of v0.10 §4.1. They are distinct unit axes. Put $v_i=d_i-d_{Pi}$ for $i=D,F,G$. Prepare
$$
x(-\delta)=e^{-\delta L_X}u+\epsilon\sum_i\xi_i v_i,
\qquad 0<\epsilon\le\delta,
$$
using source coordinates. The three $v_i$ have squared length 2 and are orthogonal. The reflection reverses the disturbance. Its squared norm is $2\epsilon^2$ when $\|\xi\|=1$. This is an explicit preparation, not an assertion of an endogenous random source. Symmetry makes the cross term with the unperturbed input zero.

The incoming slopes $\sigma_i$ from v0.10 §4.1, recomputed here, are $(38,62,34,58)$ for D, $(28,64,32,68)$ for F and $(78,18,78,18)$ for G, indexed by **that site's** sign pair. At the contact plane the guard increments are $\pm 2\epsilon p_h\xi_i$ on pair $i$, zero elsewhere. Hence as $\delta\to0$ the leading normalized advances are
$$
a_i=2|\xi_i|/\sigma_i,\qquad
i_{\rm first}=\arg\max_i a_i .
$$
A positive $p_h\xi_i$ picks the representative, negative its reflection. The time of this earlier arrival is $-\epsilon\max_i a_i+o(\epsilon)$ at strict maxima. The following estimates justify the ordering despite possible changes in the other twelve markers.

**Finite window certificate.** For $\delta=2^{-50}$ reuse the v0.10 §4.2 estimates, checked by race.run over 432 guard tests: 304 zeros with absolute slope at least 4, the rest $\pm6$. The disturbance norm coefficient is $\sqrt2<3$. The forward operator bound is 186, generator bound 13, and reference plus perturbed norms sum to less than 35. The perturbed state is within $224\delta$ of the reference and endpoint propagation changes the kick by at most $39\delta\epsilon$. Applying the quadratic difference bound to the guard and its derivative gives normalized endpoint error $E_0=186\cdot35\cdot39\delta$ and slope error $e_0=26\cdot186\cdot35\cdot224\delta$. Marker and reverse margins remain strict by the same estimates as v0.10.

Integration from the endpoint puts each existing driven advance within
$$
r=\frac{E_0+e_0/9}{18-e_0}=\frac{6699875}{30399297427879488}
$$
of its signed linear prediction: the latter is at most $1/9$ in magnitude. Non-driven zeros have advance at most $E_0/(4-e_0)$. The maximum linear advance exceeds $1/78$ since $\max|\xi_i|\ge1/\sqrt3$. Its endpoint sign is secure and its root lies inside the window by monotonicity. No other label can preempt it except another driven competitor within $2r$ of its score. The undriven bound also handles sites that become strict after perturbation.

**Isotropic law.** Declare $\xi$ uniform on the unit sphere in the three-dimensional coefficient space. This asks for rotational invariance on that **chosen** subspace, stronger than the carrier reflection. Relative to axis $i$ the positive cone projects to a rectangle with half widths $a'=\sigma_j/\sigma_i,\ b'=\sigma_k/\sigma_i$ on the unit tangent plane. The area element under radial projection is $(1+y^2+z^2)^{-3/2}dy\,dz$. Its integral is $4\arctan(a'b'/\sqrt{1+a'^2+b'^2})$ by two integrations. Include the negative cone and divide by $4\pi$:
$$
W_i=\frac2\pi\arctan\frac{\sigma_j\sigma_k}
{\sigma_i\sqrt{\sigma_i^2+\sigma_j^2+\sigma_k^2}} .
$$
The two members each receive $W_i/2$. The cones partition the sphere up to null boundaries. The largest weight is attained at the smallest slope since the arctangent argument is proportional to $1/\sigma_i^2$ for the same triple.

For a close race one of the six linear forms $2\xi_i/\sigma_i\pm2\xi_j/\sigma_j$ lies within $2r$ of zero. Each coefficient vector has norm at least $2/78$. Projection of a uniform sphere point onto a unit direction is uniform on $[-1,1]$ by spherical band area. A union bound and coupling with the same direction give total variation distance at most
$$
468r=\frac{87098375}{844424928552208}<1.04\times10^{-7}
$$
from the limiting law, allowing arbitrary disposition of unresolved close races. This bound concerns the declared finite preparation, not a floating point root finder.

**Equal-magnitude control.** Independently choose three fair signs with $|\xi_i|=1/\sqrt3$. Both ensembles have exactly fixed length, zero mean and covariance $I/3$; the perturbation covariance is $\epsilon^2\sum_i v_i v_i^\top/3$. Now the smallest slope wins with certainty. All triples have distinct integer slopes, so the minimum possible gap exceeds $2r$ here. Isotropy thus matters even after matching total stock and second moments.

| Identity signs, $++/++$ | D | F | G | Limiting mean right edge rate |
|---|---:|---:|---:|---:|
| Uniform labels, assumed | $1/3$ | $1/3$ | $1/3$ | 60 |
| Sphere | 0.358082 | 0.547368 | 0.094551 | 59.621427 |
| Equal magnitudes | 0 | 1 | 0 | 58 |

Use $60+2p_2W_D-2p_1W_F$ from v0.10 §2.3. These are outgoing dwell rates at the unperturbed limiting contact, not the derivative during the controller stroke. The sphere row is rounded independently. A seeded sample of 262,144 normal directions, shared across the 16 laws, gave maximum absolute pair-frequency error 0.001292 or less. This checks the angular integral, not actual physical frequencies or 16 independent experiments.

## 5. The discriminating test: change only one memory entry

**EXACT conditional.** At the parent state all 16 fixed sign laws agree on which pair has least displacement and which is most probable under isotropic preparation. If $q_1=+1$, F has smaller $H$ than D and G and slope 28 or 32, below D's minimum 34 and G's 78. If $q_1=-1$, G has smaller $H$ and slope 18, below D and F. This finding led to an exploratory challenge; it did not enter the scoring rule.

In the declared eight single-unit variations of $(1,2,3,4)$ there are 128 variation/law rows. Exclude 16 with zero private coupling and 24 failing the sufficient guard checks; exclusion says nothing about their true outcomes. Among 88 retained, 84 agree uniquely, two have a tied probability maximum and two have disjoint answers. Both strict disagreements occur at $(2,2,3,4)$, for $+-/++$ and $+-/+-$.

**Exact counterexample family.** Fix $+-/++$, hold the old chain fixed and let the first decoded entry be $e\in[1,2]$. The memory column being varied is pure edge grade, so it changes no face marker. The signed reflection still fixes the source. In pair order the following are exact.

| Pair | Displacement $H$ | Velocity $K$ | Forward $\sigma$ | Reverse slope convention of interface.py |
|---|---|---|---|---|
| D | $540+26e^2$ | $1908+8e+182e^2$ | $48-10e$ | $-4e$ |
| F | $558+32e^2$ | $2072+24e+190e^2$ | $72-8e$ | $10e-8$ |
| G | $522+32e^2$ | $1810+190e^2$ | $24-6e$ | $40-6e$ |

The reverse convention differentiates destination stock minus pulled-back source stock. To verify the identities, the state depends affinely on $e$ and every table entry is quadratic or lower. Evaluate the oriented maps and forms at $0,1,2$ to fix their coefficients; zero is an interpolation node only. For all 108 fixed-law label tests, 32 defects have strict sign and 76 vanish identically with nonzero slope. For each polynomial $f$ requiring a strict sign, the three values $f(1), f(1)+f'(1)/2, f(2)$ have that sign; they are its coefficients in the nonnegative quadratic Bernstein basis on $[1,2]$. This verifies local exclusion on a sufficiently short preceding dwell. See replay_cc11.py:interval_family. In the race the private response gains the same positive factor $e$ on every pair. The limiting ordering therefore still uses $\sigma_i$ alone. This uses a sufficiently small kick relative to the preparation window; the numerical bound in §4 is for the parent only.

Now $H_D-H_G=18-6e^2$ and $H_F-H_G=36$. At $e=\sqrt3$, $K_D-K_G=74+8\sqrt3>0$. Thus the displacement/velocity rule selects G through $\sqrt3$ and D above it. **The isotropic mode remains G throughout.** A velocity-only rule also stays with G. At $e=2$ the displacement scores are $(644,686,650)$ and slopes $(28,56,12)$. These mechanisms can be separated without changing the geometry or searching physical targets.

## 6. What is still missing?

The cost rule applies at a tie. Small generic perturbations resolve the event earlier, before that rule can be used. The most probable site of a perturbed experiment is not logically required to minimize an exact-tie cost. A discriminating follow-up should hold the sign law fixed, generate perturbations from a specified incoming dynamics rather than stipulate a measure, and compare the full frequencies across the crossing. The duration, rate budget, source of any orientation bit and dynamic guard lockout also require a source. No identification of physical time, light propagation, gravity, pressure or cosmological parameters follows.
