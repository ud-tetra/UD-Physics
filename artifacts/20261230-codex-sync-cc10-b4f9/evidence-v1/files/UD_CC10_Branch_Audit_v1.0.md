# Can a six-way tie choose its own path?

**December evidence audit v1.0 · 30 December 2026 · Development review · Physical Promotion = 0**

**RESULT — No unique pre-event sign or probability law follows from the tested data.** The two arrival-time probes in Cosmological Closure v0.10 can identify a fixed sign rule. That is a different experiment from predicting the tied event. The freedom in the weights has a measurable mathematical consequence: even preparations with the same first two perturbation moments can give different mean edge rates.

This addendum checks [CC v0.9](https://github.com/ud-tetra/UD/blob/40e41a51392cd522fc0364a2e672610aa60e24c8/captures/2026-12-30T155527Z-codex-24446ab4-f33b-4f4e-ab1e-dc20af764b58/UD_Cosmological_Closure_v0.9.md) §§1–5 against [CC v0.10](https://github.com/ud-tetra/UD/blob/40e41a51392cd522fc0364a2e672610aa60e24c8/captures/2026-12-30T155527Z-codex-24446ab4-f33b-4f4e-ab1e-dc20af764b58/UD_Cosmological_Closure_v0.10.md) §§1–6, 7.3 and 8. It adds a sharper timing allowance and tests a proposed change to the model: allow the weights themselves to evolve. No earlier data, source manuscript, empirical claim or accepted ledger is replaced. [Repository inventory and SPH checks](Archive.md) · [Decisions](ledger.json) · [Reproduce](README.md).

## 1. What is propagated, and what still needs choosing?

Use the real chain space of the boundary of the 600-cell, with its two-to-three replacement at the active triangle. The old counts $(120,720,1200,600)$ become $(120,721,1202,601)$. On each active carrier $X$ the state is $u=(v,x,y,z_{\rm top})\in\mathbb R^{2644}$. Ascending simplices form a unit orthonormal basis. A closed dwell has $\dot u=L_Xu$, $L_X=B-B^\top$, with $B$ the signed boundary lowering degree. Time $s$ is the native generator parameter. The squared total support $S_\mu=\|u\|^2$ is conserved by skew symmetry. The edge readout is $S=\|x\|^2$. No proper-time or energy calibration is made. This fixes the time direction in CC v0.9-A, §1: negate both signed currents to use the inflow arrows of the historical coefficient ledger v0.39 Q171–172.

At fixed strict markers the transfer is

$$
J_{XY}=U_Y^g(I\oplus\operatorname{diag}(p_h,p_h,q_h,q_h))(U_X^g)^{-1},\quad
h=|X\cap Y|\in\{1,2\},\quad p_h,q_h\in\{-1,1\}.
$$

The two sign pairs are constant within a run. Use the charts, old chain and four extra coordinates of CC v0.10 §1. The balance guard is $\|Ju\|^2-\|u\|^2$. The first strictly later eligible zero wins, requiring strict markers and nonzero forward and reverse slopes. All simultaneous winners remain available. The competing sites differ in their oriented simplex bases. Amplitudes calculated by expanding $e^{sL_X}$ in signed walks on one carrier do not specify a probability measure over these different destinations. The total support equals its incoming value on *every* admitted branch, so conservation of its mean adds nothing beyond normalization.

## 2. Compatibility, identifiability and the timing margin

**EXACT, conditional on the specified charts.** For a known candidate contact write $Ju=T+pL_1+qL_2$, with $T=T_Y c$ and the two decoded column pairs as in CC v0.10 §5. Their Gram matrix $\operatorname{diag}(15,3,18,6)$ gives $\langle L_1,L_2\rangle=0$. Consequently the balance defect has the form

$$
g_{pq}=d_0+p\ell+qh_0,\qquad
d_0=\|T\|^2+\|L_1\|^2+\|L_2\|^2-\|u\|^2,\quad
(\ell,h_0)=2(\langle T,L_1\rangle,\langle T,L_2\rangle).
$$

In the eight designed inversions the triple is $(6,-2p_0,-4q_0)$; exactly the designated pair makes the defect zero. But at the two controls of v0.9 §3 it is $(0,0,0)$. For each control the incoming history, first site and contact time are identical across all four local choices. The instantaneous currents on both sides are $(2,0,0,2,2)$ and the four outgoing states are distinct. A deterministic function of those same inputs cannot distinguish the choices. In particular, using a known contact as evidence is different from predicting its occurrence.

**Tighter bound, DERIVED.** CC v0.10 §§4.2,6 uses two separate resets, a fixed law, and $\epsilon=\delta=2^{-30}$. For each elapsed time $\tau$ the normalized advance is $(\delta-\tau)/\epsilon$. In sign order $(++,+-,-+,--)$ the certified centers are

| Probe | Centers | Closest gap |
|:--|:--|:--|
| D, class 2 | $1/19,\ 1/31,\ 2/17,\ 2/29$ | $9/551$ |
| F, class 1 | $1/14,\ 1/32,\ 1/8,\ 1/17$ | $3/238$ |

The centers need not be the finite roots. Each actual advance is within $2^{-26}$ of its center by the replayed brackets. Half the minimum separation less this radius gives a sufficient **strict** error allowance on each clock reading:

$$
|\Delta\tau|<2^{-30}\left(\frac{3}{476}-2^{-26}\right).
$$

The margin exceeds the original $2^{-30}/1024$ allowance by a factor greater than six, assuming exact preparation and scale. It is a sufficient tolerance in generator units, not a detector specification. For a single fixed preparation the first time is $\min(f(s_1),g(s_2))$ with each class offering at most four values. If all eight values are distinct the largest can never be a minimum; duplicates already reduce the union to at most seven. This sharpens the counting bound to at most seven distinct times. It does not claim seven are attainable on this geometry. Two controlled resets distinguish all sixteen fixed laws, not a state-dependent sign law.

## 3. Why equal multiplicity does not fix the answer

Use the exact v0.9 §4.2 contact at $A=(0,78,81)$ with $c=e_{(0,81,87)}+e_{(78,81,87)}$ and $m=(1,2,3,4)$. The reflection exchanging 0 and 78 organizes the destinations into pairs D, F, G. For a normalized, nonnegative reflection-invariant probability law, in pair order,

$$
w=\tfrac12(d,d,f,f,r,r),\qquad d+f+r=1,\qquad d,f,r\ge0 .
$$

The three orbits each have two members. Reflection equates the members of each orbit. It does not act transitively between orbits. A uniform law on six labeled destinations sets $d=f=r=1/3$ by an **extra** assumption. The initial mean right rate is $60+2(p_2d-p_1f)$. For identity signs, pure D, F and G give 62, 58 and 60 respectively. Even observing 60 does not identify uniformity: pure G and equal fractions of D and F both give 60.

**Exact control, CC v0.10 §4.3.** Choose each pair $i$ with probability $w_i$, then choose either sign of the antisymmetric private-edge direction $v_i$ with equal probability. Let amplitude be $\lambda/\sqrt{w_i}$ with all three $w_i>0$ and $0<\lambda\le\delta\min_i\sqrt{w_i}$. The mean vanishes and each term of the covariance is $w_i(\lambda^2/w_i)v_iv_i^\top$. Yet $(1/2,1/3,1/6)$ and $(1/3,1/2,1/6)$ give limiting mean rates $181/3$ and $179/3$ at identity signs. The first-contact inequalities, not the equal moments, justify the pair outcomes. This does not postulate a preparation distribution in nature.

## 4. Independent incidence check and the static obstruction

For each of the 25 contact states from the source chart constructor, build the skew operator afresh by inserting both oriented entries for every deletion. Compute $u^{(j)}=L_X^ju$ and apply

$$
S^{(k)}(0)=\sum_{j=0}^k {k\choose j}
  \langle x^{(j)},x^{(k-j)}\rangle .
$$

The new integer implementation shares the carrier and state construction. It does not call the source differentiation routines. All 24 outgoing arrays and the incoming array agree through order four with CC v0.10 §7.3. Write $z=p_2,-p_1,0$ on D, F, G, respectively. Here $z$ denotes a sign label, not a top-chain coordinate. The last two columns are new computed checks.

| State | $S$ | $S'$ | $S''$ | $S'''$ | $S^{(4)}$ | $S^{(5)}$ | $S^{(6)}$ |
|:---|---:|---:|---:|---:|---:|---:|---:|
| Incoming | 15 | 60 | −50 | −1488 | 1784 | 42048 | −60640 |
| $z=+1$ | 15 | 62 | −42 | −1576 | 1448 | 45344 | −48032 |
| $z=-1$ | 15 | 58 | −58 | −1400 | 2152 | 38752 | −74400 |
| $z=0$ | 15 | 60 | −50 | −1488 | 1848 | 42048 | −64224 |

Write $\mu=\mathbb E z$, $\nu=\mathbb E z^2$. With weights fixed at transfer, subtract the incoming derivatives from the mean outgoing derivatives. The first four differences are $2\mu,8\mu,-88\mu,64-352\mu-48\nu$. Matching the first forces $\mu=0$, so the fourth jump lies in $[16,64]$. Both endpoints occur. Thus constant nonnegative mixing cannot give a $C^4$ mean, even if one abandons reflection symmetry. This is a statement about one scalar trace in native time.

## 5. New result: what if the weights move?

**Changed premise.** Keep the six branch trajectories untouched. During the first uninterrupted dwell, mix their scalar traces with normalized, nonnegative time-dependent weights. This is a model for a reported mean. It is neither a material transfer law between complexes nor a probability of a path already taken. Identical mirror readouts may be combined. Define $\mu(s),\nu(s)$ as before, with derivatives taken from the right. For smooth weights the departure from the analytically continued incoming trace is

$$
\Delta(s)=\big(2s+4s^2-\tfrac{88}{6}s^3\big)\mu(s)
  +\tfrac{s^4}{24}\big(64-352\mu(s)-48\nu(s)\big)+O(s^5).
$$

**Necessary and sufficient contact test.** Successively setting the first three coefficients to zero gives $\mu(0)=\mu'(0)=\mu''(0)=0$. The fourth coefficient then vanishes exactly when

$$
\mu'''(0)=-8+6\nu(0)\ \in [-8,-2].
$$

This is a cubic onset of a signed imbalance. If only nonnegative labels are available, it is impossible because $\mu(s)$ cannot go negative. A quadratic or linear onset cannot work either.

**NO-GO for three closed linear weights.** Let $w(s)=e^{sQ}w_0$ for a constant real matrix on at most three internal states, and let their output weights be a fixed linear map. Then $\mu(s)=b^\top e^{sQ}w_0$. By Cayley–Hamilton, $Q^3$ is in the span of $I,Q,Q^2$, so vanishing of the first three moments $b^\top Q^j w_0$ for $j=0,1,2$ forces $\mu'''(0)=0$. Contradiction. The same conclusion holds for any six-site time-homogeneous reflection-equivariant generator acting on reflection-invariant initial probabilities: the invariant subspace has dimension three. A nonlinear law is not covered.

**EXACT counterexample at dimension four, inverse designed.** For identity signs, split G into two hidden labels $G_0,G_1$ with the same scalar trace. In the order $(G_0,G_1,D,F)$ choose the column convention

$$
w_0=(1,0,0,0)^\top,\qquad
Q=\begin{pmatrix}-2&0&0&0\\2&-2&0&0\\0&1&-2&0\\0&1&2&0\end{pmatrix}.
$$

Columns sum to zero and off-diagonals are nonnegative. Indeed, $I+Q/2$ is column stochastic and its powers in the exponential have Poisson weights. Project to $(d,f,r)=(w_D,w_F,w_{G_0}+w_{G_1})$ and split every pair equally. Now $\mu'= -4w_D$, $w_D(0)=w_D'(0)=0$ and $w_D''(0)=2$. Thus $\mu'''(0)=-8$ and $\nu(0)=0$. The mean matches through fourth order. With $[S^{(j)}]$ denoting the right mean minus incoming derivative, the order-five check gives

$$
[\bar S^{(5)}]=5(2)\mu^{(4)}(0)+10(8)\mu'''(0)=480-640=-160.
$$

Here $\mu^{(4)}(0)=48$, $\nu'(0)=0$, and the G fifth derivative equals the incoming one. Swapping the D and F labels without changing the rates gives a fourth jump of 128. This shows that four is the minimum **linear state dimension for this contact and identity signs** under the stated output model, not the number of intrinsic UD memory cells. The generator and initial state were chosen after seeing the derivative target; neither is inferred from geometry. The relabeling check rules out a sign-independent cure with this generator.

## 6. Why a finite Markov mixer cannot remove every derivative jump

**DERIVED · NO-GO.** Allow any finite number of hidden states with constant continuous-time Markov generator $Q$, normalized initial probabilities, and a fixed stochastic projection onto the six outputs. The mean cannot join the incoming trace smoothly to every order at this contact, for any of the 16 fixed rules.

**Proof.** For a finite Markov generator, $I+Q/c$ is stochastic for sufficiently large $c>0$, so its eigenvalues have modulus at most one by the column-sum norm. Thus the only possible imaginary-axis eigenvalue of $Q$ is zero. A Jordan block there would contradict boundedness of the stochastic semigroup. All other modes decay, so the six weights tend to a constant probability vector.

The finite skew flows give finite trigonometric polynomials for all seven stock traces, since each is quadratic in entries of an orthogonal matrix exponential. Continue those uninterrupted formulas analytically as a proof device; no later physical or discrete event is assumed. Equality of all derivatives at zero would make the two analytic expressions identical for all positive $s$. Replace the weight vector by its limit. The resulting fixed-mixture difference tends to zero because the six traces are bounded. A finite trigonometric polynomial tending to zero is identically zero: after grouping equal frequencies, its long-time mean square equals the sum of squared coefficient moduli, by integrating each exponential. That forces a constant nonnegative mixture matching even the fourth derivative, contradicting §4. This argument applies to fixed linear readout of probabilities. Time-dependent rates, different branch trajectories and extra observable dynamics are outside it.

**Boundary of the result.** For identity signs the analytically continued incoming stock $S_-$ lies strictly between $S_F$ and $S_D$ for small positive $s$ by the three slopes. The ratio $d(s)=(S_--S_F)/(S_D-S_F)$ has a removable singularity, tends to $1/2$ and, with $f=1-d$, $r=0$, matches the incoming trace exactly there. This deliberately uses the target trajectory. It is a counterexample to an unrestricted no-go, not a source law. A smooth mean is itself an optional readout requirement, not a required condition for admissible UD evolution.

## 7. Disposition

Retain CC09’s ambiguity and CC10’s conditional timing test and constant-weight obstruction. The new proofs restrict a proposed reweighting mechanism, not every possible type of constitutive dynamics. A pre-event sign source, distribution over destinations, physical clock, stress tensor and cosmological identification remain **OPEN**. In particular, adding multiplicities does not supply a probability law, a vacuum equation of state or a resolution of a spatial-curvature constraint.

The most informative next test is to specify, before seeing new contacts, a local state variable or preparation law that predicts both untied first arrivals and the three orbit masses. Hold out non-reflected contact geometries. Compare the predicted distributions with equal labeling and with a controlled perturbation law. Evaluate support derivatives separately from destination frequencies. A mixer chosen to hide a jump is not such a test.
