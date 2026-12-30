# Where can the four amplitudes go during a reverse Pachner move?

**Unified Dynamics · Cosmological closure v0.7 · 18 December 2026**  
**Development amendment to v0.6 · Prior results preserved · Physical Promotion = 0**

**RESULT.** A boundary-compatible inverse on the entire 601-tetrahedron chain space needs four independent extra coordinates on the 600-tetrahedron side. A local construction supplies exactly four. Its two oscillator frequencies follow from the chosen boundary columns and their inherited metric. A separate simultaneous transfer between neighboring triangulations carries the four coordinates within the ordinary 601-tetrahedron chain spaces. The ordinary pulse from v0.6 now has an interval-certified transfer from A to B and back to A.

**Limit.** Both constructions conserve support at admitted events. Neither conserves it for every input. Both involve choices of event law. The neighbor example was selected after screening. This is an existence result for one pair, with no claim of a native site selector, net expansion or a physical time unit.

| Question | Evidence status | Result |
|---|---|---|
| How much information is missing? | **EXACT** for graded linear completion | Four real amplitudes, with grade counts $(0,1,2,1)$ |
| Can an ordinary reverse move retain them with a local extension? | **EXACT conditional** | Yes, with a four-dimensional auxiliary chain on the smaller side |
| Can independent neighboring insertions erase the original reverse constraints? | **NO-GO** for general inputs | All four remain independent for 648 tested label pairs |
| Can two sites exchange the added tetrahedron without persistent auxiliary storage? | **EXACT conditional** | Yes, by one atomic change between equal-dimensional physical chain spaces |
| Is there a genuine return of the active site? | **EXACT conditional** | The ordinary pulse transfers A to B and B to A, §6 |
| Are the choices dynamically selected? | **OPEN** | The signs, the allowed sites and the atomic rule need a source |

## 1. Model, data and changed assumptions

Let $C$ be the real oriented chain space of the regular 600-cell boundary, with simplex counts $(120,720,1200,600)$. Site A replaces the two tetrahedra on face $(0,78,81)$ with three around edge $(84,87)$. Write $C_A$ for the resulting complex's chain space, with counts $(120,721,1202,601)$. A second face B on the original complex defines $C_B$ in the same way. Each oriented simplex is counted once. The chain vector is $c=(v,x,y,z)$ in grades zero through three. On the ordinary carriers Q165 assigns support $\|c\|^2$, and Q169 supplies $c'=(\partial-\partial^\top)c$ with $\partial^2=0$ and formal generator time. Time orientation follows v0.5 §1.

Use the same unique three-edge marker as v0.5 §3.1. For each equatorial edge subtract the squared lower cap-face coefficient from the squared upper one. Subtract the three-slot mean. Select the unique largest absolute centered component and its sign, denoted $\ell=(i,\sigma)$. A tie blocks the event. The three slots are ordered by ascending equatorial edge tuples. Initial apex order is ascending. Coherent top orientations are fixed by $\partial U=C_U-F$ and $\partial D=F-C_D$ with $F$ the old triangle in ascending orientation. Here $C_U,C_D$ are oriented three-face caps.

For each label let $T_\ell:C\to C_A$ be the marked v0.5 injection. It fixes every shared basis column. Denote by $P_i$ the new tetrahedron at slot $i$ and by $N_{Ui},N_{Di}$ the two neighboring tetrahedra across its cap faces. Put
$$
L_i=P_i+N_{Ui}+N_{Di},\quad
P=\sum_iP_i,\quad Z=(\sum_i N_{Di}-\sum_iN_{Ui})/2+\sigma L_i/2.
$$
The exceptional columns are
$$
T_\ell U=P/2+Z,\qquad T_\ell D=P/2-Z,\qquad
T_\ell F=(C_U+C_D)/2-\partial Z .
$$
These preserve the six cap amplitudes and commute with $\partial$. In v0.6 a reverse move required membership in $\operatorname{im}T_\ell$, including zero apex-edge amplitude, two independent internal-face conditions and equal unmarked tops. Generic forward trajectories miss this codimension-four set.

**Two new branches.** In branch I the smaller carrier explicitly contains a four-coordinate chain. In branch II one neighboring site opens as another closes. Neither changes the v0.6 result on its own unchanged domains.

## 2. The minimal four-coordinate completion

### 2.1 Boundary columns and internal metric

Let $a,b$ be the apices. Define $[r,a,b]$ with that order and the usual alternating sign when expressed in ascending tuples. Let $j,k$ be the two unmarked slots. The initial convention uses $j<k$ and §5 gives a relabeling correction. Define four columns of $C_A$,
$$
Q=\sum_{r\in F}[r,a,b],\qquad E=\partial Q,\qquad
H=L_j-L_k,\qquad V=\partial H .
$$
Use $K_\ell m=m_E E+m_Q Q+m_V V+m_H H$. The auxiliary space $M$ has basis $(e_E,e_Q,e_V,e_H)$ of respective grades $(1,2,2,3)$ with
$$
\partial_M e_Q=e_E,\qquad \partial_M e_H=e_V,\qquad
\partial_M e_E=\partial_M e_V=0 .
$$
Consequently $\partial K_\ell=K_\ell\partial_M$. The upper and lower cap entries of $\partial L_i$ cancel because the two neighboring tetrahedra have opposite coherent incidences there. The internal fan $Q$ has zero cap entries. The added columns preserve the six cap readings.

The four columns are mutually orthogonal. In the only shared grade $Q$ is the constant oriented fan sum, while the internal part of $V$ is a difference of two fan boundary columns with zero sum in that orientation. The apex edge occurs three times in $E$, along with six different edges of magnitude one. The three triangles of $Q$ are distinct. Each $L_i$ has three tetrahedra. On the original patch the boundary vectors $\partial L_i$ have Gram matrix $9I-\mathbf1\mathbf1^\top$ by the v0.4 §2.3 count. Thus
$$
\boxed{W=K_\ell^\top K_\ell=\operatorname{diag}(15,3,18,6)} .
$$
This uses the unnormalized basis just given. A change of basis also changes the coordinate metric. These four integers are not physical couplings.

### 2.2 Full inverse

Define
$$
\mathcal U_\ell:C\oplus M\longrightarrow C_A,\qquad
\mathcal U_\ell(c,m)=T_\ell c+K_\ell m .
$$
For a new state $y^+$, let $x_{ab}$ be the oriented apex amplitude, $y_{\rm int}$ its three internal-face coefficients, and $t_i$ its coherent moving top coefficients. Projection onto the seven new-only rows gives
$$
m_E=x_{ab}/3,\qquad m_Q=\langle Q,y_{\rm int}\rangle/3,\qquad
m_V=\langle V_{\rm int},y_{\rm int}\rangle/6,\qquad
m_H=(t_j-t_k)/2 .
$$
Indeed the three internal columns for $m_Q,m_V$ and the removed face coefficient $h$ are orthogonal with squared lengths $3,6,1/2$. The internal incidence columns of $P_i$ have Gram matrix $3I-\mathbf1\mathbf1^\top$. The contrast of $j,k$ is orthogonal to the column for $i$. Recover
$$
h=2\langle(T_\ell F)_{\rm int},y_{\rm int}\rangle,\qquad
p=(t_j+t_k)/2,\quad \delta=\sigma(t_i-p),\quad u=p+\delta,\quad d=p-\delta .
$$
The other old coordinates follow by subtracting the seven exceptional column contributions. This is an inverse for every input at a fixed label. The cap readings select the same label in both directions whenever the marker is strict. On the old image the recovered auxiliary vector is zero.

**EXACT minimality.** A linear bijection grading by grading needs at least the dimension differences $(0,1,2,1)$ to match all target coordinates. The construction attains those numbers, hence is minimal in this class. The argument does not impose a four-coordinate cost on a smaller admissible subspace. This distinction reconciles the zero-auxiliary decoder of v0.5 with the present full-space construction.

For the reference site, exact rational tests covered 15,864 forward and 15,864 inverse basis columns across all six labels. Each test checks boundary commutation and a round trip. A further 8,100 columns in each direction cover the local patches of the 18 original neighbors. The outside columns are common inclusions. See interface.py and interface_results.json.

### 2.3 Dynamics and support

The **candidate** auxiliary metric is the inherited $W$ with the direct-sum norm $\|(c,m)\|_-^2=\|c\|^2+m^\top Wm$. Evolve the ordinary old variables by Q169 and the auxiliary variables by $\partial_M-\partial_M^{*W}$, where the adjoint is $W^{-1}\partial_M^\top W$. Explicitly
$$
m_E'=m_Q,\quad m_Q'=-5m_E,\qquad
m_V'=m_H,\quad m_H'=-3m_V .
$$
This preserves $m^\top Wm$ between events. The formal frequencies are $\sqrt5,\sqrt3$ because the two metric ratios are $15/3$ and $18/6$. No fitted rate is used. This direct-sum evolution is a proposed extension. It is not the restriction of the new carrier's Q169 flow to a four-dimensional invariant space.

The exact balance defect on the smaller side is
$$
\boxed{D_\ell(c,m)=\|T_\ell c\|^2-\|c\|^2+2\langle T_\ell c,K_\ell m\rangle .}
$$
The pure auxiliary norm cancels. The cross term is essential because $K_\ell M$ is not orthogonal to $T_\ell C$. Thus $m^\top Wm$ is the standalone norm of the four columns, and is additive on the stipulated smaller side only. Its value can change across different visits to an interface. Every accepted jump uses $D_\ell=0$ and so preserves the same numeric total support. Every unaccepted state continues on its current carrier. No outgoing state is rescaled.

**NO-GO for unconditional preservation.** The rational defect matrix has rank 14 for every label. A more general obstruction applies to any graded chain isometry fixing vertices under the original metrics and a direct-sum auxiliary boundary with no vertices. Intertwining the boundary and its adjoint would imply equal vertex Laplacians. Insertion adds $dd^\top$ for $d=e_b-e_a$. This is nonzero. The same obstruction applies to a vertex-fixed isometric swap of distinct added edges, whose two rank-one contributions differ. An unrestricted chain isomorphism exists, while universal unit-support conservation fails under these assumptions.

## 3. Two neighboring sites

Select the 18 original pairs disjoint from the moving pair of A whose core shares a cap face with its core. They arise by taking the three other faces of each of A's six neighboring tetrahedra. This is a census around the declared A, with each candidate tested separately. The starting regular complex is the common reference.

### 3.1 Independent insertion cannot absorb arbitrary residuals

An independent insertion at B on $C_A$ leaves the seven new-only basis columns of A unchanged. The two core pairs are disjoint. The subsequent ordinary deletion of A still needs the four conditions from v0.6. In particular a nonzero $x_{ab}$ survives the B insertion unchanged. The projection from unrestricted input to the four A residuals after B has rank four. Even restricted to the original four auxiliary directions at A, the map to the four new A residuals has rank four for all $18\cdot6\cdot6=648$ matching-label trials. This rules out automatic clearing of arbitrary residuals. Special states may still cancel them.

For 360 label pairs the transfer of the old, previously in-image columns into the residuals had rank two. The other 288 had rank zero. The scripts exploit the fact that only the two removed faces and four removed tetrahedra can contribute from the old state. A neighboring insertion can create new residuals.

**Geometry amendment.** At six neighbors, doing either insertion first identifies two outer face occurrences in the other patch. The earlier assumption of 18 distinct outer faces fails there. Recomputing the actual signed chains gives 17 nonzero outer entries in the doubled symmetric column and squared $V$ norms 16 or 18 depending on slot. The other 12 neighbors retain the original counts. The sequential audit rebuilds both orders from actual incidences and checks 15,912 local columns per direction. It uses no inherited 18-face metric in those exceptional charts. The simultaneous branch below constructs both charts on the original reference complex.

### 3.2 Simultaneous transfer

At each site choose a frame for the two boundary pairs as in §5. For any two pair signs $s_1,s_2\in\{-1,1\}$, let $O=\operatorname{diag}(s_1,s_1,s_2,s_2)$. This commutes with $\partial_M$ and preserves $W$. The move is
$$
\boxed{\mathcal P_{A\to B}=\mathcal U_{B,\ell_B}(I_C\oplus O)\mathcal U_{A,\ell_A}^{-1}:C_A\to C_B.}
$$
Both carriers have 2,644 ordinary coefficients. The decomposition into $c,m$ is used to evaluate a map. No auxiliary register persists between swaps. The two patch neighborhoods support the update and all other basis data are unchanged. In particular the four numbers at B can be recovered by decoding its actual simplex amplitudes. The inverse uses the opposite order and $O^{-1}=O$.

**Label recovery.** Read A's own cap marker on the input. Decode $c,m$ and determine B's marker on the common $c$. Each site's own cap rows agree with the corresponding rows of $c$ under its chart. Starting from the output therefore recovers B's label, the same $c$, and then A's label. This handles overlapping outer rows without assuming that every cap of both sites is continuously fixed during the combined jump.

**Event rule.** Use the first strictly later zero of $\|\mathcal P y\|^2-\|y\|^2$ with both current markers strict and both one-sided flow derivatives of the same signed defect nonzero. Apply the analogous rule in branch I. Test slopes along the two respective flows after transporting to common coordinates. Either crossing direction is eligible. A starting root is excluded. At a tie continue on the current side. We do not infer a rule for competing sites from an experiment with one armed pair.

**All-four-coordinate control.** Put a unit coefficient on the cap shared by A and B in the common old state. Set all four coordinates to one. On either side the cap impulse is orthogonal to the four added columns, and support is $1+15+3+18+6=43$. All 72 neighbor and relative-sign choices preserve support, invert exactly and have nonzero incoming and outgoing derivatives. Their magnitudes are 2 or 4. The strict markers and nonzero slopes also guarantee a short preceding interval from which each zero is reached. This control tests an event surface, independently of the longer trajectories.

## 4. Previously blocked inputs

Use the first certified v0.5 L42-1 entry as in v0.6 §1. The old initial high state before that entry was $w=-e_{N_{U0}}$, $z=e_{N_{U1}}+e_{N_{U2}}$, $y=\partial_3 w$ in coherent top coordinates. The high state has support 6. Its first move at $s_1$ has label $(0,-1)$. Set elapsed time $t=s-s_1$. The tests start on $C_A$ immediately after that move. The auxiliary branch at entry has zero added coordinates.

The common lower component at entry is $x=\partial_1^\top r$, $r=e_0-e_{78}$, of support 26. The reference has $v=0$. The ordinary pulse uses $v=e_{87}-e_{84}$, of support 2. Each local imbalance instead adds $\epsilon(e_{N_{U1}}-e_{N_{U2}})$ to $z$ at entry, with $v=0$ and $\epsilon=\pm1/16,\pm1/256,\pm1/4096$. These offsets were included in v0.6. The prior single-site rule excluded any return for all seven disturbances in $0<t\le32$.

The initial branch I balance zero is exact. At this entry the physical data were produced by the marked injection, with no auxiliary amplitude. The gradient is the same on the two sides and the odd neighbor contribution is fixed by the map and orthogonal to the symmetric high component. The strict old crossing is inherited. The new-side derivative at the zero is also tested in the interval exclusion. In branch II we start with that same state on $C_A$ and ask when the added tetrahedron can shift to B. The pair rule is active only after preparation.

### 4.1 Certified first events

The following are first eligible times in formal generator units. Entries are rounded, with outward bounds in extension_results.json. The neighbor column uses the shared-cap frame of §5 and the site selected in §4.2. The first augmented event uses slot zero for every input, where sorted and cyclic orders agree.

| Prepared input | Branch I, $601\to600$ with four coordinates | Branch II, $601_A\to601_B$ |
|---|---:|---:|
| Reference | 0.760667795 | 0.770354154 |
| Ordinary pulse | 0.785046587 | 0.776381306 |
| $-1/16$ | 0.760607632 | 0.761249556 |
| $+1/16$ | 0.760607632 | 0.780617251 |
| $-1/256$ | 0.760667561 | 0.769757219 |
| $+1/256$ | 0.760667561 | 0.770955529 |
| $-1/4096$ | 0.760667794 | 0.770316717 |
| $+1/4096$ | 0.760667794 | 0.770391609 |

In both branches **all seven previously blocked inputs have strictly positive decoded auxiliary norm at their first event**. The reference uses none. Branch I's ordinary pulse carries $0.0298531436<m^\top Wm<0.0298531439$ on arrival at the smaller carrier. The six odd disturbances activate the upper pair. For the smallest disturbances the standalone squared norms are about $1.50\times10^{-8}$ in branch I. The exact bound checks positivity without a numerical cutoff.

The change from v0.6 has a direct algebraic explanation. With the ordinary pulse the high sector retains its reflection, and the edge vector is a gradient before the first reverse. Hence $\langle E,x\rangle=0$ by $\partial E=0$. If $X=x_{ab}$, decoding subtracts $m_E E$ with $m_E=X/3$. Its subtraction increases the squared old-edge contribution by $15m_E^2$. Counting the same auxiliary norm in the new direct sum adds another $15m_E^2$. Thus the reverse balance, in the smaller-minus-larger convention, gains $10X^2/3$ relative to the high-only test. The crossing shifts beyond the reference time. A nonzero apex edge no longer forces rejection because the four-coordinate state actually records it.

### 4.2 First neighbor and expanded screen

**NUMERICAL.** The lexicographically first site $(0,77,81)$ gave zero detected transfers on all eight inherited inputs over $0<t\le32$ under the original sorted positive-sign convention. The common-cap control gave five. Its first later transfer is certified in $(0.0849798089,0.0849798090)$ with all four coordinates nonzero. We retained these outcomes.

After that result we screened each of the 18 neighbors separately for the first transfer. The original sorted, positive-sign convention was retained for comparability. The $1/256$ and $1/512$ grids agreed on all 144 classifications and matched detected times to within $10^{-6}$. Grid agreement cannot exclude every missed crossing. The table counts labeled inputs with at least one detected transfer. It does not estimate a population probability.

| Neighbor face | Inputs out of 8 | Neighbor face | Inputs out of 8 |
|---|---:|---|---:|
| (0,77,81) | 0 | (78,81,110) | 0 |
| (0,77,84) | 8 | (78,81,116) | 8 |
| (0,78,83) | 0 | (78,83,84) | 0 |
| (0,78,86) | 0 | (78,84,110) | 8 |
| (0,80,81) | 8 | (78,86,87) | 8 |
| (0,80,87) | 7 | (78,87,116) | 7 |
| (0,83,84) | 0 | (80,81,87) | 8 |
| (0,86,87) | 8 | (81,84,110) | 8 |
| (77,81,84) | 8 | (81,87,116) | 8 |

The total was 94 detected and 50 with no detected transfer. We chose $(0,80,81)$ because it was the first in sorted order with all eight detected times below one, allowing a common short-interval proof. Its apices are $(77,87)$ and its shared cap with A is $(0,81,87)$. **This choice used the observed outcomes.** It proves that a working neighbor exists. It supplies no rule that selects that neighbor in a network. The selected site was retested with both the original and amended frames.

## 5. Frame dependence and amendment v0.7-A

The two upper auxiliary coefficients depend on how the unmarked slots are ordered. In branch I the original sorted order produced six events for $-1/16$ and three for $+1/16$. The paths separated when the selected slot changed. This is a defect in using sorted labels as a physical convention, even though the sorted map is algebraically invertible.

**Correction.** Orient the unmarked pair cyclically as $j=i+1,\ k=i+2$ modulo three. Relative to the original convention this multiplies $V,H$ by $(-1)^i$. Under a permutation of the equatorial vertices the change in coherent top orientation cancels the parity change in the cyclic difference. In the single-site branch the memory axes are oriented with the apex order, and exchanging that order reverses both boundary pairs. The two opposite $1/16$ tests now each give six events with reflected labels and matching times. All three pairs of opposite disturbances pass the reflected-history check. This is a post-exposure amendment.

For the neighboring rule choose the apex on the shared cap first at **each** site. Set $s_X=+1$ if the initial first apex lies on the shared cap, and $s_X=-1$ otherwise. In the original sorted basis multiply the four columns at site $X$ by
$$
\operatorname{diag}\big(s_X,s_X,s_X(-1)^{i_X},s_X(-1)^{i_X}\big).
$$
Use identity transport in those frames for the amended example. The two lower columns change sign under an apex exchange. The two cyclic upper columns also change sign because the old upper and lower coherent orientations exchange. The factor $s_X$ cancels both signs. The cap-difference sign flips on apex exchange, which is the transformation required by $T_\ell$. The scripts tested the original exceptional columns and all four added columns under the ten generating transpositions of the five local vertices, for each of the six labels at both ends of every pair. All **2,160** tests passed.

**Remaining discrete freedom.** The identity convention in these frames is a proposal. Reversing both members of either boundary pair together still commutes with the boundary and respects $W$. For the initial common-cap control, the four sorted relative-sign choices $(+,+),(+,-),(-,+),(-,-)$ produced respectively 5, 4, 2 and 2 later events. Relabeling covariance does not uniquely determine this orientation transport. No continuous tuning parameter has been fitted.

## 6. Certified transfer and recovery of the ordinary pulse

Use the amended frame at A and the selected B. Arm just this pair. The incoming support is $6+26+2=34$. The simple crossing rule conserves it at both events, with exact conservation also holding along the ordinary signed generators. The outward bounds for the first two events are

| Event | Elapsed generator time | Site markers in source-to-target order |
|---|---|---|
| $A\to B$ | $(0.7763813060,0.7763813062)$ | $(0,+1),(1,-1)$ |
| $B\to A$ | $(27.4475866970,27.4475866971)$ | $(1,-1),(0,+1)$ |

At the first event the edge coordinate is in $(0.0498971563,0.0498971565)$. At the return, the four coordinates decoded at B and transferred to A have the enclosures

| Coordinate | Lower bound | Upper bound |
|---|---:|---:|
| $m_E$ | 0.0787245946 | 0.0787245948 |
| $m_Q$ | −0.0041588387 | −0.0041588386 |
| $m_V$ | −0.0223178058 | −0.0223178057 |
| $m_H$ | −0.0609312841 | −0.0609312840 |

Their standalone squared norm lies between 0.1242565633 and 0.1242565635. Every coordinate is nonzero. The ordinary carrier returned to the A triangulation with an evolved state. In particular the incoming edge at preparation was zero, whereas at the return $|x_{ab}|=3|m_E|>0$. This is a return of the site and a direct test of transport in both directions. It excludes exact recurrence of the initial state at that time.

The numerical follow-up over 32 units found two transfers each for the eight selected-site sorted runs. In the shared-cap frame the eight runs gave 22 transfers in total, with every input completing at least one transfer in each direction. The ordinary pulse and the negative $1/16$ case had two, and the other six had three. Only the ordinary pulse has the second-event interval proof in this release. The first-event proofs cover all eight in both frames.

## 7. Verification details

### 7.1 Exact interval method

The initial data come from re-executing the v0.5 integer certificate through its first entry. The current source code checks its two legs. A face coefficient is the signed difference of adjacent coherent top potentials, so twice the per-component potential bound also covers the reconstructed initial face. The impulse and signed perturbation increments are dyadic.

The code uses integer scale $S=2^{112}$ for component boxes and times. On ordinary physical branches the signed generator is an integer skew matrix with absolute row sum at most 13. Its exponential is orthogonal and its spectral norm is at most 13. On each interval of length at most one, integer matrix products give the powers of this generator through degree 96 acting on the dyadic center. For these inputs the center norm is below 7. The Taylor error per component is bounded by
$$
7\cdot 13^{97}/97!<1/S .
$$
The implementation checks this inequality by integer arithmetic. It includes coefficient flooring, outward Horner evaluation, and propagation of the initial error. A component bound $e/S$ on 2,644 entries gives a norm bound at most $52e/S$. The norm error is carried through fixed-carrier propagation without exponential inflation.

For each branch the exact local change matrix $J$ gives the quadratic $G=J^\top W_{\rm out}J-I$ on the ordinary input. All cross terms on shared output rows are retained. The two signed derivatives at a root are evaluated as $2y^\top G A_{\rm in}y$ and $2y^\top G J^{-1}A_{\rm out}Jy$. The second form uses the actual outgoing velocity pulled back through the inverse. Changing the global sign of the guard changes both signs and leaves eligibility unchanged.

To test a strict label, the other two centered cap components must both have sign opposite to the selected component. This equivalence follows because the three centered values sum to zero. The proof checks all six single-site labels or all 36 paired labels. Each earlier time box is excluded by marker incompatibility or a strict bound on its balance. At a known initial balance zero a strict derivative bound excludes a further zero in a sufficiently short initial box. Any undecided box is subdivided. The accepted bracket has strict opposite endpoint signs, strict markers throughout, and nonvanishing derivatives on both sides. Thus it isolates the first eligible event, including possible marker changes before that event.

The first-event file includes 25 certificates. They cover the eight augmented cases, eight sorted swaps, eight shared-cap swaps and the initial neighbor's cap control. The root estimates from numerical exploration are only bracket seeds. For the pulse return the first time box is further bisected 27 times. The code maps the entire resulting state box through the first transfer and accumulates its norm uncertainty. It then excludes earlier swaps over 26 whole unit intervals and part of the next one. At a unit endpoint each new Taylor center adds at most $52(96+3)/S$ in norm for coefficient rounding and truncation. The outgoing carrier is again ordinary, so this is additive. The resulting second-event time includes both dwell uncertainties. The dyadic bounds and counts are in roundtrip_results.json.

### 7.2 Numerical controls and limitations

The numerical search uses the signed generators directly, degree-48 local Taylor propagation on blocks of length at most $1/2$, and bracket refinement for each fixed-label quadratic separately. It rejects roots within $10^{-9}$ of the last transition. A numerical marker margin and both absolute slopes must exceed $10^{-10}$ times starting support. The two scans must agree on labels, order and counts with time disagreement below $10^{-6}$ and normalized support and inverse defects below $10^{-8}$. These tolerances never replace the exact equalities in an interval claim.

A separate sparse matrix exponential check propagated each trajectory at the recorded times. Starting only with its time-reversed terminal state, the numerical code rediscovered the intervening events. It used the degree parity action on physical and auxiliary coordinates and compared the reconstructed state just inside the starting endpoint at $10^{-7}$. All 17 original numerical runs and all 16 selected-site runs passed. The latter had maximum normalized return error below $7.41\times10^{-13}$. The time-reversal comparison is distinct from the forward transfer back to A. No absence of all possible crossings is inferred from a pair of numerical grids.

## 8. Decision and next test

**Retain at stated scope.** The graded completion, direct-sum balance, rank obstruction, conditional paired map, interval-certified events and frame transformation are mathematical results for the specified choices. The repeated numerical screens provide additional controls. All of this is constructor work. Independent review remains open.

**Freeze.** The sequential route does not automatically clear arbitrary state residuals. A vertex-fixed all-state isometry is excluded under the given metrics. The sorted frame is unsuitable as an invariant prediction. The simultaneous transfer preserves 601 tetrahedra on both sides. It cannot establish net cell birth. The smaller augmented side explicitly carries extra variables. Neither branch supplies a physical energy, pressure law, lapse or expansion mechanism.

**Highest-value next test.** Arm all 18 neighboring choices together. Determine whether local pre-event data select a unique first admissible site, including a tie analysis under the stabilizer of A. Audit the four transport signs on loops of adjacent sites by distinguishing choices removable by local frame changes from inequivalent sign products around closed paths. A robust mechanism must specify this freedom or make the declared observables independent of it. Do not select a sign or site using a desired expansion history.

## 9. Replay and source register

Extract the archive and run in its directory. The recorded environment is Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. Assertions must remain enabled.

~~~sh
python -m pip install -r requirements.txt
python replay.py
python replay.py --full
~~~

The default verifies the manifest, recomputes the inherited certificate and exact tests, and replays the first-event and return proofs using the stored bracket seeds. The full command also repeats numerical discovery in a temporary directory. Comparison uses tolerances for floating quantities and checks the event classifications. The numerical scans can vary across libraries. Disclose any changed classifications before reusing them.

| Files | Scope |
|---|---|
| protocol.md, extra.md | Initial design and post-exposure amendments |
| interface.py, sequential.py, covariance.py | Rational boundary maps, sequential comparison and frame checks |
| flow.py, audit.py | Prescribed controls, sign changes and reverse discovery |
| expand.py, relay.py | 18-neighbor search and selected-site full trajectories |
| certify_extension.py, roundtrip.py | Integer interval proofs of the first events and the pulse return |
| ledger.csv, SHA256SUMS | Versioned claim dispositions and payload digests |

**Local protocol digest.** SHA-256 73dbc84f6ab57db676627528f4d8c8aee02dc5551c9acb8a3fb318b3163d12ad. The initial v0.6 outcomes were already known. The additional neighbor survey, frame correction, selection for the detailed proof and longer second-leg calculation were exploratory. The exact rank identities and certified brackets can be independently checked on their stated inputs. There is no independent timestamp, non-constructor receipt, external release or registry promotion.

- [UD project portal](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/), Papers I–III v1.1.1 and IV v0.1, consulted 18 December 2026 for the project boundary.
- Supplied UD Coefficient Provenance Ledger v0.39, Q165–166 for the unit chain metric and Q169–173 for the generator and current, SHA-256 1281aa8454013fbbdbcf8ada07af0aefe81014003f25a27f3929ad43afffae63. CRL-2 subdivision proposal v1.0 §§1–2, SHA-256 8e9e8159fe2e5c4bdc234712e02db0151fc77f4a92c140372279a1e9717689a4.
- UD Cosmological Closure v0.6 §§1–6 and ledger CC06-05, CC06-08 and CC06-09, source ZIP SHA-256 459dcc892408d21a17db6dd7e22be335f7899c3495287a98898f4ccf9d2ab166. Its 30 payload digests passed and the archive contents were compared with the saved files. The present package includes the required unchanged carrier and proof helpers.
- UD Cosmological Closure v0.5 §§1–6, marker, inverse, certified high input and two-way policy, archive SHA-256 e72f26b179ea1ed36480d906156c5c0e39d2b20507c32231442bb9db014a5e3b. Version 0.4 §§1–3, three-parameter family and original patch Gram, archive SHA-256 87150061c2f10e9a150c39a84cbd99f54a46200bff720374888259f39afd9337.
- Pinned source background from the v0.6 register, UD [600-cell assessment v0.1, declared carriers](https://github.com/ud-tetra/UD/blob/2eeca91844a381b4ac2d5b604aaaf59e853eff0c/docs/UD_600Cell_Hopf_Sector_Assessment_v0.1.md) and [reduced dynamics v0.1 §1](https://github.com/ud-tetra/UD/blob/2eeca91844a381b4ac2d5b604aaaf59e853eff0c/docs/UD_600Cell_Reduced_Dynamics_v0.1.md).
- UD-Physics [interface defect v0.1, dynamical obstruction](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-interface-defect/README.md) and [symmetry transfer, obstruction and surviving channel](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-symmetry-transfer/README.md), pinned in the source register. The two maps and auxiliary dynamics above are proposed here. None is attributed to those older sources.
