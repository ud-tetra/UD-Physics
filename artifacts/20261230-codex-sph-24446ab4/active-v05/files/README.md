# SPH v0.5 · Constrained evolution, audit and quantitative bounds

[Full proof](SPH_Constrained_Dynamics_v0.5.md) · [Evidence ledger](ledger.json) · [Calculation receipt](mathematical_receipt.json)

Development mathematics. Physical promotion = 0. The proof distinguishes stability of a set from a fixed trajectory, a distance in graph hops from physical length, and a breakup energy floor from an actual measured gap. Section 4 corrects a provisional bound; only the amended numbers in §§5–7 are supported.

Use a clean directory, with assertions enabled. Tested using CPython 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. No archive download or credential is needed. Verify the files before running the replay:

```sh
sha256sum -c SHA256SUMS
python -B independent.py > new-trial.json
diff -u independent.json new-trial.json
python -B bounds.py > new-bounds.json
diff -u bounds.json new-bounds.json
python -B flow_check.py
python -B incidence_check.py
```

The first script builds the graph and witness from scratch and checks the rational answers against four entries in parent-rationals.json. The original result.json from [v0.4](https://github.com/ud-tetra/UD-Physics/blob/af34a5a458072d862bf7832a227e057177066daf/artifacts/20261230-codex-sph-24446ab4/active-v04/files/result.json) has SHA-256 d45205aecd5216374bd3964e0e780b2c5e188e7a74dd043ed21f5e8fa188d77f. No parent code is imported. The longer solve runs the same current proposal for 700 iterations with exact divergence cleanup. It is not an evolution time.

The bounds script uses only the standard library and checks the supplied independent.json. The exact fractions determine acceptance. Rerunning the last two tests may vary slightly in floating point. Their saved outputs are flow_check.json and incidence_check.json. They test the finite equations and local inequalities, not the full infinite-volume proof. No outside replication is claimed.

For independent review, check the inequalities for the two test potentials in §4, the threshold split in §§5–6, and the gauge comparison and path metric in §§8–9. The optional tighter size bound needs the separately cited reciprocal estimate.
