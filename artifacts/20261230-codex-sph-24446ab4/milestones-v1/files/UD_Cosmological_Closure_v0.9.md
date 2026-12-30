# Can local currents select the sign and resolve a tie?

**Unified Dynamics · Cosmological closure v0.9 · 18 December 2026**  
**Development addendum to v0.8 CC08-05, CC08-07 and CC08-11 · Physical Promotion = 0**

**RESULT — The two ambiguities have different causes.** The shared cap preserves two aggregate currents for every sign choice. Even matching all five individual currents at a unique first transfer leaves four local choices on two explicit inputs. A second obstruction concerns the destination. A six-way tie produces different edge-support rates from the same incoming state under every one of the 16 geometry-only sign rules.

| Question | Finding | Status |
|---|---|---|
| Do the inherited incidence and current identities imply one transport rule? | All 16 remain compatible with those identities | **NO-GO** for unique inference |
| Does requiring every cap channel to match resolve it? | Four local solutions on one input per link class and none on another prescribed link | **EXACT counterexamples** |
| Can the hidden sign be read somewhere else? | Two internal faces and the cap rate distinguish all four local choices on the constructed probes | **DERIVED diagnostic** |
| Is the reference tie observable? | The two branches agree for observables even under overall sign. A signed vertex sum separates them | **EXACT conditional** |
| Does removing symmetry resolve the six-way tie? | At least two distinct edge-support histories survive under all 16 rules | **NO-GO** for a unique projected history |
| Is a physical sign, branch weight or expansion equation established? | No | **OPEN** |

## 1. Scope, state and orientation

The carrier, event policy and input preparations are those of v0.8 §§1–5. The original boundary of the 600-cell has chain counts $(120,720,1200,600)$. A site $X$ is an original triangular face. Its two incident tetrahedra form its core. The six remaining faces of those tetrahedra are its caps. Replacing the two core tetrahedra with three around the opposite apex edge gives the active complex with counts $(120,721,1202,601)$. Two sites are neighbors if their disjoint cores meet across a cap. The 18 neighbors of the initial site $A=(0,78,81)$ are all armed.

Use real chains $u=(v,x,y,z)$ in grades zero through three, with one ascending oriented basis element per simplex, and unit weights. Between transfers,
$$
\dot u=L_X u,\quad L_X=B-B^\top,\quad B=B_1+B_2+B_3,\quad
S_\mu=\|u\|^2,\quad S_k=\|u_k\|^2 .
$$
Here $B_k$ lowers degree by the signed boundary. The dot denotes formal generator time. Skew symmetry conserves $S_\mu$ during a dwell.

**Convention amendment v0.9-A.** The supplied v0.39 ledger Q171–172 writes the top rate as positive incoming $J_{23}$ and the face rate as $J_{12}-J_{23}$. With the same signed boundary entries, v0.5 §1 and v0.8 §1 use the opposite time orientation. We keep their trajectory direction. Define signed products on a cap $g$ by
$$
j_{12,e}=2(B_2)_{eg}x_e y_g,\qquad
j_{23,t}=2(B_3)_{gt}y_g z_t .
$$
Then
$$
\frac{d}{dt}y_g^2=\sum_{t\supset g}j_{23,t}-\sum_{e\subset g}j_{12,e},
\qquad
\frac{d}{dt}z_t^2=-\sum_{g\subset t}j_{23,t}.
$$
To use the ledger's inflow arrows with this time direction, negate both current vectors. This bookkeeping leaves all matching, squared mismatch and equivalence tests unchanged. No earlier trajectory has been reversed.

### 1.1 Transfer rule under test

At each site order the three equatorial edges lexicographically. Form three upper-minus-lower differences $d_i$ of squared cap amplitudes, using sorted apices. The unique largest absolute component of $3d_i-\sum_jd_j$ and its sign give the marker $\ell$. A tied marker disables the branch. The source chart is decoded first, and the destination marker is read on the common old chain $c$.

The v0.7 §§1–2, 5 chart $U^g_{X,\ell}(c,m)=T_{X,\ell}c+K^g_{X,\ell}m$ is a graded chain isomorphism from the old space plus four coordinates to the ordinary active chain space. Use the apex on the shared cap first and the two unmarked slots in cyclic order. The columns $(E,Q,V,H)$ have grades $(1,2,2,3)$, $E=B_2Q$, $V=B_3H$, and squared lengths $(15,3,18,6)$. Here $Q$ is the oriented sum of the three new fan triangles, and $H$ is the cyclic difference of the two unmarked moving-top and cap-neighbor triples. The chart preserves its own six cap rows. The four numbers are decoded coordinates, with no memory register between transfers.

For a link $XY$ of class $h=|X\cap Y|\in\{1,2\}$ use
$$
J=U^g_{Y,\ell_Y}(I\oplus \operatorname{diag}(p_h,p_h,q_h,q_h))(U^g_{X,\ell_X})^{-1}.
$$
Both signs take values $\pm1$. These are the relative signs in the shared-cap frames. The two classes have 7,200 and 3,600 links respectively. The 16 rules follow from the two exact link orbits and the graded boundary-preserving isometries of the four-coordinate metric, as in v0.8 §5. The global sign of an entire physical chain is a different operation.

The balance guard is $\|Ju\|^2-\|u\|^2$. Take the first strictly later zero with both markers strict and both one-sided guard derivatives nonzero, with either crossing direction eligible. Apply $u^+=Ju^-$. If multiple sites tie, v0.8 stops and returns their set. **Amendment v0.9-B** evolves each member separately as a possible continuation, re-arming all 18 choices. It assigns no weight or preference. These tests do not add a tie policy to v0.8.

## 2. What cap currents can require

### 2.1 Aggregate identity

**EXACT.** At a shared cap the two sums in §1 are each invariant across the map, even before imposing balance. For the top sum this follows from
$$
(B_3z)_g=(B_3^{\rm old}c_3)_g .
$$
Indeed the chart intertwines the boundary and fixes the old cap row. The only new top column contributes $B_3H=V$ with zero cap entry. For the edge sum, the old edge columns are inclusions and the only new edge contribution is a multiple of $E$. On the three edges of $g$, $E$ contributes on the two edges meeting the cap apex and their signed boundary contractions cancel. Thus
$$
\langle B_2g,x\rangle=\langle B_2^{\rm old}g,c_1\rangle .
$$
The factor $y_g$ is common. Hence the cap support and its first derivative agree for every sign. A receipt of that agreement carries no information about the signs.

The code checked all $18\cdot6^2\cdot4=2592$ neighbor, label and sign combinations as linear incidence identities before multiplication by $2y_g$. The fixed-complex continuity laws Q165–173 do not prescribe an impulsive transfer of support at a change of complex. Global support balance at a jump is the extra v0.8 guard. Individual-channel equality would be an additional assumption.

### 2.2 Individual channels and a conditional preference

Match the three edge channels by the same underlying edges, and the two top channels by the two sides of the original cap. For a diagnostic compare the two **unit-column traces** on those channels. Omit the common multiplier $2y_g$ and use the ordinary squared Euclidean difference. This is a proposed comparison of the memory response, with no empirical weighting.

| Link class | Lower mismatch for $p=+1$ | Lower mismatch for $p=-1$ | Smaller |
|---|---:|---:|---|
| 1, different apex vertices on the cap | 6 | 2 | $-1$ |
| 2, same apex vertex | 0 | 8 | $+1$ |

The signed edge traces each have squared norm two. Their scalar products are $-1$ and $2$ respectively. The result is $4-2p\langle r_X,r_Y\rangle$. For the top trace the two entries are opposite or both zero. Of the 36 label pairs per link, eight favor $q=+1$, eight favor $q=-1$ and 20 tie. Summed squared mismatch is 96 for either choice. This enumeration assigns no population distribution to the markers.

**CANDIDATE.** Minimizing this lower-column mismatch would set $(p_1,p_2)=(-1,+1)$, leaving four upper-sign assignments. This criterion has no derivation as an event law in the cited fixed-carrier rules. Enforcing exact agreement instead would fail on class 1 whenever $m_Ey_g\ne0$. For example, the six-way state below has incident products $(0,-2,2,-8,8)$ at the source cap for the destination $(0,80,87)$. Its outgoing lower triple is $(2,0,-2)$ or $(-2,0,2)$. Neither matches, although both aggregate sums are preserved. Requiring matching on this link would remove an admitted transfer.

## 3. Unique first sites with indistinguishable cap data

**EXACT constructed controls.** Set $g=(0,81,87)$ and choose a target $Y=(0,80,81)$ for class 2 or $Y=(0,80,87)$ for class 1. In the common old space put
$$
c=e_g+e_{(0,81)}+e_{(0,84)}
  +\sum_{t\in{\rm core}(A)}s_t e_t-\sum_{t\in{\rm core}(Y)}s_t e_t,
\qquad m=(0,2,3,4).
$$
The $s_t$ are the coherent fundamental-cycle signs in reservoir.py, carrier. Both markers are $(1,-1)$. Prepare on A by evolving the endpoint $u^-=U^g_A(c,m)$ backward through $\delta=2^{-14}$ formal units. The same incoming state is used for all signs at each target.

At contact the support is 278. Fifteen neighbors have no strict marker. The other two competitors have defects $-15/2$ or $17/2$. The target is balanced for all four local choices. At class 2 the incoming and outgoing slopes are $(-14,-2)$ for all four. At class 1 they are $(-10,-10),(-10,26),(-18,-18),(-18,18)$ in order $(++,+-,-+,--)$. Both signs act on nonzero coordinates. All four outputs are distinct.

For both tests the **entire instantaneous current vector** is
$$
(j_{12},j_{23})=(2,0,0,2,2)
$$
on both sides for every sign. The edge order is ascending and the top order follows the original A and Y sides. The cap support rate is $4-2=2$. A positive pre-event interval and a positive dwell on every output are certified in §5. No rounding tolerance chooses the site.

### 3.1 Why the upper sign stays invisible to this cap

Fix the lower sign and compare opposite upper signs. The difference lies in the span of $V,H$. It has no vertex or edge component and its face component is a cycle. The subspace
$$
\{(0,0,y,z):B_2y=0\}
$$
is invariant under $L_Y$, since $B_2B_3=0$. The difference can never affect an edge on that carrier. The equatorial edge at the shared cap is the marked one. Reflect its two vertices into one another. In the cyclic convention both $V$ and $H$ are fixed by this signed permutation, which commutes with $L_Y$. Meanwhile the cap and its two incident top simplices each reverse orientation. An invariant difference must have zero coefficients there for all times. Consequently every one of the five current traces at this cap is identical for the two upper signs throughout uninterrupted motion. This assertion applies to the two prepared contacts and their stated symmetry. Other markers and other caps can reveal the sign.

### 3.2 One additional local readout

The following test was designed after inspecting the controls. Write $R$ for the sum of squared jumps of the three time derivatives of $j_{12}$ at the original cap. On the new side take the moving tetrahedron touching $g$, and let $f_1,f_2$ be its two internal faces containing the new apex edge. Define
$$
I=\sum_{i=1}^2(2B_{f_i,t}y_{f_i}z_t)^2 .
$$
These are local incidence observables. They are uncalibrated.

| Target | $R$ for $p=+1$ | $R$ for $p=-1$ | $I$ if $pq=+1$ | $I$ if $pq=-1$ |
|---|---:|---:|---:|---:|
| Class 1 | 96 | 32 | 8 | 200 |
| Class 2 | 0 | 128 | 8 | 200 |

The chart gives $|z_t|=1$ and $|y_{f_i}|=|2p-3q|$ at both internal faces. Thus $I=8(2p-3q)^2$. The measured mathematical pair $(R,I)$ would recover $p$ and then $q$ on these controls. This **identifies a rule after contact**. A rule for choosing the sign before contact remains open.

**Negative control.** In the six-way example the analogous squared internal current sum changes from 4,160 to zero for all 24 local outputs. Promoting its continuity to a universal condition would discard all six choices under every sign rule. That promotion is frozen.

## 4. Does the choice of tied successor affect future observables?

We distinguish three questions. Two marked histories are equivalent if a relabeling preserving the incoming data takes one to the other. Two outgoing states alone can also be compared without carrying their incoming histories. Finally, one may restrict to observables unchanged by the overall sign $u\mapsto-u$. The last choice is appropriate for support and current products, but is an extra restriction for signed chains. All relabelings below act with the induced orientation signs.

### 4.1 Two-way reference

The certified v0.8 reference event at $0.7081796312<t<0.7081796313$ has destinations $(80,81,87)$ and $(81,87,116)$. The reflection $P$ exchanging 0 and 78 fixes the input up to negation. With source marker $(0,+1)$ each of the four cyclic memory columns is fixed by $P$. The source chart intertwines the reflection. Uniqueness of its decomposition therefore forces $m=-m=0$ exactly. The output of either jump is independent of the link signs. The two outputs are related by $u_R=-Pu_L$.

Any fixed geometry-only sign rule commutes with relabeling and overall negation. Thus all corresponding sign-even, relabeling-invariant observations agree for the entire uninterrupted motion. The same intertwining matches the two sets of possible later continuations under the same rule. It does not require arbitrary subsequent tie choices to agree.

For signed observables use the sum $Z$ of the two vertex coordinates of valence 13, uniquely identified by the new edge. This is invariant under relabeling and odd under global negation. With $s$ the dwell after contact, the independently propagated bounds are

| Destination | $Z(0)$ | $Z(2^{-14})$ |
|---|---:|---:|
| $(80,81,87)$ | $(1.8778136939,1.8778136940)$ | $(1.8771504768,1.8771504769)$ |
| $(81,87,116)$ | $(-1.8778136940,-1.8778136939)$ | $(-1.8771504769,-1.8771504768)$ |

The signs are separated throughout the interval. At the right endpoint both edge supports lie in $(18.7056807727,18.7056807728)$. Signed relabeling alone does not identify these two states. For support and current observables the tie gives one equivalence class.

### 4.2 Six-way state

Use v0.8 §4 with $c=e_{(0,81,87)}+e_{(78,81,87)}$, $m=(1,2,3,4)$ in the shared-cap frame. The signed incoming history is fixed literally by $P$. The six valid successors split into three reflected pairs. Take the following representatives and write $p,q$ for the signs of the link in each row. The mirror sites in order are $(78,81,116)$, $(78,87,116)$ and $(81,87,116)$.

| Site | Class | $\dot S_1(0^+)$ | $M_1$ | $M_2$ | $O$ |
|---|---:|---:|---:|---:|---:|
| $D=(0,80,81)$ | 2 | $60+2p$ | $1081+4p$ | $5151+44p+6q$ | $-48p$ |
| $F=(0,80,87)$ | 1 | $60-2p$ | $1081-4p$ | $5151-44p-6q$ | $-48p$ |
| $G=(80,81,87)$ | 1 | $60$ | $1081$ | $5145$ | $-24p$ |

Every outgoing vector has grade supports $(0,15,176,96)$ and total support 287 at contact. The rates follow by applying the signed generator and taking $2\langle x,\dot x\rangle$. The even moments $M_j=\|L_Y^j u\|^2$ are invariant during fixed-carrier flow by skew symmetry. The additional signed observable is
$$
O=\sum_v (B_1 x^{\circ 3})_v \sum_{f\ni v} y_f^2 ,
$$
where the cube is componentwise. Cubing preserves the orientation action on edges, and the vertex sum cancels the relabeling. This auxiliary diagnostic was added after detecting equal moment pairs. It is not a dynamical postulate. The table is a finite exact calculation for the 24 site and local-sign combinations.

**Proof of the classification.** Reflection $P$ maps each representative to its partner with the corresponding state exactly. $G$ is separated from both other rows by $M_1$. For $D$ and $F$ to have equal $M_1$ requires $p_2=-p_1$. In that case $O$ separates them as signed states. Equal $M_2$ then requires $q_2=-q_1$. When both signs are opposite, the reflection swapping 81 and 87 maps $D$ to $F$ and takes one successor to the negative of the other. The signed matrix action is checked directly on the states and the entire complexes. This last reflection need not preserve the original incoming site. It establishes the equivalence of the outgoing states for sign-even observations.

For edge support alone the upper sign cannot change the uninterrupted trajectory, since its variation belongs to the invariant face-cycle and top sector proved in §3.1. If the lower signs are opposite, the same 81–87 reflection and negation match the edge histories even when the upper signs fail to match. Otherwise the initial slopes separate them. These comparisons concern the first dwell. A later transfer can couple the grades again.

| Relation between class 1 and class 2 signs | Rules | Signed successor classes | Classes allowing global sign | Edge-support histories |
|---|---:|---:|---:|---:|
| Same lower sign | 8 | 3 | 3 | 3 |
| Opposite lower, same upper | 4 | 3 | 3 | 2 |
| Both opposite | 4 | 3 | 2 | 2 |

All histories compared in this table are evolved from the same six-way incoming state for each fixed rule. Inequivalence of the signed outgoing data also rules out identification by a symmetry of the entire incoming history. At least two physically uncalibrated but mathematically distinct support histories survive even the most permissive of these comparisons.

### 4.3 An observable split at positive time

Under the inherited identity rule, all signs are positive. The following enclosures use the same positive dwell $\delta=1/16384$ for every branch.

| Reflected pair represented by | $S_1(0)$ | $\dot S_1(0^+)$ | $S_1(\delta)$ |
|---|---:|---:|---:|
| $D$ | 15 | 62 | $(15.0037841013,15.0037841014)$ |
| $F$ | 15 | 58 | $(15.0035399309,15.0035399310)$ |
| $G$ | 15 | 60 | $(15.0036620161,15.0036620162)$ |

**Conditional scale consequence.** If one uses a fixed-normalization readout $a_{\rm read}=C\sqrt{S_1}$ with $C>0$, the right logarithmic rates are respectively
$$
\frac{d}{ds}\log a_{\rm read}=\frac{\dot S_1}{2S_1}
\quad\Longrightarrow\quad
\frac{31}{15},\quad \frac{29}{15},\quad 2 .
$$
For every one of the 16 rules $G$ gives 2 and $D,F$ each give a value different from 2. The common pre-event state plus a fixed sign rule therefore cannot make this readout single-valued if all tied successors are retained. Choosing a branch, rejecting a transfer or assigning a distribution changes the model. No lapse or proper time has been supplied. The cell count stays 601, and the calculation gives neither net growth nor a physical Hubble rate.

## 5. Verification

### 5.1 Short-interval certificates

The v0.8 input and marker tests were retained. For the two signed-current controls and the six-way outputs use $\delta=2^{-14}$. At each endpoint the source marker has strict integer margin at least one. Each component $3d_i-\sum_j d_j$ has derivative bounded by $4\cdot13\cdot287$ on these unit-metric carriers. Since this bound times $\delta$ is less than one, the source marker stays fixed. All six destination labels remain allowed in the exclusion, including incompatible labels. The code checks all 18 links and all four relative sign choices on each.

Embed the two carriers in the union of their simplex bases, with zero entries outside each active complex. Write $J=I+D_0$ on the incoming space, with $I$ the canonical inclusion. Only the exceptional columns contribute to $D_0$. Write $G_J=J^\top J-I_{\rm in}$, so that
$$
\|G_J\|\le 2\|D_0\|_F^2+1.
$$
For $u(s)=e^{\pm sL_X}u_0$, compute the derivatives of $g(s)=u(s)^\top G_Ju(s)$ through order ten by integer matrix powers and the product rule, with the rational transfer denominators cleared. For the remainder use
$$
|g^{(11)}(s)|\le(2\|D_0\|_F^2+1)\|u_0\|^2 26^{11}
$$
from $\|L_X\|\le13$. If $k$ is the first nonzero coefficient, divide the comparison by $s^k$ for $s>0$. At $\delta$ the leading magnitude strictly exceeds the sum of the absolute higher terms and the remainder bound. It therefore dominates over the whole punctured window. This excludes all further zeros, including roots that would be overlooked by merely sampling a grid.

In all, 34 windows cover two incoming unique-site controls, eight outgoing sign variants and 24 six-way successors. They require $34\cdot432=14688$ exact comparisons. Of the 10,368 six-way comparisons, 3,008 have nonzero value, 7,272 first become nonzero at order one and 88 at order two. For edge support the same Taylor method bounds the eleventh derivative by $287\cdot26^{11}$. Each endpoint lies within $\delta/2$ of $15+\dot S_1(0^+)\delta$. The narrower reported brackets use the full order-ten polynomial.

### 5.2 Reference and cross-checks

For the reference, the v0.8 entry and first-event brackets are recomputed. Further bisection narrows each winning bracket 25 times, with endpoint signs checked. The full mapped state box feeds separate degree-96, scale-$2^{112}$ Taylor enclosures on the two carriers. In addition to the reverse link to A, the two reference destinations are adjacent to each other. Their mutual link has a starting zero, since the same old state decodes with $m=0$ on both. For these known zeros a strict derivative bound excludes another contact. All other branches are excluded by marker or guard signs. The whole $[0,\delta]$ box suffices on both sides.

A separate numerical method using sparse matrix exponentials checks 26 tied-successor endpoints and eight current-probe paths. It tests the numerical values against the edge-support and apex-sum enclosures, the support drift and the paired cap currents. This is a second implementation of propagation within the constructor run. Independent external review is open.

### 5.3 Reproduction and scope

Install the pinned dependencies and run with assertions enabled. The recorded environment is Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0.

~~~sh
python -m pip install -r requirements.txt
python replay.py
python replay.py --full
~~~

The default checks the manifest and parent file hashes, then recomputes the exact controls, all new bounds and the numerical cross-check in a separate directory. The full run also recomputes all 32 inherited first competitions using archived numerical bracket seeds. No network is required for the calculations once dependencies are installed.

| Files | Role |
|---|---|
| model.py, currents.py, currents.json | Orientations, site charts, signed trace comparison and controls |
| guards.py, guards.json | Event exclusion for 34 short intervals |
| branches.py, branches.json | Moment, signed-scalar and edge-support calculations for all 16 rules |
| reference.py, reference.json | Two independently propagated reference outputs and their guard tests |
| crosscheck.py, crosscheck.json | Sparse exponential comparison |
| ledger.csv, protocol.md, protocol.sha256 | Claim decisions and local plan |
| parent.sha256, SHA256SUMS, replay.py | Source identity and reproduction |

The inherited results were already visible. The constructed controls, odd scalar, interior readout, derivative comparison and short interval were developed during this analysis. Earlier trial constructions included imbalance or zero slopes. They supplied no accepted events. The final exact examples establish possibility and obstruction at the stated scope. No unseen prediction, empirical validation or independent timestamp is claimed.

## 6. Sources and decisions

- **UD Cosmological Closure v0.8** §§1–2, 4–5 and 7–8, CC08-05, CC08-07 and CC08-11, ZIP SHA-256 2e598616bd94161bbbac3f71ed65a6f1d9170c1304ad1d905c252f3c870e94bb. The 43 parent payloads passed the parent manifest. The 29 files used here are listed in parent.sha256.
- **UD Cosmological Closure v0.7** §§1–3 and 5, shared-cap chart, cyclic convention and coupled move. **Version 0.5** §1, time direction. Both are pinned by the v0.8 source register. The chart code is included unchanged from v0.8.
- **UD Coefficient Provenance Ledger v0.39**, supplied copy, Q165–166 and Q169–173, SHA-256 1281aa8454013fbbdbcf8ada07af0aefe81014003f25a27f3929ad43afffae63. **CRL-2 subdivision proposal v1.0** §§1–2, SHA-256 8e9e8159fe2e5c4bdc234712e02db0151fc77f4a92c140372279a1e9717689a4.
- [UD project portal](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/), current edition checked 18 December 2026, Papers I–III v1.1.1 and IV v0.1. The new diagnostics and successor calculations belong to this addendum only.
- Local calculation-plan SHA-256 6895e65a412e4eee9ab9b9b1ea3865b6bd09d67e1741d8ba684afafdb319886e. The post-exposure extensions are identified above.

**Disposition.** Retain the aggregate continuity identities, signed-current counterexamples and successor classification at their proved scope. Freeze unique sign inference from the tested continuity conditions and unique edge-history inference from symmetry. The residual task is to derive a branch law from pre-event information, or explicitly represent the multiplicity of allowed paths. No evidence here warrants assigning equal weights, fitting a preferred sign or making a physical identification.
