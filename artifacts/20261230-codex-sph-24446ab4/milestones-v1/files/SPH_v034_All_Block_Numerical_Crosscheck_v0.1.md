# SPH v0.34 all-block numerical cross-check v0.1

2026-12-14. **NUMERICAL / OPEN. Physical Promotion = 0.**

The two uploaded files enable an independent numerical reconstruction of the finite-torus Schur blocks at the regenerated uniform center. The `v0.33c` builder regenerates all momentum operators and solves every response column from scratch. The uploaded zero-mode witness supplies the uniform center phases, normalized matter state, and energy shift. The run uses the builder's original numerical precision and tolerances. It does not reconstruct the pinned v0.34 rational center, compact response arrays or interval/error envelopes.

Baseline: [SPH v0.34 §§3–4](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_FULL_TORUS_ENCLOSURE_v0.34.md#3-all-block-schur-certificate). The comparison is on the candidate finite torus at a=1 and kappa=1/100.

## Inputs and reproduction

| Upload | SHA-256 |
|---|---|
| `SPH_v033c_replay_bundle.zip` | `ee2f549b40176e64386039fa09c129b364cf512de410dbbc7bc3831b360e36fe` |
| `SPH_regenerated_q0_Schur_witnesses.npz` | `f694f1dff5a329ea986a46ac82c077359ea7089cdc8f4daa606453c7a22bede5` |

Both outer digests matched. All 128 entries in the v0.33c internal manifest matched. In a scratch directory, extract `momentum_v033.py`, `periodic_v031.py`, `uniform_torus_v032.npz`, `uniform_torus_v032.json`, and `uniform_schur_v032.json` from the v0.33c ZIP. Place the uploaded NPZ and `replay_sph_regenerated_all_blocks.py` beside them. Run `python replay_sph_regenerated_all_blocks.py`. The run writes the summary ledger and individual block NPZ files. Reference runtime is Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, and threadpoolctl 3.6.0.

The original Priority 99 gate requires `SPH_v034_Schur_witnesses.zip` and `SPH_v034_replay_bundle.zip` to check the source rational-center Schur floor `149/50000` under the v0.34 arithmetic model.

## Results and checks

All 36 representatives completed with positive numerical Schur minima, covering 64 momentum blocks through conjugacy. The lowest value was 0.003094446720004937 at zero momentum. The lowest nonuniform value was 0.006682140829030563, with six representatives within 10^-10 of it. The maximum response column residual was 1.8136054998852292e-10. Re-evaluating each stored Hermitian matrix with NumPy gave identical reported spectra on this runtime. Factoring each stored matrix minus 0.003 I yielded a maximum Frobenius reconstruction residual of 5.804027253355434e-17. To repeat the last check use `shift = S - 0.003*np.eye(S.shape[0]); L = np.linalg.cholesky(shift)` and evaluate `np.linalg.norm(shift - L@L.conj().T)` on the S matrix in each generated witness. The maximum change of a representative minimum relative to the archived v0.33c run at its earlier center was 7.684422985085315e-10.

A separate replay using the uploaded zero-mode response arrays reproduced the 49-column Frobenius residual of 1.4553995871068782e-13. The all-block sweep recomputes the zero-mode response as well, using the older builder's looser solve tolerance.
