# Which neighboring site moves first?

**Unified Dynamics · Cosmological closure v0.8 · 18 December 2026**  
**Research addendum to v0.7 §§3–8 and CC07-14 · Physical Promotion = 0**

**RESULT** — With the shared-cap identity rule and all 18 sites armed, seven of eight inherited preparations have one first destination. The reference has two. A separate state fixed by reflection has six first destinations, none fixed by that reflection. Any deterministic rule required to choose one of them must break this symmetry or use more information.

**EXACT under the specified model** — Simultaneous contacts have measure zero in the full incoming chain space. Symmetric preparations can lie in that exceptional set. Geometry alone leaves 16 inequivalent ways to transport the signs of the two boundary pairs. Every one reverses both pairs along the same four-link loop. Four constructed event tests distinguish the 16 choices.

**Scope** — The calculations concern a finite system with one active replacement and 601 tetrahedra. Support is conserved. These results supply no net cell birth, stress tensor, pressure law, proper duration, spatial scale or cosmological evolution equation. They do not change the physical claim boundary.

| Question | Decision | Evidence |
|---|---|---|
| Does a fixed rule select a site without a preselected destination? | **DERIVED**, whenever the earliest eligible site is unique | §§1–3, interval exclusions |
| Must it always select one? | **NO-GO** for a total deterministic equivariant choice among earliest sites | §4, signed state fixed by reflection |
| Can passive site frames remove the shared-cap signs? | **NO-GO** within the stated class | §§5–6, explicit closed product |
| Which sign rule is native? | **OPEN** | §7 gives separating tests and no preference |
| Does this establish persistent migration? | **OPEN** | Two certified pulse transitions, finite horizon |

## 1. State, geometry and event policy

The old complex is the oriented regular 600-cell boundary with simplex counts $(120,720,1200,600)$. A **site** $X$ is one of its original 1,200 triangles. The two tetrahedra incident to $X$ are its core. Their other six faces are its caps. Replace the core by three tetrahedra around the opposite apex edge. Write $C_X$ for the real chain space of this complex. It has 2,644 coordinates, in grades $(120,721,1202,601)$. The old space $C$ has 2,640. Use one coefficient per oriented simplex in ascending vertex order. The boundary of an ordered simplex has alternating signs.

Two sites are linked when their cores are disjoint and share a cap. At the active site $A=(0,78,81)$ the apex pair is $(84,87)$. There are three choices through each of six caps. Each transfer replaces one active site by another in a single map. All 18 tests use the same incoming state. The process has no external boundary and no persistent auxiliary register.

For $y\in C_X$ use the Q165 support $S_\mu=\|y\|_2^2$ and Q169 flow
$$
y'=A_Xy,\qquad A_X=\partial_X-\partial_X^\top .
$$
Time denotes the formal generator parameter. The matrix is skew, so the incoming trajectory is $e^{tA_X}y_0$ until the first accepted jump. The convention, initial entry and face orientations follow v0.7 §§1, 4 and 5.

### 1.1 Site chart

For each of the three sorted equatorial edges compute the upper minus lower squared cap coefficient $d_i$ using sorted apices. Put $q_i=3d_i-\sum_j d_j$. The marker $\ell=(i,\sigma)$ is the unique maximizer of $|q_i|$ with $\sigma=\operatorname{sgn}q_i$. Tied maxima disable that marker. A marker tie differs from two distinct sites simultaneously having valid markers and zero defects.

Use the v0.7 §§1–2 chart $U_{X,\ell}:C\oplus M\to C_X$ in the cyclic convention of §5. The real four-coordinate chain $M$ has ordered basis $(E,Q,V,H)$ of grades $(1,2,2,3)$, boundary $Q\mapsto E,\ H\mapsto V$, and metric $W=\operatorname{diag}(15,3,18,6)$. To specify the map, take coherent old tops $U,D$ with boundaries $C_U-F,F-C_D$ on the two caps and old triangle $F$. Put $P_i$ for each moving top and $N_{Ui},N_{Di}$ for its two cap neighbors, all coherently oriented. Define
$$
L_i=P_i+N_{Ui}+N_{Di},\quad P=\sum_rP_r,\qquad
Z=\tfrac12\left(\sum_r N_{Dr}-\sum_r N_{Ur}+\sigma L_i\right).
$$
The old part $T$ fixes every common column. Its exceptions are
$$
TU=P/2+Z,\quad TD=P/2-Z,\quad TF=(C_U+C_D)/2-\partial Z.
$$
For sorted apices $a,b$ the additional columns are $Q=\sum_{r\in F}[r,a,b]$, $E=\partial Q$, $H=L_{i+1}-L_{i+2}$ with indices modulo three, and $V=\partial H$. Thus $U_{X,\ell}(c,m)=Tc+Km$. The symbol $U$ for the old upper top occurs only in the column formula. The inverse on the seven exceptional rows is implemented in interface.py, chart, with the cyclic and cap factors applied in certify_extension.py, sitechart. The cap coefficients of the site's own chart agree with those of $c$.

### 1.2 Neighboring transfer

On an undirected link $e=XY$, put $s_{X,e}=+1$ if the first apex of $X$ is on the shared cap, and $-1$ otherwise. Define $\tau_e=s_{X,e}s_{Y,e}$. The two extra signs $o_{e,1},o_{e,2}$ are measured in the shared-cap frames. In fixed cyclic site frames set
$$
D_e=\operatorname{diag}(\tau_e o_{e,1},\tau_e o_{e,1},
                         \tau_e o_{e,2},\tau_e o_{e,2}),\qquad
J_{XY}=U_{Y,\ell_Y}(I_C\oplus D_e)U_{X,\ell_X}^{-1}.
$$
Read the current marker, decode to $(c,m)$, then read the destination marker on $c$. Reversing the map recovers both labels. The primary convention is $o_e=(+,+)$ on every edge. The other choices are separate candidate laws.

For fixed labels write $G=J_{XY}^\top J_{XY}-I$. An eligible time has both markers strict and
$$
g=y^\top Gy=0,\qquad 2y^\top GA_Xy\ne0,\qquad
2y^\top GJ_{XY}^{-1}A_YJ_{XY}y\ne0.
$$
Both directions of crossing are eligible. At a valid jump $y^+=J_{XY}y^-$, hence support is conserved without rescaling. The protocol excludes the starting root and takes the first strictly later eligible time across all links. If multiple sites qualify then, report the whole set and stop that path. No rule for selecting or waiting through a tie is assumed. Running the 18 tests on separate copies up to first contact is exactly equivalent to simultaneous arming, since there is only one undisturbed incoming trajectory.

## 2. Joint first events

### 2.1 Inputs

As in v0.7 §4, the old high preparation before entry is $w=-e_{N_{U0}}$, $z=e_{N_{U1}}+e_{N_{U2}}$, $y_2=\partial_3w$ in coherent top orientations. Use the certified v0.5 L42-1 entry with label $(0,-1)$, and reset elapsed time to zero immediately after it. The lower component at entry is $x=\partial_1^\top(e_0-e_{78})$. The reference has $v=0$. The pulse adds $v=e_{87}-e_{84}$. The other six inputs keep $v=0$ and perturb $z$ by $\epsilon(e_{N_{U1}}-e_{N_{U2}})$ at entry. These preparations are controls, with no claim that an autonomous process produces them.

**EXACT conditional.** The displayed times are decimal summaries of dyadic root brackets. The last column gives a conservative lower bound on the delay to any competitor along the hypothetical unbroken incoming flow. After a jump the flow changes.

| Preparation | First site or sites for identity signs | Time, rounded | Competitor delay exceeds |
|---|---|---:|---:|
| Reference | $(80,81,87)$ and $(81,87,116)$ | 0.708179631 | Exact tie |
| Pulse | $(78,86,87)$ | 0.713535286 | $1/25$ |
| $-1/16$ | $(80,81,87)$ | 0.705158317 | $1/250$ |
| $+1/16$ | $(81,87,116)$ | 0.705158317 | $1/250$ |
| $-1/256$ | $(80,81,87)$ | 0.707992222 | $1/6000$ |
| $+1/256$ | $(81,87,116)$ | 0.707992222 | $1/6000$ |
| $-1/4096$ | $(80,81,87)$ | 0.708167922 | $1/50000$ |
| $+1/4096$ | $(81,87,116)$ | 0.708167922 | $1/50000$ |

**Exact equality of the reference pair.** Let $P$ be the signed simplex action of the reflection exchanging 0 and 78, fixing 81 and both apices. It preserves both complexes and commutes with the boundary and its transpose. It sends the initial coherent $w,z$ and the lower gradient to their negatives. The entry map at slot zero is equivariant. Therefore $Py(t)=-y(t)$ for the reference. Both marker intensities and the quadratic guards are even in $y$. The shared-cap maps intertwine this reflection with the corresponding relabeled destination maps. The two reflected guards agree for the whole trajectory, including the eligibility tests. Since the two isolated first roots are mapped to one another, they coincide exactly. The signed odd perturbation is fixed by $P$, so changing the sign of $\epsilon$ exchanges the histories up to overall sign. The pulse breaks this relation. These statements are checked on source chains, incidence columns and 1,512 exceptional chart columns in witness.py.

### 2.2 Sign sensitivity and the inherited inputs

Classify a link by $h=|X\cap Y|$ for the original **triangles**, equal to 1 or 2. For each of the four uniform pair choices we certified all eight first competitions. For every choice and preparation, all six class-2 sites were separately excluded throughout $[0,3/4]$. All winning brackets end before $3/4$ and all winners have class 1. The class-2 exclusions can therefore be combined with any class-1 choice. The same statement covers the 16 geometry-only rules of §5 with no new trajectories before the first event.

| Change at class 1 | Input | New first destination | Rounded time |
|---|---|---|---:|
| Reverse the $(E,Q)$ pair only | Pulse | $(0,86,87)$ | 0.696304383 |
| Reverse the $(V,H)$ pair only | $-1/16$ | $(0,80,87)$ | 0.705240630 |
| Reverse the $(V,H)$ pair only | $-1/256$ | $(0,80,87)$ | 0.708078091 |
| Reverse the $(V,H)$ pair only | $-1/4096$ | $(81,87,116)$ | 0.708173960 |

The reflected controls exchange under $P$. All 16 rules retain the reference tie and give seven unique first choices. Their identity as site predictions can differ. The sign changes here keep the site charts fixed. A passive change of basis must also transform the charts.

### 2.3 Re-arm all sites after the ordinary pulse

**EXACT conditional, exploratory extension.** Under identity relative signs the pulse with support $6+26+2=34$ follows the unique two-event path

$$
(0,78,81)\ \longrightarrow\ (78,86,87)\ \longrightarrow\ (79,86,87).
$$

| Transfer | Elapsed generator time, outward bounds | Source and destination markers |
|---|---|---|
| First | $(0.7135352858,0.7135352860)$ | $(0,+1),(0,+1)$ |
| Second | $(0.8070685675,0.8070685676)$ | $(2,-1),(2,+1)$ |

The second dwell lies in $(0.0935332816,0.0935332817)$. The source marker is read again. The four coordinates in that second shared-cap frame lie in $(0.1313906103,0.1313906104)$, $(0.0218272983,0.0218272984)$, $(-0.0099722021,-0.0099722020)$, $(0.0149188728,0.0149188729)$, respectively. Their standalone weighted norm squared lies in $(0.2635071233,0.2635071235)$. This quantity is not an additive energy on the ordinary chain space.

**Amendment v0.8-A.** CC07-12 remains valid for the single armed pair with $(0,80,81)$, whose pulse crossing was later at $0.776381306\ldots$. The competing process leaves A before that crossing. Reusing the v0.7 paired return time as a network prediction is frozen. No recurrence or long-run behavior follows from two transfers.

## 3. Uniqueness almost everywhere before the first event

**DERIVED theorem.** Fix the active site and the signed transfer charts above. In the full 2,644-dimensional real input space the initial states producing any simultaneous guard zeros for two different neighbors along the undisturbed flow form a Lebesgue-null set. Consequently, outside that set, if an eligible first event exists, its destination is unique. The theorem does not guarantee an event, and it does not assign probabilities to states prepared on a smaller subspace.

**Proof.** Fix two distinct neighbors $B,D$ and a consistent source label and two destination labels. Write the incoming state as $w+u e_{F_B}+v e_{F_D}$, where $w$ has zero values in those two rows. The source inverse fixes both old triangles, since neither is $F_A$. In the map to $B$, only the $F_B$ column changes out of the two. The opposite statement holds at $D$. Neither column carries an auxiliary coefficient before transport. Directly from §1.1, $\|T_BF_B\|^2-1=\|T_DF_D\|^2-1=\alpha=11/2$. Each cross coefficient $\beta=(T_BF_B)_{F_D}$ and $\gamma=(T_DF_D)_{F_B}$ has absolute value at most one. The code checks the column norms and all $\binom{18}{2}6^2=5508$ destination label comparisons. Signed directions of the auxiliary pairs cannot change these entries.

For fixed $w$, the two defects are quadratics of the form
$$
g_B=\alpha u^2+c(v)u+d(v),\qquad g_D=a(v)u+b(v).
$$
Here $c,a$ have linear coefficients $2\beta,2\gamma$, respectively, $d$ is at most linear, and $b$ has quadratic coefficient $\alpha$. All coefficients are polynomial in $w$. Every joint zero satisfies
$$
R(v)=\alpha b(v)^2-c(v)b(v)a(v)+d(v)a(v)^2=0 .
$$
There is no division by a possibly vanishing coefficient. The quartic leading coefficient is $\alpha(\alpha^2-4\beta\gamma)>0$. Hence at most four $v$ values and at most two $u$ values per $v$ are possible for each $w$.

To include continuous time, first consider the joint contact states. On the stratum where $v$ has multiplicity $j$, the equation $\partial_v^{j-1}R=0$ has nonzero derivative in $v$ at that root. Locally it expresses $v$ as a smooth function of $w$ on a graph containing that stratum. Applying the same argument in $u$ to $g_B$ covers its simple and double roots. Countably many such local charts suffice by second countability, and the joint set lies in smooth graphs of dimension at most 2,642. Pulling these graphs back by $e^{-tA_X}$ adds at most one dimension. A smooth image of dimension at most 2,643 has zero 2,644-dimensional volume, as can be seen by covering compact parameter boxes with cubes and using local Lipschitz bounds. A countable union of time boxes and the finite union over site and label pairs are still null. Marker and slope tests can only remove points. This proves the claim.

For each fixed-label guard along the incoming orbit, analyticity makes its zeros isolated unless it vanishes identically. An identically zero guard has zero incoming derivative and is ineligible. This also rules out an accumulation of eligible times on one unchanged finite leg. Repeated changes of carrier require a separate argument. This proof supplies no lower bound on dwell times over infinitely many jumps.

## 4. Why a universal single-site choice fails

**EXACT counterexample.** The reference in §2 is invariant only up to an overall sign. To avoid assuming that an arbitrary selector ignores that sign, construct a second state invariant as a signed chain. In the frame of the cap $(0,81,87)$ use
$$
c=e_{(0,81,87)}+e_{(78,81,87)},\qquad m=(1,2,3,4),\qquad y=U^{\rm cap}_{A,(0,+1)}(c,m).
$$
Here $U^{\rm cap}$ includes the apex sign at that cap. Direct signed permutation gives $Py=y$. Its support is $2+15+12+162+96=287$. At the event the six eligible sites form precisely these three reflected pairs.

| Site | Reflection | Incoming and outgoing slopes for identity signs |
|---|---|---|
| $(0,80,81)$ | $(78,81,116)$ | $(38,-4)$ |
| $(0,80,87)$ | $(78,87,116)$ | $(28,50)$ |
| $(80,81,87)$ | $(81,87,116)$ | $(78,-14)$ |

All six preserve support with nonzero derivatives for all four relative sign pairs on their respective links. The other 12 have no strict destination marker. Section 7.2 gives a positive preceding interval with no earlier event. This is a first-arrival counterexample even though a zero at the starting instant is excluded.

**NO-GO.** Suppose a total deterministic selector must choose exactly one earliest destination, and commutes with all relabelings preserving the model. The reflection fixes the active site and the entire incoming history of this state. Equivariance requires the chosen destination to be fixed by that reflection. None of the six is fixed. This is impossible, including for every geometry-only sign rule of §5. A rule allowed to abstain, return an orbit of choices, use extra symmetry-breaking history or randomize has changed the assumptions. The no-go does not select any of those alternatives.

## 5. Which transport signs are equivalent?

### 5.1 Exact graph and scope of the classification

The site graph has 1,200 vertices and degree 18. It is connected with 10,800 undirected links and cycle rank $10800-1200+1=9601$. The first construction traverses each core's six neighboring tetrahedra. The second starts with a cap and takes one of three other faces on each of its two incident tetrahedra. It obtains nine links per cap, with no duplicates. The two constructions agree on every link, shared cap and sign.

We classify rules depending only on the original complex with an undirected marked link, covariant under its full simplicial automorphism group, with no extra state, history or distinguished orientation. Reflections through perpendicular bisectors of the nine distinct edges in the two reference tetrahedra are checked on all vertex and simplex sets using exact arithmetic in $\mathbb Q(\sqrt5)$. The subgroup they generate reaches all sites and has two link orbits of sizes 7,200 and 3,600. The invariant $h=|X\cap Y|$ separates them. Thus the full group cannot merge them. Each site has 12 links of class 1 and six of class 2.

In the shared-cap frames a real graded isometry of $M$ commuting with its boundary acts by one sign on each pair. Grades 1 and 3 are one-dimensional, so $E$ and $H$ can only acquire signs. Commutation fixes $V=\partial H$ with the sign of $H$. Orthogonality to $V$ forces $Q$ onto its own line. Then $\partial Q=E$ fixes its sign. Conversely every such pair of signs works. The v0.7-A frames absorb apex and slot relabelings. Each of the two independent signs can now be chosen on each of the two link orbits, giving $2^4=16$ rules. This count excludes changes to the old chain block, the metric, or the stipulated class of maps.

### 5.2 Loop invariant and frame criterion

Use cyclic charts fixed at each site, with labels fixed while composing the algebraic maps. For a closed walk $L$ the intermediate charts cancel and the sign on pair $r$ is
$$
H_r(L)=\prod_{e\in L}\tau_e o_{e,r}
=(-1)^{b(L)}o_{1,r}^{n_1(L)}o_{2,r}^{n_2(L)}.
$$
Here $b(L)$ counts visits at which incoming and outgoing caps use different apex sides of that site. The integers $n_h$ count class-$h$ links, with repetitions. The formula follows by pairing the two factors $s_{X,e}$ at each visit. A local passive frame change multiplies each incident sign by a site sign at both endpoints, which cancels in any closed product.

Conversely, if two sign assignments have equal products on every fundamental cycle of a spanning tree, form their linkwise ratio. Start with site sign $+1$ at the root and propagate that ratio along the tree. Every tree ratio is then the product of its endpoint signs. The cycle conditions give the same result on the remaining links. This proves equivalence under site frame changes, separately for each pair. The charts must be transformed as well for a passive change. Altering the connection with the charts fixed can alter the actual motion.

| Relative signs on classes 1 and 2 for one pair | Negative fundamental cycles in the recorded tree |
|---|---:|
| $(+,+)$ | 4,366 |
| $(+,-)$ | 4,938 |
| $(-,+)$ | 3,880 |
| $(-,-)$ | 4,964 |

The tree uses breadth-first traversal from A with sorted neighbors. Counts depend on this tree. The test compares full sign patterns in the same tree. The parity triples $(b,n_1,n_2)\bmod2$ realize all eight possibilities. Cycles with parities $(0,1,0)$ and $(0,0,1)$ distinguish the two choices for each pair. The two-pair rules therefore form **16 inequivalent classes** even after arbitrary site sign changes. General link assignments without geometric covariance are a much larger problem.

## 6. A shortest negative loop with balanced maps

For identity signs all 7,200 triangles have positive product. A backtrack always has positive product. The following square has parity $(1,0,0)$, so every one of the 16 rules reverses both pairs on it. In particular it is a shortest negative loop for identity signs.

| Source | Destination | Shared cap | $h$ | $\tau_e$ | Two slopes for identity signs |
|---|---|---|---:|---:|---|
| $(0,78,81)$ | $(0,77,81)$ | $(0,81,84)$ | 2 | $-1$ | $(-14,10)$ |
| $(0,77,81)$ | $(0,76,77)$ | $(0,77,84)$ | 2 | $-1$ | $(24,-20)$ |
| $(0,76,77)$ | $(0,83,84)$ | $(0,76,84)$ | 1 | $+1$ | $(10,-4)$ |
| $(0,83,84)$ | $(0,78,81)$ | $(0,78,84)$ | 1 | $-1$ | $(-26,22)$ |

Take a common $c$ with unit coefficients on $(0,76,84),(0,81,84),(77,80,114),(76,77,106)$ only. Start with $m=(1,2,3,4)$ in cyclic site frames. The successive strict markers are $(1,+1),(1,-1),(0,+1),(1,+1)$. For identity signs each map is balanced at support $4+285=289$ and invertible, with the displayed nonzero slopes. The final decoded state is $(c,-m)$, and the squared change in the initial chart is $4\cdot285=1140$. Direct multiplication in the signed simplex spaces gives the same final state for all 16 rules.

**Scope limit.** This is a closed composition of maps. The slope and balance tests concern the individual arrows for identity signs. An autonomous loop would require positive intervening dwells, evolving markers and first-place competition at every step. None is asserted for this square. In particular the sign reversal does not prove an orbit with a period of two circuits.

## 7. Four exact binary tests for the remaining sign choices

### 7.1 Constructed probes

**DERIVED, post-exposure diagnostic.** Use the cap $g=(0,81,87)$ and the active chart based on that cap. Set $m=(1,2,3,1)$ and
$$
c=e_g+e_{(0,84)}+H_{\rm test},\qquad y=U^{\rm cap}_{A,(1,-1)}(c,m).
$$
Each $H_{\rm test}$ below denotes a single signed simplex coefficient. Its use does not add any coordinate to the carrier.

| Link class | Target | Pair tested | $H_{\rm test}$ |
|---|---|---|---|
| 1 | $(0,80,87)$ | $(E,Q)$ | $-e_{(79,80)}$ |
| 1 | $(0,80,87)$ | $(V,H)$ | $+e_{(0,79,80,85)}$ |
| 2 | $(0,80,81)$ | $(E,Q)$ | $+e_{(0,77)}$ |
| 2 | $(0,80,81)$ | $(V,H)$ | $+e_{(0,77,80,85)}$ |

The common direct-sum stock is $3+195=198$. The old edge $(0,84)$ has inner product $-1$ with A's added columns weighted by $m$. The test increment is orthogonal to those columns. Thus $\|y\|^2=196$. At the target the old edge has zero inner product, and the test increment has inner product $-o_{h,r}$ with the transported columns. The relevant old columns are common inclusions. The exact difference is
$$
g_{\rm target}=2(1-o_{h,r})\in\{0,4\}.
$$
Two other sites through this cap have defect 2, and 15 have no strict marker at contact. For every balanced target the two derivatives are nonzero. An event at the test endpoint therefore reads $+1$ and its absence reads $-1$. The four outputs realize all 16 binary words. Four binary outputs are minimal for discriminating 16 alternatives, since three yield at most eight words.

The probes were **designed after exposure** using the chart entries. Earlier trial increments sometimes had zero derivatives. Those cases fail the strict rule. The final examples are witnesses of distinguishability only. They provide no experimental sign, no preference among the 16 rules and no claim that the states are prepared naturally.

### 7.2 Positive pre-event window

For each of the four probes and the six-way state, start on A at $e^{-\delta A_A}y$ and evolve for $\delta=2^{-48}$ formal units. This explicitly prevents a root at the initial time from being counted as an arrival. The window is a conservative proof device. No physical duration is inferred.

All five endpoint vectors are integral and have squared norm at most 287. The tripled centered marker components used in §1.1 have strict nonzero integer values on the two slots required to certify A. Their derivatives have absolute value at most $4\cdot13\cdot287$, since the diagonal quadratic coefficient norm is at most 2 and $\|A_A\|\le13$. Hence the source marker stays fixed. Allow **all** destination labels. For each state there are $18\cdot6\cdot4=432$ fixed quadratics. Direct rational products give $\|G\|\le1+\|U_Y\|_F^2\|U_X^{-1}\|_F^2<2^{24}$, where the sign action has Euclidean norm one. The product rule and skew flow yield
$$
|g^{(k+1)}(t)|\le287\cdot 26^{k+1}2^{24}.
$$
For each quadratic, the first nonzero endpoint derivative has order $k=0$ or $1$. Among all 2,160 checks the minimum of $|g^{(k)}(0)|/(287\cdot26^{k+1}2^{24})$ is $1/1627490615296>2^{-48}$, taking the endpoint as local time zero. A nonzero endpoint value keeps its sign, or a simple endpoint zero has a strictly signed derivative throughout the interval. There can be no earlier guard zero in the window. The exact counts are in window.json. This argument covers all 16 rules, regardless of the other links' signs.

## 8. Verification and limits

### 8.1 First-event certificates

The base preparation is recomputed from the v0.5 integer entry and reverse certificates as in v0.7 §7.1. For each fixed site and label pair the code constructs the exact rational quadratic, retaining shared-row cross terms. For ordinary carriers every signed generator has maximum absolute row sum at most 13 and is skew. The dyadic scale is $S=2^{112}$. A degree-96 Taylor expansion over intervals of length at most one has component remainder bounded by $7\cdot13^{97}/97!<1/S$ for these centers of norm below 7. The code includes coefficient flooring, outward Horner rounding, truncation and the input enclosure. An input component error at most $e/S$ has norm at most $52e/S$ since $2644<52^2$. The five larger constructed states in §7.2 use a separate direct derivative bound.

For each first event the code brackets opposite endpoint signs, enforces the strict markers throughout the bracket and bounds both flow derivatives away from zero. Recursive interval subdivision excludes every earlier label combination by marker incompatibility or a strict guard sign. For a unique winner the code proves a second candidate's root and excludes all remaining candidates through at least its lower bracket endpoint. For the exact tie, the other 16 candidates are excluded through the upper endpoints and the equality follows by symmetry. For the second pulse jump all 17 competitors are excluded through the upper endpoint. At the start of that dwell the inverse edge has a known zero by the preceding exact transfer. A strict derivative on the initial box excludes any immediate additional root. The first bracket is bisected 27 more times, and the whole mapped state enclosure feeds the second calculation. The total time bracket includes both dwell uncertainties.

### 8.2 Numerical checks and evidence status

The exploratory time steps $1/256$ and $1/512$ use the v0.7 §7.2 search, including the $10^{-9}$ starting-time cutoff and a marker and slope threshold of $10^{-10}$ times support. The agreement threshold is $10^{-6}$ in time and $10^{-8}$ for normalized support and round-trip error. Both grids agreed on all 576 first searches across 18 sites, eight inputs and four uniform sign choices through one generator unit. There were 240 detections. Maximum time discrepancy was below $3\cdot10^{-15}$, and maximum normalized support or inverse error below $5\cdot10^{-16}$ on that run. The numerical re-arming search checked 18 sites over two further units, using a sparse matrix exponential for the incoming state at the first recorded time. Those scans supply bracket seeds. The integer proofs determine the event conclusions. A delay bound is a property of the unbroken continuation, and a missing numerical detection alone is never a proof of absence.

**Protocol and amendments.** The local plan digest is 5fe51648e7b735a9111c7d033e68caad93fdcadc1617e920e28bc74d225374ff. The v0.7 results were already known. Exploratory extensions after the joint screen include the second pulse event, general null-set argument, six-way state, explicit square, global orbit proof, $3/4$ class-2 exclusion and four constructed probes. They have checkable mathematical statements. No independent timestamp, external adversarial review, blinded run, public posting or registry promotion is claimed.

### 8.3 Reproduction

Extract the ZIP and run the following commands from its top-level directory with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. Keep Python assertions enabled.

~~~sh
python -m pip install -r requirements.txt
python replay.py
python replay.py --full
~~~

The default verifies the payload hashes, then runs the entry proof, graph, symmetry and exact event calculations in a fresh directory. The full run also repeats both numerical searches and compares labels, eligibility and time tolerances. The proof comparison uses the archived dyadic bracket seeds for identical endpoints across numerical libraries. Any changed classification should be disclosed. Inherited modules are dependencies for this replay, not standalone v0.7 releases.

| Artifact | Purpose |
|---|---|
| protocol.md, protocol.sha256, parent.sha256 | Local plan and unchanged parent payload digests |
| search.py, search.json, competition.py, competition.json | Numerical seeds and certified first competitions |
| continuation.py, second.json, secondproof.py, secondproof.json | Pulse re-arming and propagated enclosure |
| holonomy.py, orbits.py and corresponding JSON | Two graph constructions, loop products and exact orbits |
| witness.py, witness.json | Reflection, guard coefficients, six-way state and balanced square |
| probes.py, window.py and corresponding JSON | Four sign diagnostics and proof of first arrival |
| ledger.csv, replay.py, SHA256SUMS | Scope decisions, reproducibility and integrity |

## 9. Source register and next question

- **UD Cosmological Closure v0.7**, §§1–5, 6, 7.1–7.2 and 8, ledger CC07-08 and CC07-11 through CC07-15. ZIP SHA-256 273cfccb531eb93f362111ede663e14c20dafde87f44182e7f055d2aeb332676. All 37 parent manifest entries passed. Eighteen inherited files are recorded in parent.sha256. The prior archive is preserved.
- **UD Cosmological Closure v0.6**, §§1–6, ZIP SHA-256 459dcc892408d21a17db6dd7e22be335f7899c3495287a98898f4ccf9d2ab166, and **v0.5**, §§1–6, ZIP SHA-256 e72f26b179ea1ed36480d906156c5c0e39d2b20507c32231442bb9db014a5e3b, as recorded in v0.7 §9. The executable entry dependencies are included here.
- **UD Coefficient Provenance Ledger v0.39**, supplied copy, Q165–166 and Q169–173, SHA-256 1281aa8454013fbbdbcf8ada07af0aefe81014003f25a27f3929ad43afffae63. **CRL-2 subdivision proposal v1.0**, §§1–2, SHA-256 8e9e8159fe2e5c4bdc234712e02db0151fc77f4a92c140372279a1e9717689a4. The extra event and sign laws here are candidates.
- [UD portal, current edition](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/), checked 18 December 2026, Papers I–III v1.1.1 and IV v0.1. Background references pinned by v0.7 §9 include [UD 600-cell assessment v0.1, declared carriers](https://github.com/ud-tetra/UD/blob/2eeca91844a381b4ac2d5b604aaaf59e853eff0c/docs/UD_600Cell_Hopf_Sector_Assessment_v0.1.md), [reduced dynamics v0.1 §1](https://github.com/ud-tetra/UD/blob/2eeca91844a381b4ac2d5b604aaaf59e853eff0c/docs/UD_600Cell_Reduced_Dynamics_v0.1.md), [UD-Physics interface defect v0.1](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-interface-defect/README.md) and [symmetry transfer](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-symmetry-transfer/README.md). The v0.8 conclusions are derived here.

**Next question.** Can the original signed incidence and cap currents supply a transport criterion independent of the four test outcomes? Freeze the criterion before applying it to the two link orbits. In parallel, test whether tied successors give the same future relabeling-invariant observables on the quotient by the full incoming state's stabilizer. If a tie has multiple inequivalent continuations, preserve that ambiguity.
