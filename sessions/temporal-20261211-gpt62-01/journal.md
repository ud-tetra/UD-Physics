# Temporal continuity gate v0.1 — scoped exact result

Issue #492; companion UD #620. Physical Promotion = 0. Base 80525f1296a15f4a87f0efecc491679deec39b9b. Connector-write runtime GPT-6.2; isolated task temporal-continuity-gate, claim 9c04f72279025b1b87ab1d37e52ad4a6e010e16b. No physical calibration, no fitted parameters, no independent review.

## Source gate

At the pinned base, experiments/history-source-update/README.md records Q198's conditional event operator and Q200's lineage ambiguity. experiments/history-sequential-receipts/README.md reports the conditional SA-TIME-018 finite count recorder, not ordered event identities or environmental persistence. experiments/history-present-collision/README.md supplies the explicitly assumed three-bit driven XOR model and its order collision. These sources do not establish the seam swap or write law below. A current native local event/clock audit is still OPEN; do not promote these operators to native UD.

## Exact identity-gap control

Let a deterministic event map F_i act on a declared complete modeled state X at event i, with the same ordered inputs and initial state in both schedules. Insert any number of identity maps between events. The final composition is still F_N ... F_1. By induction every corresponding event-indexed state agrees. This fails to apply if the environment, state, readout, or input acquisition changes between events. Event count is not physical duration. Identical states and readouts cannot establish an experiential time difference.

## Candidate noncommutation discriminant

Assume two face-sharing filled K4 carriers: 5 vertices, 9 edges, 7 triangular faces and 2 tetrahedra. Each holds a three-bit opposite-pair register; local pair basis labels A,B,C chosen, seam identification assumed identity, no signed chain calculation or physical metric; Hamming metric available but not used. X=(F2^3)^2, x=(a,b). A write W_m(a,b)=(a XOR m,b) on the first carrier, m in {001,010,100}; a transport tick G(a,b)=(b,a), a reversible whole-register swap. Both are permutations, dimensionless, imposed not derived. External reference ticks count operations; autonomous transport may run in input gaps. No energy mapping. Equal initial state and full endpoint readout.

G W_m(a,b)=(b,a XOR m); W_m G(a,b)=(b XOR m,a). Thus they differ for every nonzero m and every x. With x=(0,0), W then G gives (0,1); G then W gives (1,0). Same two operations, same received symbol, same storage, different order; no difference in total XOR a XOR b. This is a schedule effect, not evidence for awareness or a computational superiority result. Both schedules can be event-driven implementations.

For any schedule with g swaps, endpoint equals G^g x plus XOR of each write into carrier A if the number of swaps after it is even and B otherwise. This follows by moving each write through subsequent swaps, which exchange its target. Thus timestamp parity (not absolute duration) suffices for exact buffered replay. Full endpoint has at most 64 states; at fixed initial state and fixed input sequence, transport-order distinguishability is bounded by the span of masks, at most 8 endpoints. A conventional timestamped finite-state machine reproduces the model exactly. No unique UD advantage or subjective experience established.

## Constructor exact replay

See audit.js and results.json. Exhaustively enumerate all 64 initial states, 27 ordered three-symbol words, 20 schedules with three writes and three swaps: 34,560 paths. No stochastic scoring or physical target. Compare a time-blind W W W G G G replay and a parity-aware replay. Also test 1,536 identity-gap cases and 192 single-write commutation cases. All arithmetic is exact bitwise XOR. Results are constructor checks, not repository CI or independent replication.

## Next discriminant

Replace the assumed whole-register swap with a sourced face-local transition, or record an OPEN constitutive gate. Test equal sampled input, matched update counts, controlled timing metadata, common/differential readout and a conventional recurrent baseline. Only claim incremental predictive performance on held-out histories under matched resources. Energy/clock calibration and physical mapping OPEN. No claim of consciousness. No export to mainline.
