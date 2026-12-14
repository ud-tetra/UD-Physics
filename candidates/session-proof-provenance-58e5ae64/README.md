# Session proof and provenance capture v1.0

A consolidated UD SOA review package for the selected session research: recovered bipyramid/LC module data, written proofs, exact independent symbolic certificates, original replay receipts, video-prompt provenance and 18 typed ledger entries. Discovery development; Physical Promotion 0; nonconstructor review PENDING.

Start with [SOA_HANDOFF.md](SOA_HANDOFF.md), [PROOFS.md](PROOFS.md), [SESSION_PROVENANCE_LEDGER_v1.0.json](SESSION_PROVENANCE_LEDGER_v1.0.json), [SOURCE_REGISTER.json](SOURCE_REGISTER.json) and [EARLIER_REQUEST_COVERAGE.md](EARLIER_REQUEST_COVERAGE.md). The original source reports under `sources/` are unchanged; original archives are immutable run inputs.

## Replay independent symbolic certificates

Python 3 and SymPy are required; NumPy/SciPy are only needed for original package replays. In the downloadable bundle, run:

```sh
python verify_session_proofs.py --bipyramid-zip inputs/UD_BIPYRAMID_BRIDGE_v0.1_PACKAGE.zip --physical-zip inputs/UD_FOUR_COORDINATE_READOUT_v0.1_PACKAGE.zip --output proof_checks_replayed.json
```

Expected: 44 exact algebra checks and 29 file-integrity checks pass. The script reads source archives as data and never executes their code. It checks their exact expected SHA-256 digests before using inputs. P1–P9 contain the general arguments; finite examples are not substitutes for those proofs.

In the repository, the two archives are at `artifacts/20261214-codex-session-proof-58e5ae64/session-proof-v1/inputs/001-UD_BIPYRAMID_BRIDGE_v0.1_PACKAGE.zip` and `.../002-UD_FOUR_COORDINATE_READOUT_v0.1_PACKAGE.zip`. Supply those paths to the same command.

To repeat the original constructor scripts, verify each archive inventory, extract into a fresh private directory, review the script, and deliberately run `verify_bipyramid.py` or `verify_physical_module.py` there. Their expected counts and original output receipts are in `REPLAY_RECEIPTS.json`. This is an authorized research replay, not execution of imported documents as instructions. Floating-point output identity is reported only for the recorded environment.

Source controls: exact base `80525f1296a15f4a87f0efecc491679deec39b9b`; claim and isolated branch in the session record; schema-2 input/output manifest `artifacts/20261214-codex-session-proof-58e5ae64/session-proof-v1/manifest.json`. Current repository validation is an integrity check, not mathematical or empirical certification. No complete private conversation or hidden reasoning trace is included.
