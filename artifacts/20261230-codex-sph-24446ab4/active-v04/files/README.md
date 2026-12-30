# SPH active localization · v0.4

[Read the proof](SPH_Active_Localization_v0.4.md) · [Claims and dependencies](ledger.json) · [Calculation receipt](mathematical_receipt.json) · [Exact outputs](result.json)

This is a static development result in a specified infinite-volume field class. The variational witness uses only the declared graph. The optional second check uses v0.2 §5. The localization, separation and Hessian arguments are mathematical proofs for review, not consequences of a successful software test. Physical promotion = 0.

In a clean directory with CPython 3.12 (standard library only):

```sh
sha256sum -c SHA256SUMS
python -B witness.py > replay.json
diff -u result.json replay.json
```

Expect an empty diff. Rational comparisons decide acceptance. Fractions are strings; the approximate fields are rounded for display. Run without -O. The final witness checks the divergence vector separately for every source. It requires no finite-torus witness files.

Optional exploratory search: copy explore.py to a **new scratch directory** (it writes trial arrays). With NumPy 2.3.5 and SciPy 1.17.0, run each once:

```sh
python explore.py 3 1 0
python explore.py 4 2 0
python explore.py 5 4 0
```

These floating search results need not be bit-identical across platforms. search.json and search-vectors.zip preserve the original 15 proposals. They do not feed the exact replay. See §9 for the known targets and failed shorter iteration. The two archive submissions and the public reading copy are copies of one analysis, not independent replications.
