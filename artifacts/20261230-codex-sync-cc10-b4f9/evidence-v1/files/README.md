# December evidence audit v1.0

[Proof and extensions](UD_CC10_Branch_Audit_v1.0.md) · [SPH and repository audit](Archive.md) · [Claim decisions](ledger.json) · [Mathematical receipt](mathematical_receipt.json) · [Source identity](source_pins.json) · [Complete UD #623 list](UD_623_files.csv)

The full replays use the original public software. The postcheck and edge-derivative code here are new, but reuse source inputs. No external reviewer, fresh measurement, model calibration or registry change is implied. All commands below use assertions. Executed with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and threadpoolctl 3.6.0. Physical Promotion = 0.

## Fast replay

In this folder, first run:

```sh
sha256sum -c SHA256SUMS
python3 -B check_audit.py
```

Compare the second output to results.json. The small inputs contact.json, junction.json and check.json are exact extracts from the approved-for-publication CC10 ZIP. The postcheck uses their tables; it does not rederive the event isolation from them. For the new chain-space calculation, use the full replay below. The proofs of the dimension lower bound and finite-Markov obstruction are analytical.

## Source replays

1. Get [CC09](https://github.com/ud-tetra/UD/blob/40e41a51392cd522fc0364a2e672610aa60e24c8/captures/2026-12-30T155527Z-codex-24446ab4-f33b-4f4e-ab1e-dc20af764b58/UD_Cosmological_Closure_v0.9.zip) and [CC10](https://github.com/ud-tetra/UD/blob/40e41a51392cd522fc0364a2e672610aa60e24c8/captures/2026-12-30T155527Z-codex-24446ab4-f33b-4f4e-ab1e-dc20af764b58/UD_Cosmological_Closure_v0.10.zip) from the pinned GitHub capture. Use the stated hashes from source_pins.json, not an independently repacked edition. Extract to separate clean directories. In **each** version directory run `python3 -B replay.py --full`. Compare cc09.log and cc10.log. The v0.9 numerical cross-check depends on the platform.
2. From this audit directory run `python3 -B jet_probe.py /path/to/UD_Cosmological_Closure_v0.10` and compare stdout with jets.json. The path is the extracted directory containing model.py. No code from a ZIP is needed for the fast replay.
3. For SPH, follow [transport 1.1](https://github.com/ud-tetra/UD-Physics/blob/8c02c65d516c736905d3219737418188b7f95ad5/artifacts/20261230-codex-sph-24446ab4/witness-transport-v11/files/README.md). The 36 .npz files are external inputs; see witness-index.json. Place them in the extracted kit's witnesses/ directory. In that kit, run the following in a disposable copy:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_sph_v034_incidence.py
python3 -B rebuild_exact_center.py --saved
python3 -B rebuild_schur.py --saved
python3 -B verify_certificate_budget.py
sha256sum -c SHA256SUMS
```

The local copies matched the pinned index and [UD digests](https://github.com/ud-tetra/UD/blob/40e41a51392cd522fc0364a2e672610aa60e24c8/captures/2026-12-30T162758Z-codex-251850e4-f928-4003-9b46-84bb17a12906/SHA256SUMS). Compare the logs and sph_rebuilt_saved_replay.json; arithmetic premises and floating-point variation are separate from SHA-256. The original v0.34 Schur ZIP is not an input. See Archive.md for distinctions between the original, the reconstruction and the frozen infinite graph.

Inventory CSVs list paths changed relative to the PR base, not every file in the repository. Each row links to its reviewed head. Draft records may change after this snapshot.
