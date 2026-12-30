# Two research notes · 30 December 2026

**Development / Physical Promotion = 0.** Read [Open triangle v0.1](UD_Open_Triangle_Cone_v0.1.md) and open [fold.html](fold.html) in a browser for the interactive figure. [Cosmological Closure v0.11](UD_Cosmological_Closure_v0.11.md) is a separate addendum. The cone model does not provide CC11's clock or sign rule. The author's sketch motivated the mathematical diagram. Its photo is not distributed.

- [15 scoped claims](ledger.json) · [mathematical receipt](mathematical_receipt.json) · [protocol](protocol.md) · [machine results](results.json).
- Source: [Cosmological Closure v0.10 archive](https://github.com/ud-tetra/UD/blob/40e41a51392cd522fc0364a2e672610aa60e24c8/captures/2026-12-30T155527Z-codex-24446ab4-f33b-4f4e-ab1e-dc20af764b58/UD_Cosmological_Closure_v0.10.zip) at UD 40e41a51392cd522fc0364a2e672610aa60e24c8. [Same parent ZIP on the portal](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/releases/ud-research-20261230/UD_Cosmological_Closure_v0.10.zip). SHA-256 b0a3bdd399c96a88247a4822d1540376e24412ff60ee021168d4a4490fb0afe5. Unpack this separately. The replay checks its own pinned parent manifest and 46 listed files before imports.
- Use Python 3.11+ with the parent's requirements (NumPy 2.3.5 and SciPy 1.17.0 in this run). No third-party dependency for check_cone.py. From this directory:

```sh
sha256sum -c SHA256SUMS
python3 -I check_cone.py
env OPENBLAS_NUM_THREADS=1 python3 -I replay_cc11.py /path/to/UD_Cosmological_Closure_v0.10 > /tmp/replayed-cc11.json
```

Compare results.json with the new JSON. No source directory need be writable. Fractions are strings; contacts, flags, challenge and family are exact. Family coefficients run constant, linear, quadratic. Class order in rule names is class 1 / class 2. Pair order is D,F,G. In flags the four bits indicate nonzero rows for E,Q,V,H. Results use the sign of the reverse derivative in interface.py. Replay invokes race.run for the original 432 tests and independently builds oriented incidence for the new scores. In the challenge, ineligible laws are absent; a skipped zero-amplitude trial is identified explicitly.

Floating errors and pulse counts may vary with platform. Require endpoint and stock errors below 1e-9; Monte Carlo counts are illustrative, sharing one set of normalized directions (radial factors cancel). The analytic claims do not use the sample. The first draft of the angular computation failed normalization; the corrected solid-angle denominator in §4 passes normalization for all 16 laws. The finite-window bound uses rational comparisons. No independent external review is asserted. See the proof, not the rendering, for coordinate conventions.

The two manuscripts are versioned additions: no supersession, no alteration of earlier papers or frozen claims. GitHub and the research site carry the same source files. The release ZIP includes this directory, not the separate parent.
