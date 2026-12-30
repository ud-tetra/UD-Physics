# SPH finite-torus certificate rebuild v0.1

**PASS_SCOPED, conditional on the SPH action and arithmetic envelope. Physical Promotion = 0.**

This development package reconstructs Priority 99 for a fresh rational center on the periodic Kuhn $4^3$ torus. It contains the frozen center, dyadic resistance values, all compact response and factor witnesses, and a solver-free witness replay. The two original v0.34 ZIPs were unavailable. Their filenames and SHA-256 identities are distinct from this reconstruction. The nonlinear trajectory archive, infinite-volume claims and composite channels are outside the package.

## Source and inputs

- Baseline [SPH v0.34 §§1–4](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_FULL_TORUS_ENCLOSURE_v0.34.md) at verified draft PR #493 head `1069e20238963ff2f54f7f3dfe1f982a304a562d`.
- Input `SPH_v033c_replay_bundle.zip`, SHA-256 `ee2f549b40176e64386039fa09c129b364cf512de410dbbc7bc3831b360e36fe`. The included momentum and periodic graph builders and the original uniform inputs come from this bundle.
- Input `SPH_regenerated_q0_Schur_witnesses.npz`, SHA-256 `f694f1dff5a329ea986a46ac82c077359ea7089cdc8f4daa606453c7a22bede5`. Only the numerical phase and matter state seed the new exact center. The new response columns are computed from the reconstructed operators.
- Boot status: read-only GitHub sources, local development outside the repository, unclaimed. No shared repository writes, registry promotion, or repository-wide validation. The source lower bound and numerical values were known before reconstruction. The action uses the same $a=1$ and $\kappa=1/100$, with no fit or physical unit map.

The exact matter vector is $v/\sqrt{v^*v}$, with Gaussian-integer $v$. Each exact link phase is a signed stereographic rational unit phase. The finite configuration in the source chart is the real product of the projective matter tangent and the link cycle space, in Euclidean orthonormal coordinates. Bloch phases are fourth roots of unity. There are 43,264 relative matter coordinates in each momentum block, 49 loop directions at zero momentum and 48 at nonzero momentum. The Schur complement acts on these loop directions. For pairs of conjugate momenta the real link Hessian uses the source exchange-conjugation identity, yielding $S=M-2W^*D^{-1}W$. Here $D$ is the configuration matter denominator and $W$ the matter–link cross block in the conventions of v0.34 §3.

## Replay

Use Python 3.12, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14 and threadpoolctl 3.6. Verify the internal digest list before replay. Run in the extracted directory.

```sh
sha256sum -c SHA256SUMS
python verify_sph_v034_incidence.py
python rebuild_exact_center.py --saved
python rebuild_schur.py --saved
python verify_certificate_budget.py
```

The exact-center check regenerates the graph dyadic kernel and typed JSON receipt. It tests one-body inertia at conservative rounded shifts selected with an eigensolver. Exact Gaussian-integer pivot signs independently justify the shifts. The saved Schur replay reads compressed integer response columns and a saved factor for each representative. It does not call CG, a matter eigensolver, or a factorizer. Omit `--saved` to construct new witnesses in a disposable copy. Fresh center construction additionally needs the original numerical seed NPZ identified above. Saved replay is self-contained. Constructor use of CG or numerical spectral estimates supplies candidate witnesses only. Keep the distributed files intact if using their digests for comparison.

## Checks and proof dependencies

1. Exact incidence enumeration verifies $C(q)B(q)=0$ and the positive incidence singular-value bound $1/33$ across 64 blocks. The exact-center check verifies 64 Gaussian-integer inverse products, including the projected inverse at zero momentum. The rounding path uses fourth-root Fourier sums on the integer dyadic graph matrices, followed by one rounding of $R_{\rm eff}/2$ to denominator $2^{52}$.
2. Direct Gaussian-integer action on $v$ verifies the dyadic Rayleigh residual. Exact rational matter and diamond derivatives verify the link gradient. The source entrywise bound gives $\|K-K_{52}\|\le 30/2^{52}$. The exact matter residual is at most the dyadic residual plus twice this operator error. Exact one-body inertia at two shifts per frequency, free-pair tensor spectra, and $R_{\rm eff}\ge0$ give the recorded matter lower bounds. The uniform second gap exceeds $41/100$ relative to the exact center Rayleigh value. The residual bound then limits the angle to the true ground state. With the source norm bound on $K$, the tangent denominator exceeds $2/5$ at zero and $3/25$ at every nonzero momentum.
3. For each dyadic trial loop basis $T$, exact integer products verify $\|B^*T\|_F<10^{-11}$ and $\|T^*T-I\|_F<10^{-11}$. Projecting to the exact loop space changes the Gram matrix by at most $(33\times10^{-11})^2$ beyond the original Gram defect. Use the §3 IEEE binary64 rounding premises for the operator builds, namely $\|W_e-W_f\|_F,\|M_e-M_f\|_F<10^{-8}$ and $\|D_eX-\mathrm{fl}(D_fX)\|_F<10^{-8}\|X\|_F$. Here the subscript $e$ uses the exact projected loop basis. The construction uses exact fourth roots, the prescribed dyadic phase and potential scales, direct algebraic normalization from the exact integer norm, exact rational magnetic cosines rounded once, and the §3 padded uniform denominator. The budget checker verifies the scalar consequences of the operator-error bounds imported from §3.
4. For exact $E=W-DX$, the compact identity is $W^*D^{-1}W=W^*X+X^*W-X^*DX+E^*D^{-1}E$. Since $D\succeq(3/25)I$, the last term is PSD with norm bounded by $\|E\|_F^2/(3/25)$. Inflated floating residual and factor checks are followed by the exact rational budget. The projected basis metric then certifies $S\succ(149/50000)I$ in orthonormal loop coordinates, with $\|D^{-1}W\|<51/100$. Completion of the square supplies the center configuration-Hessian lower bound $149/114005$. Source §4 and the enclosure addendum give the conditional local-stability implication for this rebuilt center. Numerical dynamics at larger amplitudes remain a separate evaluation.

## Replay results

- All 36 saved representatives matched the construction receipts, covering 64 frequencies.
- Response payloads use 36 int16 blocks and 0 int32 blocks.
- Maximum inflated compact response residual: `0.0006662685987331305`.
- Maximum inflated shifted factor residual: `5.96457883610855e-17`.
- Maximum Gaussian-integer trial basis residual: `4.992036812794338e-13`.
- Maximum Gaussian-integer trial basis Gram defect: `4.046481960625916e-13`.
- Saved exact-center replay regenerated the exact-center ledger and dyadic resistance array byte for byte.
- The exact scalar budget gives an orthonormal Schur floor greater than `149/50000` under the stated operator-error bounds.
