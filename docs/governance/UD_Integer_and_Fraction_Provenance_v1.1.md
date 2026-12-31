# Preserve the integers behind a result

**UD-INT-001 v1.1 · LOCKED by project directive · 31 December 2026**

Applies to Unified Dynamics and UD-Physics. Physical Promotion = 0. This governs how a result is derived, stored, compared and communicated. It changes no frozen theorem or measurement.

> Give the original expression first. Keep what was counted, what it was compared with and why. An equal value can answer a different question.

## 1. Authority and scope

This version amends [UD-INT-001 v1.0 §§1–5](https://github.com/ud-tetra/UD/blob/967e6d66989dd5d8c36e8844c2a5b84fc14b0164/docs/governance/UD_Integer_and_Fraction_Provenance_v1.0.md). Keep the three source questions, integer origins, admission, realization and history rules. **Replace the mandatory reduction in §2 and discretionary approximate display in §3.** The original signed numerator and denominator, with their separate factor histories, are authoritative. A reduced form is never a required record. Reporting convenience alone does not justify reduction or decimalization.

In UD-Physics this controls conflicting advice on reduced fractions in [Discovery v1.3, UD Mathematical Analysis](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/instructions/UD_DISCOVERY_v1.3.md) and [Mathematical Method v1.0 §§3, 7–8](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/docs/UD_MATHEMATICAL_METHOD_v1.0.md). Discovery may still explore fits, external inputs and hypothetical models. Their origins travel with every use. For the computational mission see [UD-MISSION-002 v0.2](https://github.com/ud-tetra/UD/blob/967e6d66989dd5d8c36e8844c2a5b84fc14b0164/docs/governance/UD-MISSION-002-v0.2-computational-modeling-first.md).

Apply on first use and reuse, from inputs through intermediate operations to the final claim, code, ledger, manuscript, chart and public explanation. A later reference may use a stable object ID pointing to the same versioned record. A change of meaning, normalization or observation model requires a new record.

## 2. What must survive

1. **Name the object.** Record ID, type, version and source section, carrier, domain, observable, units, orientation, metric, reference scale and assumptions as relevant. Identify each primitive as counted, derived, assumed, protocol, fitted, numerical or measured.
2. **Show the source expression before evaluation.** Identify each factor, multiplicity, constraint, exclusion, sign and operation. Show why the divisor applies and prove it is nonzero on the claimed domain. State the weighting, conservation law or generating equation. Numerical agreement never supplies a missing rule.
3. **Keep the exact pair.** Store signed integers before reducing, even for zero, a negative denominator, equal operands or an integer-valued quotient. Give both the construction and its evaluated raw pair when feasible. Distinguish zero by cancellation, zero observed among a nonempty population, no observation and an undefined quotient. An empty denominator is not a measured zero.
4. **Propagate provenance.** Preserve input IDs, operand order and intermediate expressions. Record the operation that leads from each pair to the next. A reference to a stored expression graph is sufficient for a large derivation. Retain factors canceled by algebra or by a library. Do not multiply by an arbitrary common factor to reconstruct lost counts.
5. **Separate value from identity.** Equality of rational values, common prime factors, equal dimensions or equal rounded displays do not establish the same object, mechanism or evidence. State what is being compared. A fit written in integers is still a fit.

Native integer claims require the source geometry or admissible dynamics that supplies each count and selects it for this role. The rule does not make every state integer-valued. Record the actual coefficient domain.

## 3. Calculation rules

For integer pairs (a,b) and (c,d) with b and d nonzero, keep the indicated operations as expressions and preserve the resulting signed entries.

| Operation | Trace to keep |
|---|---|
| Product | (a·c, b·d) |
| Quotient | (a·d, b·c), requiring c nonzero |
| Sum or difference | (a·d ± c·b, b·d) for general algebra. For a common, identified whole, add or subtract the contributions over that original whole. |
| Pooled count | (a+c, b+d) only for compatible disjoint populations. For overlap derive and record the inclusion and exclusion terms first. |
| Equality | Test a·d = c·b, preserving both pairs. For order account for the sign of b·d. |
| Whole events | For M indivisible units, require b to divide M·a exactly. Retain quotient and remainder or a justified batch rule. Check nonnegativity, conservation and recipient eligibility separately. |
| Modular division | Use an inverse only for a unit modulo the declared modulus. Otherwise retain the congruence, its solution set and hypotheses. |
| Matrices and averages | Preserve basis, operator, weights, raw totals, normalization and equation. Track changes of scale in solves, eigenvectors and determinants. State singular cases and null directions. |

A product denominator created by algebra is a computational denominator. It establishes no new population. For example, adding two distinct contributions from one set of six keeps (1+1)/6. A transfer that sums to an exact accounting share still needs an event rule.

**Limited working exception.** Prefer cross-products, integer remainders, explicit factorizations and symbolic expressions. Use cancellation, a coprime form or a normalized library value only for a stated mathematical or computational need such as a primitive period proof, exact solver canonicalization or controlling intermediate growth. Save the raw parents first. Record the purpose, sign, common factor or transformation, domain restrictions and exact equivalence check. Keep the working form separate. Never substitute it for the source expression. For a symbolic cancellation retain excluded zeros, including removable singularities. For prime valuations retain both original factorizations and the subtraction of exponents.

## 4. Irrational, symbolic and numerical quantities

**EXACT.** Keep roots, powers, π, symbolic parameters, operators and unevaluated functions in their source form. For an implicit algebraic coefficient retain the generating matrix or equation, the integer polynomial and enough branch data to identify the root uniquely. Record sign, domain, multiplicity, real isolating interval or complex branch convention as applicable. Preserve the difference between an eigenvalue and its square root. Never force an irrational or an unknown value into a rational pair.

**NUMERICAL / EMPIRICAL.** No decimal, percentage, rounded ratio or decimal surrogate for an exact coefficient in the primary result. Exact percentages can also conceal the original whole. Use original counts and exact forms on axes, labels and tooltips where possible. Rendering coordinates can use floating point without becoming evidence.

When an instrument, external source, solver, uncertainty calculation or precision-limited interface genuinely requires decimals, retain the original reading or input string, units, precision, calibration and uncertainty where applicable. Keep a separately labeled numerical record with its purpose, exact parent if available, method, precision, error bound or uncertainty, conditioning and convergence evidence where relevant. State unknown errors as OPEN. For decisions near a threshold, compare exactly or enclose the result with justified bounds. If the interval straddles the threshold, withhold the decision. A finite decimal can be stored losslessly without establishing exact physical knowledge. Never infer source counts or an exact identity from digits.

## 5. Worked records and corrections to presentation

### A. The population matters

**EXACT counting under the declared construction.** Four vertices give 4! frames and three opposite-edge pairs supply three binary labels. Designate one reference label. Selecting the remaining labels in every frame gives

$$
\frac{4!\,(2^3-1)}{4!\,2^3}=\frac{168}{192}.
$$

Selecting the same labels in a single specified frame gives $(2^3-1)/(4!\,2^3)=7/192$. The latter also differs in provenance from historical ledger C01. A statement about the frequency of observing either set needs a sampling law. See [ledger v0.39, P01–06 and C01](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/sources/imports/2026-10-22/UD_COEFFICIENT_PROVENANCE_LEDGER_v0.39.md) and Mathematical Method v1.0 §7.

### B. Three origins of an equal bound

**EXACT conditional.** The receiver's weight, squared response coefficient, donor's weight and maximum squared cosine difference have distinct roles. The sign extremes are +1 and −1. Keep the two directions of [Observer Clocks v0.6 §5.2](https://github.com/ud-tetra/UD/blob/7f4d8e457cc1782d02aff3c8e7f188b7ffe12567/captures/20261231T173208Z-codex-clocks06-20cc33b4-d464-4b64-9967-943daea6e911/UD_Clock_Selection_Distance_and_Transfer_v0.6.md) separate.

| Record | Expression | Raw pair |
|---|---|---|
| A launches, B receives, ideal circuit | 2·3²·(1−(−1))² / (3·(3+2)²) | 72/75 |
| B launches, A receives, ideal circuit | 3·2²·(1−(−1))² / (2·(3+2)²) | 48/50 |
| Receiving projection, fixed extended model | 2·3²·(1−(−1))² / (3·(3+2)²) | 72/75 |

In the first two rows 3 and 2 are capacitor weights. In the last row they are squared lengths of the donor and receiver patterns. The squared difference is bounded by (1−(−1))² in each calculation. Equality of the two directional bounds follows from 72·50 = 48·75. Even identical pairs can describe different observables. The detuned circuit can reach its bound. The fixed symmetric extension approaches its bound without attaining it in finite time. See [Observer Clocks v0.7 §§4.2–4.4](https://github.com/ud-tetra/UD/blob/daac744048b85e410464d9a54934781f1208e703/captures/20261231T181309Z-codex-clocks07-e0c315c9-8e6f-4d30-99c2-0da2db40c702/UD_One_Record_Geometry_and_Return_Paths_v0.7.md). Both references are pinned development records. Earlier reductions and percentage displays are historical arithmetic. Carry the expressions above into new uses. This amendment changes no dynamics.

### C. Retain the equation behind a root

**DERIVED on the four-cell path.** In the unit top equation of v0.7 §§2.1, 2.4 the squared-frequency operator is four times the identity minus path adjacency. On a reflection-even vector (a,b,b,a) it acts by (4a−b,−a+3b) in the two free coordinates. The last diagonal entry is 4−1 because the middle cell has a mirror neighbor of equal amplitude. Trace T = 4+(4−1), determinant D = 4·(4−1)−(−1)·(−1). Thus

$$
p(x)=x^2-Tx+D=x^2-7x+11,\qquad
\lambda_- = \frac{T-\sqrt{T^2-4D}}{2},\qquad \omega=+\sqrt{\lambda_-}.
$$

The 2 and 4 in the root formula come from completing the square. The smaller root lies strictly between 2 and 3 since p changes sign and decreases there. It has a positive eigenvector because b=(4−λ₋)a for a positive. It is the ground mode by v0.7 §2.1. The positive square root gives the angular frequency in the model parameter. A rounded sample estimate is a separate diagnostic.

## 6. Enforcement and reuse

**AUTO_LOCK** the reporting rule by directive. Lock a mathematical consequence only after its own scoped proof or reproducible verification. **AUTO_FREEZE** unsupported native interpretations and any use that depends on missing factors, lost counts, ambiguous branches or an unexplained normalization. Record the affected ID and dependents, reason and reopening evidence. Recover original sources, replay the operation and issue a versioned amendment. If only an old simplified value survives, retain it as historical with provenance OPEN. Do not invent a numerator, population or missing experiment.

Preserve all frozen files, negative results, calibration histories and classifications. The quoted earlier versions remain available for comparison. This is a prospective rule with an audit on reuse, plus the targeted records in §5. It is not a certification of the entire archive. The [CRL-2 proposal v1.0 §§2, 4–5](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/sources/imports/2026-10-22/UD_GOVERNANCE_CRL2_SUBDIVISION_v1.0.md) remains a proposal. No promotion, empirical inference or source selection follows from adopting a reporting rule.

## 7. Reproduction

From either repository root run

```sh
python3 scripts/ud_integer_provenance.py templates/integer_provenance_v1.1.json
python3 -m unittest discover -s tests -p 'test_ud_integer_provenance.py' -v
```

The JSON example is a reusable ledger for exact integer operations and simple real quadratic roots. Signed integers are strings to preserve large inputs across runtimes. Operand IDs carry the expression history. Every step must state its source, meaning, choice of operation and raw result. A separate calculation receipt supplies other evidence, metric and domain details. The checker rejects missing references, zero divisors, altered pairs and invalid quadratic branch intervals. Its arithmetic checks do not authenticate the source, prove the supplied interpretation, review free prose or police unrelated files. For other symbolic operations record their source and verify them with an appropriate exact method.
