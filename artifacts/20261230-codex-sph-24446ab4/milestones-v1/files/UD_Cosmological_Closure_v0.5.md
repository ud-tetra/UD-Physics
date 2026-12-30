# Can a local Pachner move remember its own inverse?

**Unified Dynamics · Cosmological closure v0.5 · 18 December 2026**  
**Development addendum to v0.4 · Prior claims preserved · Physical Promotion = 0**

**RESULT.** Existing face and tetrahedron amplitudes suffice to invert a conservative move on a marked domain. A certified trajectory goes from 600 tetrahedra to 601 and back to 600. Its state changes. A rule that accepts only inward crossings fails time reversal. A rule that accepts both crossing directions is reversible on finite regular histories with the endpoint convention below. Neither rule is selected by the native fixed-carrier generator.

| Question | Disposition | Evidence |
|---|---|---|
| Can the symmetric v0.4 map be inverted from the outgoing chains alone? | **NO-GO** in general | Two independent lost amplitudes, §2 |
| Can those amplitudes be retained inside the moving patch and its neighbors? | **EXACT conditional** | Shell marker, explicit decoder and chain retraction, §3 |
| Does unrestricted new-side flow keep the inverse available? | **NO-GO** | Rank-four departure from the image, §4 |
| Can the flow itself reach successive conservative transitions at one armed site? | **EXACT conditional** | Two isolated zeros with rigorous error bounds, §5 |
| Does the inward policy reverse every regular trajectory? | **NO-GO** | Signed slopes and a local counterexample, §6 |
| Is an expanding physical scale factor obtained? | **OPEN** | A bounded support readout, with zero switch effect on the tested edge sector, §8 |

## 1. Domain, conventions and claim boundary

Use the closed boundary complex of the regular 600-cell. Arm one face $F=(0,78,81)$ with apices $a=84,b=87$. A local $2\to3$ replacement adds edge $ab$ and changes the simplex counts from $(120,720,1200,600)$ to $(120,721,1202,601)$. The reverse restores the same triangulation. Both complexes realize the same spatial topology. All other sites stay disarmed. No event list or move times are supplied to the forward solver.

The states are real oriented chains $c=(v,x,y,z)\in C_0\oplus C_1\oplus C_2\oplus C_3$. Each simplex is counted once. The positive unit support is $S_\mu=\|c\|^2$. Let $B_k$ lower grade by one using signed simplicial incidences and $B=\sum B_k$. Between events the full dynamics are $c'=A_\pm c$ with $A_\pm=B_\pm-B_\pm^\top$. The subscripts refer to the old and new carriers. The sign of the generator follows v0.4 §1. Changing it interchanges the two time orientations. The parameter $s$ has no calendar or proper-time calibration.

We inherit the v0.4 §§1–3 map family $T_\alpha:C^-\to C^+$, and require $\Delta_\alpha(c)=\|T_\alpha c\|^2-\|c\|^2=0$ at a forward event. This scalar test concerns support. The mathematical use of a quadratic form below supplies no physical stress tensor or energy. The new choices here are the marker, half coefficient, single active site, crossing rules and preparations. They are **CANDIDATE**. We test implications of those choices without assigning any of them to Q169.

## 2. What the symmetric transfer loses

Write the coherent old tops as $U,D$ with boundaries $C_U-F,F-C_D$. Use $P_i$ for the new top at equatorial edge $i$ and $N_{Ui},N_{Di}$ for the adjacent old cap neighbors. Edge order is $(0,78),(0,81),(78,81)$. Let $N_U,N_D$ denote the sums over each side. Define

$$
p=(u+d)/2,\quad \delta=(u-d)/2,\quad h=y_F,\quad
W=(N_D-N_U)/2,\quad \omega=(C_U+C_D)/2-\partial W,
\qquad g_i=\partial(P_i+N_{Ui}+N_{Di}).
$$

Here $u,d$ are scalar amplitudes in coherent orientations. Common input columns stay fixed. The old face maps to $\omega-\sum_i\alpha_i g_i$. Its six cap entries vanish. The moving top and neighbor outputs are

$$
t_i=p+2\delta\alpha_i,\qquad
r^+_{Ui}=r_{Ui}-\delta+2\delta\alpha_i,\qquad
r^+_{Di}=r_{Di}+\delta+2\delta\alpha_i .
$$

**EXACT.** A fixed map in this family is injective precisely when $\alpha$ is nonconstant. The internal face coefficients in $T_2F$ are oriented differences of the $\alpha_i$. They detect $h$ precisely when those differences are nonzero. Differences of the three $t_i$ then detect $\delta$, and any one $t_i$ gives $p$. All common coefficients can be recovered by subtraction. For constant $\alpha$, the lost face column lies wholly in the common face space. The equal new tops give one equation for $p,\delta$. Common neighbor inputs absorb the remaining change. These yield independent one-dimensional losses in grades two and three, with no further kernel.

The symmetric choice $\alpha=0$ was optimal for the worst-case amplification objective in v0.4 §2.3. Its unrestricted linear inverse would require at least two additional real linear coordinates by rank. Under conservation and $h=0$, the nondegenerate quadratic in v0.4 §5.2 has two roots. One bit resolves them. The replay checks a collision at total support 225, with both inward slopes equal by v0.4. For unrestricted $h$ the conserved preimage can be an ellipse. A finite string of fixed length cannot distinguish this continuum. One angular coordinate on a known nondegenerate ellipse suffices. These statements concern distinct input restrictions.

## 3. Retaining the information locally

### 3.1 A marker read before and after a move

Form $q_i=y_{Ui}^2-y_{Di}^2$ from the six cap amplitudes and center them by $m_i=q_i-\sum_j q_j/3$. Select the unique maximizer of $|m_i|$ and set $\sigma=\operatorname{sgn}(m_i)$. A tie disallows the event. Set $\alpha_i=\sigma/2$ with the other entries zero. This half coefficient makes the selected new top equal to either $u$ or $d$. Other nonconstant choices can also retain information. The unchanged cap amplitudes give the same label immediately on either side. No earlier label is stored for a future move.

For distinct $i,j,k$ with $i$ selected, the decoder is

$$
p=t_j=t_k,\qquad \delta=\sigma(t_i-p),\qquad
u=p+\delta,\qquad d=p-\delta,
\qquad h=-\sigma\langle g_i^{\rm int},y_{\rm int}^+\rangle.
$$

Indeed $g_i^{\rm int}$ has two signed unit entries and $y_{\rm int}^+=-\sigma h g_i^{\rm int}/2$. Subtract the reconstructed face and neighbor increments to recover all common entries. A reverse event also requires zero new edge, the three internal face entries in $\operatorname{span}(g_i^{\rm int})$, and equal unselected tops. These are four independent scalar constraints. The restored state must have the same support. A full reverse event cannot be inferred by checking the support difference alone.

**EXACT conditional minimum.** Given the site and side, the marked event needs zero extra real amplitudes and zero stored label bits for inversion. The state itself identifies the label. This is the smallest possible auxiliary storage. The result excludes ties, unknown active sites, arbitrary inputs off the image and future event scheduling. It leaves the symmetric collision intact.

An explicit conservative input has $h=1,u=1,d=0$, all six neighbor amplitudes $-4$, and a single upper cap $(0,78,84)$ of amplitude $1$. Everything else is zero. The total support is $99$ on both sides. Both previously lost amplitudes are nonzero. This is an algebraic event test without a crossing claim.

### 3.2 A chain retraction on the complete carrier

For each label, define $S:C^+\to C^-$ with $ST=I$. Off the image the choice of $S$ is an extension for algebraic tests. Applying $S$ to arbitrary new states as an event would discard data.

Start with a chain map $R$ fixing common columns. Send the new edge $[a,b]$ to the mean of $[a,j]+[j,b]$ over equatorial vertices $j$. Send the internal triangle $[k,a,b]$ to the mean of $[k,a,j]+[k,j,b]$ over the same vertices, with degenerate simplices zero. Send each coherently oriented $P_k$ to $(U+D)/3$. Taking the signed boundaries cancels the shared edges and produces the corresponding averaged boundary. For the tops replace the equal split by the decoder with $p$ the mean of the two unmarked coefficients, also undoing the six neighbor increments. Let $J_k$ be the desired new top column minus $R_3P_k$. Then $\sum_k J_k=0$.

With $L_{fk}=[f:\partial P_k]$ on internal faces, put $Hf=\sum_k L_{fk}J_k/3$, zero elsewhere, and define $S=R+\partial H+H\partial$. The relation $L^\top L=3I-\mathbf1\mathbf1^\top$ gives exactly the desired top correction. Nilpotency gives the chain identity. The left inverse on tops, together with $\partial U=C_U-F$ and the common cap columns, gives the left inverse on $F$. All other common inputs are unchanged. Thus $TS$ is a projector of rank 2,640 in dimension 2,644.

**Verification.** The rational replay checks all six labels on the complete carrier, with 15,840 forward and 15,864 reverse boundary tests including vertices, 15,840 left-inverse tests and 450 local projector tests. See memory.py and memory_results.json. Scope is the one declared site in both directions.

## 4. When the inverse remains accessible during evolution

For slot zero and positive sign, rational elimination gives
$$
\operatorname{rank}\big[(I-TS)A_+T\big]=4.
$$
Four independent residual directions from local columns suffice, since the entire residual space has dimension four. A simple conserved input has amplitude one at vertex $84$ and one on the upper marker cap, all else zero. The new edge starts at zero with derivative $+1$. The trajectory immediately leaves every marked image. This rules out general invariance. Later intersections remain possible.

### A closed sector for the repeated test

Take $y=B_3 w$ and top coefficients $z$ in coherent orientations. Here $w$ is a tetrahedral potential defined modulo a constant. Put $K=B_3^\top B_3$. Since $B_2 B_3=0$, the face and top evolution is exactly

$$
w'=z,\quad z'=-Kw,\quad E(w,z)=w^\top K w+z^\top z.
$$

Both $w$ and $z$ transfer by the coherent top matrix $M=T_3$ or its retraction $S_3$ by commutation with the boundary. These maps preserve the constant potential mode. The implementation removes only the mean of $w$ when comparing representatives. It never centers $z$ or renormalizes the state. A development diagnostic initially compared potential offsets. Correcting that comparison changes no face or top amplitude.

Reflect the 600-cell through the hyperplane interchanging 0 and 78 and fixing 81 and both apices. On coherent scalar top coordinates use equality on reflection orbits. The incidence calculation checks this involution and its action on the two Laplacians. The invariant spaces have 330 top orbits on each side. The second and third slots agree, making slot zero the only possible unique marker. For either sign, $S_3 M=I$ and $M S_3$ averages the two unselected tops while fixing the rest. Hence the latter is identity here on both $w$ and $z$. Each transfer preserves the reflection sector. This gives an invariant domain on which later reverse events can be tested without projecting a state back to the image.

## 5. Two successive events with rigorous time bounds

Define $X=(w,z)$, with each top matrix acting on both entries. The signed balance functions for a fixed label are
$$
G_{-,\sigma}(X)=E_+(M_\sigma X)-E_-(X),\qquad
G_{+,\sigma}(X)=G_{-,\sigma}(S_{3,\sigma}X).
$$

The sign refers to the same old-to-new difference on both sides. On the reverse domain this equals the current support minus the restored support. Evaluate each derivative along its own branch flow at the two related states. For a form $G=w^\top D w+z^\top J z$, the derivative is $2z^\top D w-2(Kw)^\top Jz$.

An eligible event requires a unique matching label at a zero, a new-side state in the forward image, support equality and nonzero slopes on both sides. Use the first strictly later eligible crossing after each start or reset. The primary **inward** rule requires both slopes negative for $2\to3$ and both positive for $3\to2$. The **two-way** comparator, named simple in the code, accepts either sign of each nonzero derivative. Neither changes labels by interpolation. These choices were specified before the initial scans.

### Certified witness L42-1

After the initial screen, the expanded search found a local preparation
$$
w(0)=-e_{N_{U0}},\qquad z(0)=e_{N_{U1}}+e_{N_{U2}},\qquad E=4+2=6.
$$
Here $e_T$ is the indicator of one coherently oriented tetrahedron. The upper-sector trajectory is sufficient on its own. Adding the decoupled mode of §8 leaves the events unchanged. Both balance functions vanish at the starting instant. By convention no move is made at that boundary.

| Change in cell count | Sign at slot zero | Certified open bounds in $s$ | Incoming and outgoing slope signs |
|---|---:|---|---|
| $600\to601$ | $-1$ | $(0.69789612245127,\ 0.69789612245128)$ | $-,-$ |
| $601\to600$ | $+1$ | $(1.45856391773588,\ 1.45856391773590)$ | $+,+$ |

The bounds are outward decimal renderings of rational intervals. The signs change between the two labels because each event reads the current caps. At the second event the returned $N_{U1}$ coefficient is strictly below $-83/100$, compared with its initial $+1$. The original triangulation returns without recurrence of the state. Both policies take these first two events. A third event near $30.4967784$ is **NUMERICAL**.

### What the certificate proves

The replay in certify.py constructs integer incidences and twice the transfer matrices. It checks the integer conversion, $K=B_3^\top B_3$, reflection symmetry, the inverse, and the exact projector. It uses no eigensolver outputs for the enclosures. The scale for integer interval endpoints is $2^{112}$. Exact integer jets through degree 48 give Taylor polynomials for the components. On each leg of length below one, $|z_i|\le\sqrt{6}<3$ by support conservation. Thus $|w_i|\le4$ on leg one, at most 12 after transfer since $\|M\|_\infty\le3$, and at most 15 on leg two. Also $\|K\|_\infty\le8$. A common order-49 remainder bound is
$$
15\,8^{25}/49!.
$$
The carried component uncertainty grows by at most $\exp(8)<4096$ per leg. A product error is bounded by 32 times the component error for these ranges. The absolute coefficient sums propagate that bound into each quadratic form.

Outward Horner enclosures and interval subdivision exclude earlier positive zeros of both labels on each leg. At an exact initial zero a strict derivative sign excludes a second zero immediately after it. Opposite signs bracket each accepted zero, a strict derivative bound isolates it, and the other branch derivative and marker are checked throughout the bracket. The propagation to the next starting box includes root width, a component speed bound of 120, jump norm and integer rounding. The two legs used 193 and 228 accepted sign intervals. The full dyadic bounds, slopes, marker differences and returned coefficient bound are in certified.json. This is a constructor certificate on an exploratory preparation. It does not establish typicality.

## 6. Why one event rule reverses and the other fails

Let $\mathcal J(w,z)=(w,-z)$. This involution reverses the two fixed-carrier flows, commutes with the transfer on each branch, preserves the marker and guards, and reverses both slopes. In the complete chain space the corresponding involution is $(v,x,y,z)\mapsto(v,-x,y,-z)$. The reversal screen tests the face and top variables governing the events.

**EXACT NO-GO for the inward policy.** At the preparation of §5 the unique label is $(0,+1)$, the two states have support 6, and the old and new balance derivatives are exactly $2,4$. The code reversal.py obtains these with signed simplex boundaries and the full retraction, independently of the reduced root solver. After $\mathcal J$ they are $-2,-4$. Extend the old-side fixed flow by a sufficiently small positive and negative time about this point. The strict marker and nonzero slope ensure a unique selected zero in that neighborhood. The forward old-side rule ignores it. Reversing from the later point on the same old carrier **takes** the forward-to-new move at that interior zero. Thus exact inversion of a jump does not imply reversal of this event rule. This local argument avoids any decision about an event at an endpoint.

**DERIVED conditional reversibility of the two-way policy.** Restrict to a finite sequence of isolated regular events with inverse-image eligibility on both sides, one known site, and no tie or accumulation. Use open observation endpoints, or specify both one-sided states at an endpoint event. The selected eligible zeros on any fixed-flow interval are invariant under time reversal. A traversed interval has none in its interior, so reversing cannot add an earlier one. At its end the unique matching label is read again, both slopes remain nonzero, and the inverse jump returns the time-reversed prestate. Induct on the finite event sequence. This argument neither proves that all starting states generate finite regular histories nor provides a selection principle for the policy.

## 7. Numerical scope and controls

The original tests used $z=e_U,w=e_{N_{U0}}$ for A, the corresponding lower pair for B, $z=e_U,w=e_{N_{D0}}$ for C, and $z=e_U,w=0$ for the unmarked control. **No eligible event was detected in any of these four preparations under either rule on $[0,32]$.** The expanded test was declared after that result. It includes some original controls. Counts are labeled cases, with no sampling interpretation.

For the 72 local cases, index the indicators $U,D,N_{U0},N_{D0},N_{U1}+N_{U2},N_{D1}+N_{D2}$ from 0 through 5. Case Lij±1 means $z=e_i,w=\pm e_j$. The 16 extended cases G00 through G15 assign signs on the full reflection orbits using Python seed 504. Each of the 88 cases is run under both policies on the full closed dual complex. All times are formal generator times.

| Rule | Preparations | No move | One move | At least one return | Total moves | Most moves |
|---|---:|---:|---:|---:|---:|---:|
| Inward, local | 72 | 68 | 2 | 2 | 8 | 3 |
| Inward, extended | 16 | 1 | 2 | 13 | 44 | 5 |
| Two-way, local | 72 | 56 | 0 | 16 | 102 | 18 |
| Two-way, extended | 16 | 0 | 1 | 15 | 145 | 24 |

Each return in this table means at least two transitions. The smallest normalized face/top distance from the initial state over the recorded returns was about $0.68256$. Reversing a whole history is a separate test from asking whether the unreversed state recurs.

**Resolution amendment.** We used spectral propagation on each branch and bracketed root refinement for each sign, with a numerical starting-root exclusion of $10^{-9}$. Both slope magnitudes and the marker margin were screened at $10^{-10}E(0)$. The protocol required matching counts, labels and directions, disagreement in event times below $10^{-6}$ and normalized support and inverse errors below $10^{-8}$. The initial $1/64$ and $1/128$ scans disagreed for two cases under the two-way policy, L53+1 and G14. L42+1 also changed from 13 to 18 events upon refinement despite coarse agreement. The original outputs remain in sweep.json. At $1/256$ versus $1/512$ all 176 schedules passed. The largest event-time discrepancy was below $6.18\times10^{-12}$ and the largest checked normalized support or image error below $4.89\times10^{-15}$. The table uses fine.json. Agreement across two grids can miss closely spaced zeros. Only §5 has interval exclusion of missed events.

**Independent computational route, same constructor.** On eight selected runs, check_flow.py propagates the entire signed chain vector by sparse matrix exponentials between recorded transitions. It applies the full chain maps, including the separate scale mode of §8. Across all checked event sides and final states the maximum relative difference was below $4.01\times10^{-14}$. The maximum absolute discrepancy in edge support was below $1.48\times10^{-12}$. This comparison uses recorded event times. The reverse test rediscovers them starting only from the time-reversed final state.

**Endpoint amendment after exposure.** The first reversal screen counted a terminal event at a starting zero of the forward trajectory for L42-1 inward and L53+1 two-way. In G01 inward an extra reverse event instead corresponded to forward $s\simeq1.57211278$, with forward slopes around $79.72,25.03$. G08 inward returned via three interior events where five were expected. These failures need separate treatment.

In the expanded reversal screen, the same endpoint convention is applied at both ends. Forward events were all farther than $10^{-9}$ from the observation endpoints. For a reverse crossing in the terminal $10^{-9}$, the comparison uses the incoming state evolved to the endpoint without the terminal jump. This affected 3 inward and 11 two-way histories. This is an exploratory diagnostic amendment. All initial results are retained in check_flow_results.json for the eight original reversal checks.

| Reversal test | All 88 | At least one forward move | At least one forward return |
|---|---:|---:|---:|
| Inward | 62/88 | 4/19 | 2/15 |
| Two-way | 88/88 | 32/32 | 31/31 |

A pass requires reverse ordering with inverse directions and equal labels, times within $10^{-6}$, and normalized returned face/top distance below $10^{-8}$. Schedules were rediscovered at $1/512$. For the two-way rule the largest matched time error was below $9.61\times10^{-11}$ and the largest direct returned-state error was below $6.93\times10^{-12}$. The full classifications and mismatched schedules are in reversal_results.json. These checks concern the chosen preparations. The independent mathematical statements are in §6.

## 8. Consequence for the scale readout

Use $S_1=\|x\|^2$ on unique edges and the fixed convention $a_\star=a_0\sqrt{S_1/60}$ from v0.1 §§1,6 and v0.2 §5. Equal ownership across incident tetrahedra reproduces this sum. Summing unweighted per-cell copies could change the answer when the incidence counts change. The normalization is held fixed across the move. It is a candidate readout.

**EXACT upper bound.** Since each skew flow and every admitted jump preserves the same positive support, any finite sequence satisfies
$$
0\le a_\star\le a_0\sqrt{S_\mu(0)/60},\qquad a_0>0.
$$
This bound survives changes of chain dimension under these assumptions. It excludes unbounded growth. It permits finite growth, convergence and other bounded behavior. Boundedness alone supplies no recurrence theorem for the switched flow.

**EXACT matched control.** For the repeated tests $y=B_3w$ has $B_2y=0$. Add a separate gradient mode $x=B_1^\top\psi$ so $B_2^\top x=0$. The equations reduce to $\psi'=-v,\ v'=B_1B_1^\top\psi$. Let $X$ contain the doubled four-dimensional regular 600-cell vertex coordinates used in verify.py and put $q=(X_b-X_a)/2=(i,j,k,l)$. Choose
$$
\psi(0)=X(-j,i,-l,k)^\top,\qquad v(0)=X(-k,l,i,-j)^\top .
$$
The two profiles agree across the apices individually, are orthogonal to each other and each has squared norm 120. Both vertex Laplacians have eigenvalue $\lambda=12-6\phi$ on the pair, with $\phi=(1+\sqrt5)/2$. These equalities are checked exactly in $\mathbb Q(\sqrt5)$ by check_flow.py. The apex edge has zero amplitude throughout. The jump and its inverse leave the profiles unchanged, and the added sector cancels out of the balance guards. Solving the oscillator gives
$$
S_1(s)=120\left[\lambda\cos^2(\sqrt\lambda s)+\sin^2(\sqrt\lambda s)\right].
$$
This is identical to a trajectory without flips. The other test sector carries all event activity and no edge support. Hence there is no scale signal from these moves in this preparation. Without the added sector, $S_1=0$ identically. No general claim about coupled edge preparations follows.

**OPEN.** A native rule selecting a site or law, a nontrivial edge response, spatial volume, the clock-to-duration map, an energy conversion, vacuum pressure, and a Friedmann evolution law remain unestablished. Neither a change in tetrahedron count nor return of the old mesh settles any of them.

## 9. Reproduction and source register

Use Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0 for the recorded environment. Extract the package and run from its directory with assertions enabled.

~~~sh
python -m pip install -r requirements.txt
python replay.py
python replay.py --full
~~~

The default checks the SHA-256 manifest, repeats the full-chain rational algebra, the two-leg certificate and the signed reversal slopes, then checks the stored event counts. The full option reruns the scans, signed propagation and reversal classifications in a temporary directory. A grid or classification discrepancy is a replay discrepancy. Keep the input files and environment versions for comparison. Floating traces need not be byte-identical across different libraries.

| Artifact | Scope |
|---|---|
| protocol.md | Initial plan, SHA-256 be71b61862c5f346f7339695fbc2cbee5b739cb49fc7cded9a145267ec2a344b |
| exploration.md | Post-screen extension, SHA-256 23bd53e09c87ddd734a4da0c7bafc859249debaeb76007b8b44e5c81f7c43419 |
| memory.py, certify.py | Chain maps, collision, full-rank departure, rigorous two-event witness |
| evolution.py, sweep.py | Branch flow and event detection, initial and exploratory schedules |
| check_flow.py, reversal.py | Separate signed propagation, exact obstruction and exploratory reverse runs |
| ledger.csv | Versioned claim and dependency changes for this addendum |
| SHA256SUMS | Digests of all payload files except the manifest itself |

The protocol digests identify local records. There is no independent timestamp, blinded external test, non-constructor receipt, public release or change to a project registry.

### Project sources and dependencies

- [UD project portal](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/), edition consulted 18 December 2026, Papers I–III v1.1.1 and IV v0.1. The portal supplies the project context. This addendum supplies the new event policy.
- Supplied UD Coefficient Provenance Ledger v0.39, Q165–166 for unit support, Q169–173 for fixed-complex flow and Q177–179 for ownership, SHA-256 1281aa8454013fbbdbcf8ada07af0aefe81014003f25a27f3929ad43afffae63. CRL-2 subdivision proposal v1.0 §§1–5, SHA-256 8e9e8159fe2e5c4bdc234712e02db0151fc77f4a92c140372279a1e9717689a4.
- UD Cosmological Closure v0.4 §§1–3 and §5.2, joint map, optimum, conservation and ambiguity. Archive SHA-256 87150061c2f10e9a150c39a84cbd99f54a46200bff720374888259f39afd9337. Its original manifest was verified. The helpers verify.py, ensemble.py, reservoir.py, joint.py and events.py are preserved.
- UD Cosmological Closure v0.1 §§1 and 6, unique-edge convention and bound, archive SHA-256 aa0c2768ff9c7e5c1830b4077fe24a93b838a2f9f002bf372675a94699084241. Version 0.2 §§5–5.1, edge sectors and spectral controls, archive SHA-256 075f0ea092227c2cb9a4f20e1024f0cb13eeda44d171b21ea6dfeb26bc08e401. Its sectors.py supplies exact quadratic-field operations.
- UD [600-cell and Hopf-sector assessment v0.1, declared carriers](https://github.com/ud-tetra/UD/blob/2eeca91844a381b4ac2d5b604aaaf59e853eff0c/docs/UD_600Cell_Hopf_Sector_Assessment_v0.1.md) and [reduced dynamics v0.1 §1](https://github.com/ud-tetra/UD/blob/2eeca91844a381b4ac2d5b604aaaf59e853eff0c/docs/UD_600Cell_Reduced_Dynamics_v0.1.md).
- UD-Physics [state transport v0.1, rational forward map](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-state-transport/README.md) and [interface defect v0.1, dynamical obstruction and source selection](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-interface-defect/README.md). The extended patch and joint face column here change the hypotheses of the earlier obstruction.
- UD-Physics [symmetry transfer, obstruction and surviving channel](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-symmetry-transfer/README.md), [current metric, transverse obstruction](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-current-metric/README.md), and [trigger lift, rule and event domain](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-trigger-lift/README.md), all pinned to the revision in the links. A discrete invertible event neither supplies a continuous actuator nor establishes a native trigger.

**Decision.** Retain the marked decoder and certified return at their stated scope. Freeze global reversibility of the inward policy and any inference of expansion from repeated flips alone. The next discriminating tests are loss of reflection symmetry and a matched preparation in which the switch acts on the edge readout. Preserve the prior symmetric obstruction and all idle controls.
