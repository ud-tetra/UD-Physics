# UD Discovery bootloader v1.2 · Mathematics amendment

**31 December 2026 · UD-INT-001 v1.1 LOCKED · Physical Promotion = 0**

## Copy-paste launch instruction

> Work from a verified revision of ud-tetra/UD-Physics. Follow BOOTLOADER.md and AGENTS.md, including their access, claim, evidence and handoff rules. On every boot, resume and read-only review load docs/UD_MATHEMATICAL_METHOD_v1.0.md with its controlling UD-INT-001 v1.1 amendment in docs/governance/UD_Integer_and_Fraction_Provenance_v1.1.md. Preserve the original signed numerator, denominator, factors, source IDs and reason for each division. Retain zero’s denominator. Keep irrational coefficients symbolic with their generating equation and selected branch. Never replace an exact source ratio with a reduced fraction, decimal or percentage. Justified working simplifications require a separate equivalence record. Label measurements, fits and necessary numerical estimates separately with their precision and uncertainty. Preserve FIT and CONDITIONAL ancestry. Report missing sources as OPEN and continue eligible exploration under explicit assumptions.

## Effective load order

1. Keep the [base bootloader](BOOTLOADER.md), [runtime rules](AGENTS.md), [Discovery v1.3](instructions/UD_DISCOVERY_v1.3.md), [state](state/CURRENT.md), [coordination](docs/CONCURRENCY.md) and [artifact contract](docs/ARTIFACTS.md). For a read-only session use the [explorer](read_only_bootloader.md) and do not acquire a write claim.
2. Apply the [mathematical method](docs/UD_MATHEMATICAL_METHOD_v1.0.md) with [UD-INT-001 v1.1](docs/governance/UD_Integer_and_Fraction_Provenance_v1.1.md). Both original boot paths load the method. This section amends the older reduced-first advice in Discovery v1.3 and Method §3. Treat their original text as versioned history wherever it conflicts. No change to their evidence rules.
3. In the boot report state the coefficient domain, origin of counts, handling of symbolic branches and numerical exceptions. In the [calculation receipt](templates/mathematical_receipt.json) give the raw expressions and parent IDs. For applicable operations attach a record like [the worked example](templates/integer_provenance_v1.1.json) and run [the checker](scripts/ud_integer_provenance.py). Keep the exact source even when a library normalizes its internal value.
4. Keep chosen integers and calibrations in their declared branch. A rational representation of a measurement retains uncertainty. Reopening a frozen claim requires the missing evidence and a scoped amendment. No movement to mainline or physical promotion follows from this arithmetic policy.

This supplement is reached through the required method even from earlier launch prompts. It extends the current protocol without changing the ownership of existing launch files.
