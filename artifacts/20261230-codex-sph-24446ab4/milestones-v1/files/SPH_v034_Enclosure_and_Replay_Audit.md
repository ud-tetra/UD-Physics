# SPH v0.34 finite-torus enclosure and Gauss replay audit

**PASS_SCOPED / EXACT_CONDITIONAL / NUMERICAL / OPEN. Physical Promotion = 0.**

Audit source is [SPH v0.34 §§3–5 in UD-Physics draft PR #493](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_FULL_TORUS_ENCLOSURE_v0.34.md#3-all-block-schur-certificate), pinned to commit 1069e20238963ff2f54f7f3dfe1f982a304a562d. The [compact results](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/results_v034_compact.json) and the corresponding mathematical receipt agree. The current PR head still points to that commit.

## A. Schur and enclosure audit

The audit regenerated all 64 graph Green blocks with Gaussian-integer inverse-product checks, including the projected inverse at zero momentum. This verifies the graph inverses. The matter bounds at the rational center also require the state-dependent witnesses described in the report.

The report covers 64 momentum blocks through 36 conjugacy representatives. The center has 49 loop directions at zero momentum and 48 in each nonzero block. The source bounds the matter denominator below by \(d=3/25\) on all relevant tangents and reports an all-block Schur floor \(\sigma=149/50000\). Exact graph and basis arithmetic is supplemented by residual-enclosed IEEE binary64 calculations under the declared rounding model.

For a saved response \(X\), with \(E=W-DX\) and \(D\succ0\),
\[
W^*D^{-1}W=W^*X+X^*W-X^*DX+E^*D^{-1}E .
\]
The omitted last term satisfies \(0\preceq E^*D^{-1}E\preceq \|E\|^2 I/d\). This verifies the sign of the compact witness correction. With \(\|E\|<7/10000\), the correction to \(M-2W^*D^{-1}W\) has norm at most \(49/6000000\), approximately \(8.1667\times10^{-6}\), before floating arithmetic terms. The report's total compact envelope is \(8.204521\times10^{-6}\), below its \(10^{-5}\) budget. The raw response arrays and numerical scripts are named in the archive manifest and were unavailable in the retrieved sources. Their operator and factor residuals were not independently replayed here.

Using the reported \(\|D^{-1}W\|<51/100\), completion of the square gives the full center stiffness bound
\[
\frac{\min(2d,\sigma)}{(1+51/100)^2}
=\frac{149}{114005}>\frac1{1000}.
\]
The exact scalar calculations below use the report's bounds for the gradient and Hessian variation.

| Quantity | Value |
|---|---|
| Center gradient bound \(g\) | \(3/10^{13}\) |
| Configuration ball radius \(r\) | \(1/10^8\) |
| Uniform configuration Hessian floor \(\mu\) | \(1/1000-10^4r=9/10000\) |
| Boundary excess \(\mu r^2/2-gr\) | \(21/(5\times10^{20})=4.2\times10^{-20}\) |
| Root distance \(g/\mu\) | \(1/(3\times10^9)\) |

The positive boundary excess places the minimizer inside the ball. Strict convexity gives uniqueness there. The positive Hessian of the locally reduced Hamiltonian and energy conservation give local Lyapunov orbital stability under the declared action and arithmetic assumptions.

### Explicit conservative momentum bound

The reduced Hamiltonian is \(H(x,p)=f(x)+\|p\|^2/2\). A trajectory starting at the rational center \(x_c\) with \(\|p\|\le 7/(25\times10^9)=2.8\times10^{-10}\) has excess energy at most \(49/(125\times10^{19})=3.92\times10^{-20}\). This is strictly below the certified boundary excess \(4.2\times10^{-20}\), so continuity and exact energy conservation exclude a configuration-space exit through \(\partial B_r(x_c)\). This is a sufficient bound for this particular initial class in the exact reduced flow. It is not a bound on the largest admissible kick, a physical timescale, or a conclusion about the much larger numerical kicks.

## B. Nonlinear replay disposition

Six completed positive-sign runs at amplitude \(10^{-4}\) cover \(s\in[0,1]\) at steps \(1/40\) and \(1/80\). They perturb the softest nonuniform \(q=(\pi/2,0,0)\) mode, a pure harmonic Wilson loop, and transverse electric momentum. The pure harmonic perturbation leaves the softest mixed uniform harmonic–local mode near \(0.003094\) untested dynamically.

| Fine-step diagnostic | Reported bound or range |
|---|---|
| Max energy drift | \(2.9292\times10^{-12}\) |
| Max norm drift | \(5.1503\times10^{-13}\) |
| Max Gauss residual | \(1.16812\times10^{-16}\) |
| Sampled \(L_\infty\) RMS | \([1.645950607641,1.645950608305]\) |
| Sampled \(P(d\ge2)\) | \([0.575271106913,0.575271107654]\) |

These are sampled diagnostics. The negative-sign attempts timed out. Horizons \(s=4\) and \(s=24\) were not completed. The state-dependent Schur witness replay, the mixed uniform run, and any longer-horizon claims remain open.

## C. Remaining decision gate

Priority 99 has a written conditional proof and independently checked exact implications. Priority 97 has a short-time numerical pass on three specified perturbations. Full independent verification requires the archive files named in the report, particularly the Schur witnesses, runnable replay bundle, and the numerical arrays or equivalent pinned inputs. Priority 96 remains open with all-\(\pi\) and relaxed frozen backgrounds specified separately. Finite \(4^3\) orbital stability supplies no infinite-volume localization radius or physical promotion.

