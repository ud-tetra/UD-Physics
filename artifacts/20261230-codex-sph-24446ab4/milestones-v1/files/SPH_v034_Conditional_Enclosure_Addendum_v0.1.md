# SPH v0.34 conditional enclosure addendum v0.1

2026-12-14. **EXACT CONDITIONAL / NUMERICAL / OPEN.** Development record. Physical Promotion = 0.

## Source and claim

This addendum uses [SPH v0.34 §§3–6 and §9](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_FULL_TORUS_ENCLOSURE_v0.34.md#3-all-block-schur-certificate) at draft PR #493 head `1069e20238963ff2f54f7f3dfe1f982a304a562d`. The PR description still references an earlier session checkpoint. The attached audit has SHA-256 `83ef67a2990a2407e527d2b9ca806e669fff7ad168360c6398126ce65be37f2a`. The addendum extends its sufficient trapping bound using the sharper constants in the pinned report.

Let `x = (w, ell)` be the local reduced configuration in the real projective matter tangent and the real link cycle space, with Euclidean product norm. Let `x_c` be the rational center. The reduced Hamiltonian is `H(x,p) = f(x) + ||p||^2/2`, with `f` real valued and `p` the transverse electric momentum. Assume the source action, chart, exact energy conservation, and the bounds in §§3–4 under the stated arithmetic model.

**Claim.** The configuration ball of radius `r = 4/10^7` centered at `x_c` contains exactly one stationary configuration. Every exact reduced trajectory from `x_c` with `||p(0)|| <= 1/10^8` stays strictly inside that configuration ball. These are native coordinate and momentum norms.

## Derivation

The lower bound on the center configuration Hessian obtained from the Schur complement and the triangular change of variables is `c = (149/50000)/(1+51/100)^2 = 149/114005`. Section 4 gives the third-derivative bound `L = 67062/25` on the chart region with each component norm at most `1/2`. The gradient bound is `g = 3/10^13`. The new ball lies in that chart region.

The Hessian has uniform floor `c - L*r = 166709669/712531250000 > 0`. Along each radial segment, integration of the Hessian floor `c - L*t` at distance `t` from the center gives the boundary excess
`f(x) - f(x_c) >= c*r^2/2 - L*r^3/6 - g*r = 5402675409/71253125000000000000000000 > 7/10^17`.
The minimum exists on the closed finite-dimensional ball and lies in its interior. Strict convexity gives uniqueness, so this is also the root enclosed in the smaller original ball.

The initial kinetic energy is at most `1/(2*10^16)`, below the boundary excess. Conservation of the exact Hamiltonian and nonnegative kinetic energy preclude crossing the boundary. The sublevel reached by these initial data is compact inside the chart in both configuration and momentum, giving continuation for the smooth reduced flow.

The new sufficient configuration radius is 40 times the original audit radius. The sufficient pure-momentum cap at the center is 250/7 times the original cap. The new cap applies to exact flow from that center. Section 5's amplitude `10^-4` and native horizon `s=1` remain numerical evidence only.

## Exact arithmetic replay

Run with Python 3. The verification checks the scalar implications from the reported operator bounds.

```python
from fractions import Fraction

matter_floor = Fraction(3, 25)
schur_floor = Fraction(149, 50_000)
response_cap = Fraction(51, 100)
center_floor = min(2 * matter_floor, schur_floor) / (1 + response_cap)**2
third_derivative_cap = Fraction(67_062, 25)
gradient_cap = Fraction(3, 10**13)
radius = Fraction(4, 10**7)
momentum_cap = Fraction(1, 10**8)

hessian_floor = center_floor - third_derivative_cap * radius
boundary_excess = (
    center_floor * radius**2 / 2
    - third_derivative_cap * radius**3 / 6
    - gradient_cap * radius
)
assert center_floor == Fraction(149, 114_005)
assert hessian_floor == Fraction(166_709_669, 712_531_250_000) > 0
assert boundary_excess == Fraction(5_402_675_409, 71_253_125 * 10**18)
assert boundary_excess > Fraction(7, 10**17) > momentum_cap**2 / 2
```

## Remaining evidence gates

- **Priority 99.** The state-dependent all-block Schur witness replay is open. The pinned report's archive addendum names `SPH_v034_Schur_witnesses.zip` with SHA-256 `aacab3a31e860010ff14e71177df541cdfb849164d67d132f72c8428f22da9da` and `SPH_v034_replay_bundle.zip` with SHA-256 `fa6b9593fe175d59ee5701a6fa463b9f6eafa21bcf190698fcc7f613fb472df0`. The ZIP bytes were not available from the checked repository or saved-file search. For intake, check the archive and internal manifests, then regenerate the 36 representative operator, response, and shifted-factor residual checks.
- **Priority 97.** Six reported trajectories cover three positive-sign perturbations to `s=1` at two step sizes. The mixed uniform mode, completed negative-sign controls, and horizons `s=4,24` remain open. Independent trajectory replay requires the runnable bundle and pinned inputs.
- **Priority 96.** The attachment calls this open. The pinned report §6 is more specific. It supplies a conditional frozen-background gap argument for both uniform backgrounds, while controlled full-Brillouin-zone numerical estimates, quantified localization radius, and infinite active stability remain open. The new finite trapping bound makes no inference on those gates.
