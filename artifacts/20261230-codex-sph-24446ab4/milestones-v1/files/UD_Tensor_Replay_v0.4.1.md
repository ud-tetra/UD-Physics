# UD Native Tensors v0.4.1 | Second implementation

28 December 2026 · Discovery · 20261228-codex-replay-e3455dbb92 · Physical promotion = 0

**RESULT — PASS_SCOPED.** A new Python implementation recovers the exact single-face sensitivity coefficient and decodes all 8,192 synthetic challenges. It uses the manuscript definitions, not an imported contact program, tensor replay ZIP, stored tensor outputs or hard-coded return matrix. The same research assistant had previously seen the constructor's implementation and targets. This is an implementation cross-check, not blind replication, independent human review, or a measurement of detector reliability.

## 1. Inputs, interfaces and hypotheses

Read the two supplied PDFs directly. *UD Native Tensors v0.4* §§1–5, pp. 2–6, gives the geometry, orientation, mask pairs, four mixers, helper restoration and order. §§6–10 state the sweep assumptions, tensor and finite-window test. *UD Native Tensors Review v0.4.1* §§1–4, pp. 2–5, fixes the same branch and §§5–7, pp. 6–8, gives the sharpened coefficient, launch and attack on the decoder. Do not substitute the v0.5 travelling crest.

For $m=3,4,5,6$ use the $8m+3$ real coordinates of all nonempty simplices of $[0,1,v_i,v_{i+1}]$, $v_i=2+(i\bmod m)$. Unit ordered simplex metric; signs from the alternating boundary $B$. Activate only the selected skew pairs of $B^\mathsf{T}-B$. Each barrier site may have several disjoint pairs. The implementation reconstructs the masks from face paths, then serializes disjoint pairs, which commute exactly. The marker is assumed correct and its reserved face/cell coordinates are never contacted by the signal. This is the corresponding signal propagator, not a simulation of moving marker detection.

Supply a known face, direction and one of the two donor spokes. The signal has $P^2=3/4$, marker $M^2=1/4$. Correct masks, sweep errors at most $\epsilon=1/2{,}000{,}000$ radians and read error at most $\eta=1/100$ in Frobenius norm are hypotheses. Motion is orthogonal, preserving squared support. The complete three-coordinate port is read as $Q(w)=ww^\mathsf{T}-\|w\|^2I/3$. Conjugation by the orthogonal contrast chart is unnecessary for distances. Global sign is lost; launch and direction are known, not estimated.

## 2. Exact differential and finite error

**EXACT conditional.** In zero-based donor coordinates let $A=G_{02}(\arctan(1/4))$, $B'=G_{12}(\arctan(1/\sqrt{17}))$, $D=\mathrm{diag}(1,1,-1)$. The signed face action is $G=A^T B'^T D B' A D$. Differentiate one of four rotations at a time with respect to its signed angle, holding both reflections fixed. Pull the derivative into input coordinates by $G^T$. The resulting skew matrices have cross-product vectors $v_j$ with exact Gram matrix
$$
[v_i^T v_j]=
\begin{pmatrix}1&0&0&-8/9\\0&1&-1&0\\0&-1&1&0\\-8/9&0&0&1\end{pmatrix}.
$$
The two equal paths (each amplitude scaled by $1/\sqrt{2}$) of each mixer have opposite travel signs; their coefficient is $\delta_j=(\Delta_{p,j}-\Delta_{r,j})/2$. The other 58 compressed contacts have rank-at-most-one row pairs, so $A_{\rm pair}^T J_2 A_{\rm pair}=0$. A three-dimensional cross-product matrix has spectral norm equal to the length of its axis vector, by the vector triple product. Hence
$$
\left\|\sum_j\delta_j v_j\right\|^2=
\delta_1^2+\delta_4^2-\tfrac{16}{9}\delta_1\delta_4+(\delta_2-\delta_3)^2
\le\tfrac{70}{9}\epsilon^2.
$$
The corner $(1,1,-1,-1)\epsilon$ attains equality. The weaker $2\sqrt2$ coefficient is a separate sufficient check, not a proof of equality. This sharpness concerns the one-face differential over the independent error box.

For $N=44mn$ interpolated site matrices, the product rule bounds the second derivative in operator norm by $N^2\epsilon^2$ because each site is a direct sum. Integrating the Taylor remainder and summing the face differentials gives $b_n=(\sqrt{70}/3)mn\epsilon+(N\epsilon)^2/2$. Projecting to the return port and applying $\|Q(u)-Q(v)\|_F\le2P\|u-v\|$ gives $E_n=\eta+2P^2 b_n$. No assertion of sharpness for $E_n$.

## 3. Exact label calculation and numerical challenge

For each spoke vector $w$, form the signed integer matrix $9G$ by the symbolic product above. The code uses integer powers for $h_k=w^T(9G)^{mk}w/9^{mk}$, $k=1,\ldots,64$, not a Chebyshev recurrence. At lag $k$, the squared distance between ideal tensors is $2P^4(1-h_k^2)$ by expanding their outer products. Half the minimum distance is the guaranteed radius. Equality permits an adversarial midpoint. Outward integer square-root bounds give these intervals for the slack; radii and errors below are rounded.

| m | Tightest lag | Radius | Error bound | Strict slack enclosure |
|---:|---:|---:|---:|---:|
| 3 | 37 | 0.017085134 | 0.010414978 | (0.0066701551666, 0.0066701551667) |
| 4 | 37 | 0.022776346 | 0.010559252 | (0.0122170940001, 0.0122170940002) |
| 5 | 61 | 0.016721674 | 0.010706499 | (0.0060151743420, 0.0060151743421) |
| 6 | 57 | 0.011027868 | 0.010856720 | (0.0001711483266, 0.0001711483267) |

**NUMERICAL.** Bit-set incidence and complex-step derivatives at $10^{-25}$ resolve eight nonzero contact derivatives per face over all 18 forward faces. Maximum axis-component discrepancy was below $7.3\times10^{-16}$. The centered finite-difference diagnostic at $10^{-5}$ differed from the exact slope by at most $4.81\times10^{-8}$. The finite-difference step is a replay choice.

For each of the 16 corners, repeat the same signs on every face, with opposite errors in each ray pair and $+\epsilon$ on other turns. Compose the full-dimensional circuit matrix, iterate the two single-spoke launches and aim norm-$0.01$ additive noise from each observed tensor toward its nearest other clean label. Of $4\cdot2\cdot16\cdot64=8192$ correlated queries, all decoded correctly. Smallest runner-up minus winning distance was 0.00125335. This observed distance difference is distinct from worst-case certified slack. The uniform bound covers arbitrary allowed errors; the finite simulations alone would not.

## 4. Ledger and replay

- T41-R1 — EXACT conditional: single-face differential; symbolic matrix multiplication and 16 exact sign corners.
- T41-R2 — EXACT conditional: 65-label single-spoke budget, integer powers, both spokes, four finite rings.
- T41-R3 — NUMERICAL: all 1,188 contact derivatives and all 8,192 queries, no skipped labels. First run stopped in CSV serialization; corrected the spoke index and repeated the complete run.
- T41-R4 — OPEN: unknown branch decisions, missing contacts, weak-signal detection, actuator cost, physical mapping and external independent review.

Run `OPENBLAS_NUM_THREADS=1 python tensor_replay.py` in a fresh directory containing only the script, with Python 3.12, NumPy 2.3.5 and SymPy 1.14.0. The script emits a JSON certificate and per-query CSV. Hardware-dependent last digits can vary. The receipt lists input hashes. The script requires neither PDF at runtime and uses no inherited code.
