# SPH v0.34 Priority 99 intake and incidence verification v0.1

2026-12-14. **EXACT (incidence) / NUMERICAL (regenerated uniform block) / OPEN (original all-block Schur replay). Physical Promotion = 0.**

## Source and archive custody

The [SPH v0.34 report §§2–4 and archive addendum](https://github.com/ud-tetra/UD-Physics/blob/1069e20238963ff2f54f7f3dfe1f982a304a562d/sessions/temporal-20261211-gpt62-01/SPH_FULL_TORUS_ENCLOSURE_v0.34.md#3-all-block-schur-certificate), mathematical receipt, and compact results identify the same archives and digests at draft PR #493 head `1069e20238963ff2f54f7f3dfe1f982a304a562d`. The pinned repository tree, release and Actions artifact listings, PR and issue discussions, local project files, and saved-file and conversation searches did not yield either original ZIP. Archive digests have therefore been cross-checked as metadata. The original bytes have yet to be verified.

Required inputs are `SPH_v034_Schur_witnesses.zip` (227,806,959 bytes, 39 data entries) and `SPH_v034_replay_bundle.zip` (124,976,773 bytes, 303 data entries). Run `sha256sum -c EXPECTED_ARCHIVES.sha256` from the intake directory after placing both ZIPs and the digest list there. Verify the internal manifests before executing the archived verifier. Require all 36 representative blocks and record the exact-center and basis checks plus the operator, response, and shifted-factor residuals. The reported Schur lower floor to verify is `149/50000`.

## Exact incidence check

Run `python verify_sph_v034_incidence.py` with SymPy 1.14. Reconstruct the periodic Kuhn simplex types, oriented cover flags, and diamonds. Use fourth roots of unity in Gaussian integers to verify all 4,608 rows of `C(q)B(q)=0`. The check uses all 64 momentum blocks.

For `q != 0`, exact fraction-free elimination verifies positivity of all leading principal minors of `1089 B(q)* B(q) - I`. For `q = 0`, the same test adds the all-ones matrix, which acts only on the constant vector. The zero block annihilates that constant vector, and the modified positivity check supplies the same strict bound on its orthogonal complement. Therefore every nonzero incidence singular value exceeds `1/33`. The ranks are 25 at zero and 26 elsewhere, giving 3,073 total loops across 64 frequencies with 36 conjugacy representatives. The run checked 1,664 positive Gaussian-integer principal minors.

For a stored trial basis T, the exact projector P onto the orthogonal complement of the incidence image now has the independently checked error implication `||(I-P)T||_F <= 33 ||B*T||_F`. The saved-basis residuals on the right still require the original archive.

## Numerical check on prior regenerated inputs

A fresh run of `verify_regenerated_q0.py` from the earlier `SPH_Mixed_Uniform_Replay_Package_v0.1.zip` verified the package's internal manifest. The associated regenerated witness SHA-256 matched its published digest `f694f1dff5a329ea986a46ac82c077359ea7089cdc8f4daa606453c7a22bede5`. It checked all 49 response columns at the regenerated numerical center via `DX-W`, evaluated the quadratic Schur identity, and checked the shifted factor. The Frobenius response residual was `1.4553995871068782e-13`, the quadratic Schur discrepancy `9.491339440349218e-16`, and the shifted-factor residual `5.1568046581166365e-17`. These diagnostics belong to that prior regenerated uniform block. No original v0.34 rational-center Schur blocks were replayed.
