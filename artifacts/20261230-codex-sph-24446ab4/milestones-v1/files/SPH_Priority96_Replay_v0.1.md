# SPH v0.34 | Priority 96: reconstructing the relaxed background

Replay addendum v0.1 · 28 December 2026 · 20261228-codex-replay-e3455dbb92 · Discovery · Physical promotion = 0

**RESULT — NUMERICAL / PASS_SCOPED.** The seeded background was recovered. Freezing this periodic link profile increases the estimated pair binding gap relative to each background's own continuum threshold in both source windows and in an additional matched-volume control. The control gives a 25.75% larger gap. None of these calculations orders the exact infinite-volume gaps.

## 1. Sources and comparison rule

- SPH quantitative v0.32 (source archive), §§1–4, and replay bundle (source archive): quotient geometry, seed, action, active_torus_v032.py and periodic_v031.py. A fresh run used the two original scripts, with no old solution arrays in its input directory.
- SPH v0.33c replay bundle (source archive), fulltype_v033.py and gaussian_v032.npz: matched finite-window solver and archived 26-entry diagonal Green quadrature. Only green_diag is required from the latter. It is not the finite-torus Green diagonal. Both source archives contain identical geometry, Gaussian input and initial relaxed solution hashes.
- [SPH full torus v0.34](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_FULL_TORUS_ENCLOSURE_v0.34.md), §§1, 6, 9 and [compact data](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/results_v034_compact.json), UD-Physics draft PR #493, commit 1069e20238963ff2f54f7f3dfe1f982a304a562d. The two Newton steps and the relaxation wrapper were reconstructed here. No v0.34 saved center, interval witnesses or precomputed Hessian were used. This is a numerical replay of Priority 96, not a rerun of the Priority 99 certificate.

The two existing grid results, seed and threshold were known. After reproducing them we declared the third calculation in control_plan.md. It keeps the entire outer cell boundary of the smaller cube fixed. The curvature and symmetry checks below are exploratory follow-ups. No fitting to measured targets.

## 2. Rebuild from the seed

The $4^3$ periodic Kuhn complex has 26 simplex types, 74 oriented link representatives and 72 diamond orbits, or 1,664 nodes, 4,736 links and 4,608 diamonds. The signed orbit incidence $R$ has rank 25. With orthonormal $T$ spanning $\ker R$, $\theta=T\ell$ has 49 real uniform variables. The diamond matrix $C$ has rank 46. Three harmonic directions remain in the uniform space. Keep all $64\cdot26^2=43,264$ complex matter amplitudes in the zero-total-momentum fiber. This is not all 64 total-momentum fibers.

**Conventions.** Use $a=1$, $\kappa=1/100$, transverse electric momentum zero and the code's phase coordinates. For a normalized conjugate pair, profile the lowest eigenvalue of the sum of the two signed hopping operators and the diagonal half-effective-resistance potential. With $V=64$ the profiled energy is
$$
F(\ell)=e_0(T\ell)+\kappa V\sum_{j=1}^{72}[1+\cos((CT\ell)_j)].
$$
Thus zero hopping phase in this chart corresponds to the source's all-$\pi$ magnetic reference. Do not swap $1+\cos$ for $1-\cos$ without also converting phases. The nonbinary test is $|\sin((CT\ell)_j)|>10^{-6}$, independent of that sign convention.

**Initialization.** Use the archived ordering of simplex types, orbit directions and SciPy null-space columns. Let $\sigma$ be the deletion signs in this order. Set $\ell_0=T^T(\pi\sigma/2)+0.05\,d$, with $d$ the normalized 49-dimensional standard normal draw from NumPy default_rng(320493). A seed alone would not fix a vector in a differently ordered basis. L-BFGS-B uses 25 iterations maximum, gtol $10^{-7}$, ftol $10^{-12}$, maxls 20.

| Stage | Total energy | Full-link gradient norm | Nonbinary |
|---|---:|---:|---:|
| Seed | −8.79673209958339 | — | — |
| Stopped by relative energy, 15 iterations / 17 evaluations | −8.93676510364998 | $1.16836\times10^{-7}$ | 60 |
| First Newton update | −8.936765103650 | $1.60\times10^{-15}$ | 60 |
| Second Newton update | −8.93676510365020 | $1.13\times10^{-15}$ | 60 |

The archived orbit-coordinate gradient norm of $9.34686\times10^{-7}$ divides by $\sqrt V=8$ for the per-link Euclidean gradient norm of the uniform lift. The 49 projections contain the whole uniform gradient when gauge components vanish. The newly generated unpolished NPZ matched the original file byte-for-byte in this environment. At the polished point matter energy was −9.07849630089786 and the magnetic contribution was +0.141731197247659. The eigen residual was $7.47\times10^{-14}$, different from the original report's $3.03\times10^{-15}$. The total energy differs by less than $8\times10^{-14}$. No equality of the exact rational centers is claimed.

**Newton formula.** Write $K$ for the normalized-pair Hamiltonian, $y$ for its simple lowest state in the working fiber, $W_i=(I-yy^*)\partial_i K\,y$ and $D=K-e_0 I+yy^*$. Differentiating the eigen-equation in the phase-orthogonal chart gives $\partial_i y=-D^{-1}W_i$. Therefore the profiled Hessian is the fixed-state second derivative $M$ including magnetism minus $2\operatorname{Re}(W^*D^{-1}W)$. Solve the 49 linear systems and take the Newton step twice. The last response residual was below $1.34\times10^{-14}$ and minimum uniform Hessian eigenvalue divided by $V$ was 0.00309444672. This tests only the uniform block.

**60/72 is robust as a classification of this numeric output.** The largest of the 12 small absolute sines was $1.21\times10^{-15}$; the smallest of the 60 others was 0.02023903849. Any threshold from $10^{-12}$ through $0.02$ gives the same count in these arrays. Exactly 3,840 translated diamonds are therefore flagged by the software, not 3,840 independent observations. This is not a proof of exact binary phases, a universal count, or attraction to this minimum from generic seeds.

## 3. Frozen infinite graph, finite momentum windows

Extend the orbit phases periodically. Freeze them, remove the common extensive magnetic background within each case and use the **same** bare Green kernel $G=(RR^T)^+$ in the corresponding graph representation, independent of the phases. The hopping edge from upper type $a$ to lower $b$ with offset $d$ contributes $-\overline{u_e}e^{ik\cdot d}$ at $(a,b)$ and its conjugate at $(b,a)$; $u_e=e^{i\theta_e}$. Sum duplicate type pairs. The one-particle matrix $B_U(k)$ adds $G_{aa}(0)/2$ on its diagonal. The continuum comparator is twice its lowest band minimum. The pair operator uses the conjugate channel and unchanged Green kernel at momentum differences. The binding estimate is this threshold minus the computed bound-state energy, not a comparison of raw total energies across different backgrounds.

A $9^3$ scan with eight BFGS starts gave a relaxed numerical minimum at $k=(\pi/2,\pi/2,\pi/2)$ in this gauge. Seven BFGS starts returned normal convergence; one flagged precision loss (final gradient norm about $1.15\times10^{-9}$). All eight energies agreed to $10^{-10}$ and every start was retained. The gradient norm at the stated symmetry point is below $10^{-15}$. Thresholds: −9.06098703279479 relaxed and −13.48189192123769 all-$\pi$. The relaxed global minimum has not been enclosed. All 676 internal channels are retained in the solver. It uses a Duffy-type singular cell rule, nearby cell averaging, linear FFT convolution, complex64 kernel, and complex128 states. The source solver uses a low-band initial guess; this is not a projection to a single channel.

| $n^3$ | $h$ | Cell width $nh$ | All-$\pi$ gap | Relaxed gap | Relative increase | RMS diagnostic, all-$\pi$ → relaxed |
|---|---:|---:|---:|---:|---:|---:|
| $13^3$ | .009 | .117 | .000244317673 | .000308366545 | 26.22% | 88.22 → 72.07 |
| $21^3$ control | $39/7000$ | .117 | .000247029561 | .000310629804 | 25.75% | 90.98 → 73.89 |
| $21^3$ | .007 | .147 | .000253760466 | .000325886874 | 28.42% | 87.23 → 69.24 |

The largest absolute discrepancy from the four published gap estimates was $1.10\times10^{-15}$ or less using the inherited stencil and quadrature. All six finite residuals were below $8.62\times10^{-8}$. These residuals do not bound the omitted region or the infinite-volume error.

**New control.** The edge of a cell-centered cube is $nh/2$ from its center; the last sample is only $(n-1)h/2$ away. Holding the former at .0585 and refining changes the relaxed gap by +0.734%, the reference by +1.110% and their difference by −0.700%. At fixed $n=21$, the broader window also changes spacing: the difference rises 13.4%, so that change cannot be assigned to cutoff alone. The relative ordering survives this limited comparison. RMS here is a finite-difference diagnostic with zero extension, not a certified radius or a length in meters. The common analytic lower bound $1/167270400$ from v0.34 §6 does not order the two gaps.

**Exploratory cutoff check, performed after the first control.** At common $h=0.007$, the three nested cubes give:

| Grid | Outer sample | All-$\pi$ gap | Relaxed gap | Increase |
|---|---:|---:|---:|---:|
| $13^3$ | .042 | .000233491578 | .000286532092 | 22.72% |
| $17^3$ | .056 | .000246667484 | .000311121743 | 26.13% |
| $21^3$ | .070 | .000253760466 | .000325886874 | 28.42% |

The two new pairs have discrete residuals below $9.16\times10^{-8}$. At fixed spacing the gap difference grows by 35.98% from the smallest to largest cube. The ordering is consistent; its magnitude is not converged. The last row is reused, not an independent trial. This makes omitted momentum support a priority over quoting more significant figures.

## 4. A tensor consequence of the comparison

**DERIVED — shape theorem.** In translation coordinates take $f_1,f_2,f_3$ equal to the standard basis and $f_4=-\mathbf1$. A Kuhn tetrahedron walks three of these four steps; the fourth closes the path. Any permutation acts by an integer unimodular matrix $A$ on the first three columns. A cyclic shift of the four-step word moves the omitted step to the end and changes only the translate of the tetrahedron. This permutes all simplex and edge orbits. The script verifies the action directly on 26 types and 74 link offsets for every permutation.

Let $p(a)$ denote the permuted type and $t_a$ its translation. The offset transforms as $d'=Ad+t_b-t_a$. Center at $k_*$ and set $w_e=\bar u_e e^{ik_*\cdot d_e}$. Suppose that (i) the diagonal self-energies are preserved, (ii) for every permutation $w_{e'}/w_e=z_a\bar z_b$ for unit type phases, and (iii) the band is simple and twice differentiable near the center. At $q'=A^{-T}q$, each transformed hopping element differs from the original by the diagonal unitary factors $z_a e^{-iq'\cdot t_a}$ and their conjugates at $b$. Thus the band obeys $E(k_*+q')=E(k_*+q)$.

The quadratic coefficient $H=\nabla^2 E(k_*)$ satisfies $AHA^T=H$. Ordinary permutations give common diagonal $d$ and off-diagonal $b$. Swapping $f_1$ and $f_4$ makes the transformed $(1,2)$ entry $d-b$, so $d=2b$. Consequently
$$
H=b(I+\mathbf1\mathbf1^T),\qquad \operatorname{spec}H=(b,b,4b).
$$
The kernel of all symmetry constraints on the six symmetric entries has dimension one, verified by integer rank 5. This fixes shape, not magnitude. Ordinary coordinate permutations alone do not suffice: $I$ respects the three-coordinate permutations but fails the fourth-step swap.

**Metric and scope.** The bare graph acoustic tensor recomputed by eliminating the type potentials is $D_G=O^T[I-B_0(B_0^TB_0)^{-1}B_0^T]O=(21/10)(I+\mathbf1\mathbf1^T)$, where $O$ is the offset array and $B_0$ the reference-column-deleted edge-by-type incidence. Exact rational arithmetic verifies the equality. Relative to $D_G$, the three generalized eigenvalues of $H$ are all $10b/21$. The 4:1 ratio refers to the ordinary Euclidean convention in the chosen lattice coordinates. Neither tensor is identified with a spacetime metric.

For the all-$\pi$ hopping chart the phase condition holds at zero by $w_e=1$. The exact infinite bare Green diagonal is invariant under the graph action by relabeling, equivalently by change of variables on the momentum torus. The all-$\pi$ ground band at zero is simple by connectivity and real nonpositive off-diagonal entries. For the **relaxed** numerical phases, the direct type-phase equations pass for all 24 permutations with worst residual $3.70\times10^{-15}$ or less. The archived self-energy symmetry error was below $4.28\times10^{-15}$. These are numerical checks of the hypotheses, not an exact symmetry proof for the stationary solution.

For a normalized simple eigenvector $v$ and other eigenvectors $v_r$, differentiating the band equation as in §2 gives
$$
H_{ij} = \langle v,\partial_{ij}B_U\,v\rangle -
2\operatorname{Re}\sum_{r>0}
\frac{\langle v,\partial_i B_U v_r\rangle\langle v_r,\partial_j B_U v\rangle}{E_r-E_0}.
$$
Numerical evaluation gives:

| Background | Mean perpendicular curvature | Body-diagonal curvature | Separation from next band at center |
|---|---:|---:|---:|
| All-$\pi$ | 0.332893350 | 1.331573399 | 4.438404 |
| Relaxed | 0.250029784 | 1.000119137 | 1.519891 |

Centered finite differences at step .001 agreed entrywise to within $5.75\times10^{-8}$. The scale fell by **24.89%** in both directions. $H$ is a Hessian, hence twice the coefficient of the quadratic form in a Taylor expansion. The smaller kinetic cost for small momenta is consistent with stronger binding at fixed Green kernel. This local calculation does not determine the global pair energy or prove causation of the entire gap change.

## 5. Disposition and next discriminant

- S96-R1 — NUMERICAL: seeded 60/72 solution and two-step uniform polish reproduced. No attractor, exact rational reconstruction or global minimizer claim.
- S96-R2 — NUMERICAL: both published finite windows and additional fixed-volume comparison passed.
- S96-R3 — EXACT conditional: 24 symmetries force a one-parameter Hessian; exact bare graph calculation. Relaxed-background symmetry is numerically supported.
- S96-R4 — OPEN: a full Brillouin-zone error enclosure, global relaxed threshold, true radius and infinite active stability. The 4:1 result is not independent physical evidence.
- Recommended: bound the omitted high-momentum block and the low-to-high coupling. To order exact gaps one needs a lower bound for the relaxed gap exceeding an upper bound for the all-$\pi$ gap. Agreement on finite grids alone does not meet that rule.

The package includes the rebuilt background, link and diamond tables, exact analysis code, solver inputs, numerical histories, pre-run control rule, source receipt and replay instructions. All energies and momenta are model coordinates. No outside review, GitHub write or notebook ingestion is implied.
