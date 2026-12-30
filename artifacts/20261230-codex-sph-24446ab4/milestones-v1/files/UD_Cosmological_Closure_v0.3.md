# Neighbor support and acceleration at a 600-cell Pachner event

**Unified Dynamics · Cosmological closure v0.3 · 18 December 2026**  
**Development amendment · no registry entry · Physical Promotion = 0**

**RESULT.** A six-neighbor reset can pay either sign of the patch support change on an explicit domain. It fails the full boundary equation with the original face transport. The unmodified transport can conserve support on a restricted zero-jump surface. Both versions admit opposite acceleration signs, even with identical incoming edge-stock histories and power in the same eigenspace. Two pre-event edge currents distinguish the two preparations.

| Question | Disposition |
|---|---|
| Can smooth neighboring currents alone pay a finite instantaneous jump? | **NO-GO** for bounded Q169 flow |
| Can neighboring top amplitudes be reset to conserve total support? | **CANDIDATE** with an exact restricted construction |
| Can this reset preserve the existing global degree-three boundary equation? | **NO-GO** with face transport fixed |
| Can the original chain map conserve support without a reservoir? | **EXACT CONDITIONAL** on a specific input surface |
| Do the tested event predicates and spectral powers select acceleration? | **NO-GO** on the exhibited deterministic histories |
| Can existing pre-event data predict the signs? | **DERIVED** local readout with hypotheses in §5 |

No choice of topology-change time, physical energy, physical lapse or coupling is promoted. “Support” below means a dimensionless sum of squared simplex amplitudes. The optional energy convention of v0.2 multiplies every support and support current by $\epsilon/2$ for one common constant $\epsilon>0$. No unit calibration is applied.

## 1. Fixed-carrier flow, interface and state variables

Use one real coefficient per oriented simplex on the closed regular 600-cell boundary. Let $B_k:C_k\to C_{k-1}$ be signed boundary matrices, $B=\sum B_k$ and $A=B-B^\top$. The state is $c=(v,x,y,z)$ in vertex, edge, face and top grades. The parameter $s$ is generator time. Use $c'=Ac$ on each open side of the event. This is the full new-carrier flow after a move, without projection back onto a memory subspace. In particular,

$$
v'=B_1x,\quad x'=-B_1^\top v+B_2y,\quad
y'=-B_2^\top x+B_3z,\quad z'=-B_3^\top y .
$$

The fixed-carrier support $S_\mu=\|c\|^2$ is constant. Use $S=\|x\|^2>0$ and $a_\star=a_0\sqrt{S/60}$ with constant $a_0>0$, as in v0.2. The readout counts each edge once, equivalent to equal-share allocation. The observable $\mathcal A=a_\star''/a_\star$ uses unit lapse in generator coordinates. Its sign need not be a physical acceleration sign.

Select one triangular face $F$ with apices $a,b$. The old and new complexes have respective counts $(120,720,1200,600)$ and $(120,721,1202,601)$. Use coherent orientations $U,D$ for the old tetrahedra, with $\partial U=C_U-F$ and $\partial D=F-C_D$. Here $C_U,C_D$ are the two three-face caps. Write $u,d$ for coefficients along $U,D$ and $h=y_F$. Set $b_F=(C_U+C_D)/2$ and $\zeta=b_F^\top y_{\rm caps}$. The cap vector $b_F$ has norm squared $3/2$.

The existing rational map $M$ fixes vertex and old-edge data and inserts the apex edge at zero. It sends $F$ to $b_F$ and each positive old top to half the sum of the three positive new tops. It fixes exterior basis simplices and commutes with boundaries. It preserves all shell amplitudes exactly when $h=0$. The prior interface audit gives the signed jump and a distinct, memory-inclusive requirement

$$
\begin{aligned}
\Delta&=\|Mc\|^2-\|c\|^2
=2h\zeta+\tfrac12h^2+\tfrac14(u+d)^2-\tfrac12(u-d)^2,\\
G&=\Delta+\|P_{\ker M}c\|^2
=\frac{(3h+2\zeta)^2}{10}+\frac{(u+d)^2}{4}.
\end{aligned}
$$

A positive $\Delta$ is a demand on a source. A negative $\Delta$ is a release. $G$ includes the cost of retaining both lost coordinates with the prior unit metric. The two receipts cannot be interchanged. All explicit event states here have $h=\zeta=0$.

## 2. What the six neighbors can supply

### 2.1 Exact graph and current test

Across each of the six cap faces there is another tetrahedron. Denote their oriented amplitudes by $r\in\mathbb R^6$, ordered in two triples by cap, and their boundary columns by $B_N$. For every one of the 1,200 possible initial flip sites, the neighbors are distinct and no two share a triangle. Each column has four unit entries. The integer replay verifies all 43,200 ordered Gram entries,

$$
B_N^\top B_N=4I_6.
$$

These are 1,200 alternative sites on the original graph. No sequence of 1,200 moves was simulated.

For $R=r^\top r$ the native Q166/Q170 balance is
$$
R'=-2r^\top B_N^\top y .
$$
In particular the six outer tetrahedra also contact faces outside the two-cell patch. All their incidences enter this derivative. No other copy of a shared face stock is added.

For fixed total support $T=S_\mu$ and unchanged neighbor incidence columns,
$$
|R'|\le4\sqrt{R(T-R)},\qquad
\left|\arcsin\sqrt{R_2/T}-\arcsin\sqrt{R_1/T}\right|\le2\,|s_2-s_1|.
$$
The second inequality follows by differentiation for $0<R<T$ and continuity at the endpoints for this analytic finite flow. Thus a finite payment has a positive minimum duration under the stated smooth flow. Integrating the native current across a shrinking time window gives zero. A postulated jump with $\Delta\ne0$ cannot be identified with that integral. No claim of attainability of the duration bound is made.

### 2.2 A state-dependent reset on an explicit domain

**CANDIDATE.** Define unit vectors $e=(1,1,1,1,1,1)/\sqrt6$ and $o=(1,1,1,-1,-1,-1)/\sqrt6$. Resolve the six amplitudes as $r=H e+K o+r_\perp$ with $r_\perp$ orthogonal to both. Put
$$
p=(u+d)/2,\qquad m=(u-d)/\sqrt2.
$$
The local top stock changes from $2p^2+m^2$ to $3p^2$. If the symmetric neighbor mode supplies $p^2$ and the odd mode retains $m$, conservation gives the following rule on $h=\zeta=0,\ K=0,\ H^2\ge p^2$:
$$
H^+=\operatorname{sgn}(H)\sqrt{H^2-p^2},\qquad K^+=m,\qquad
r_\perp^+=r_\perp .
$$
At $H=p=0$ take $H^+=0$. Use $M$ on the patch. Then $R^+-R^-=m^2-p^2=-\Delta$. This derivation fixes the magnitude after choosing the channels and what they store. The channel choice, sign convention, domain and reset are added assumptions. $K=0$ frees a channel without overwriting prior information. Depletion may erase the sign of $H$. No unrestricted reversible map is claimed. On the smaller domain $H=p,\ K=0$ the map is a linear isometry into its image and $p,m$ are recoverable from output data. The six-neighbor odd amplitude already stores the lost top coordinate. Adding a second memory charge for it would double count it.

All three controls start with $r=(1,1,1,1,1,1)$. The first two have only top amplitudes. The last has the additional six units of face support from §3 on both sides.

| Old coefficients $(u,d)$ | Patch top stock | Neighbor stock | Total top stock | $\|B_N(r^+-r^-)\|^2$ |
|---|---:|---:|---:|---:|
| $(\sqrt6,\sqrt6)$ | $12\to18$ | $6\to0$ | 18 | 24 |
| $(\sqrt6,-\sqrt6)$ | $12\to0$ | $6\to18$ | 18 | 48 |
| $(0,2\sqrt6)$ | $24\to18$ | $6\to12$ | 30 | 72 |

### 2.3 The chain obstruction

**EXACT / NO-GO.** Suppose the global degree-two transport stays fixed, the local patch top outputs stay fixed at $M_3 z$, and only these six exterior tops change additionally by $\delta r$. The original transport already obeys $B_3^+ M_3=M_2 B_3^-$. The extra residual is exactly $B_N\delta r$. Therefore
$$
\|B_N\delta r\|^2=4\|\delta r\|^2.
$$
The boundary equation forces $\delta r=0$. The table measures the failure directly. This obstruction extends to a correction on any proper subset of the new tetrahedra when *all* other top outputs and the face map stay fixed. A top cycle on the connected closed oriented target must have equal coherent coefficients across every shared face. Vanishing at one top forces it to vanish everywhere.

The reset preserves the shell amplitudes at the event and the scalar norm. Its additional exterior change violates the original global boundary equation. Updating the face map, introducing a separate memory carrier or replacing the instantaneous move by a resolved process would change these premises.

### 2.4 A conserving branch with the original chain map

For $h=0$, the bare map conserves support exactly when $p^2=m^2$. For nonzero $u,d$ this is $u/d=3\pm2\sqrt2$. This is a condition on incoming states and places no demand on adjacent tops.

Take $u=\sqrt2+1,\ d=\sqrt2-1$, all exterior tops zero and $y=\partial(U+D)$. Both sides have top stock 6 and face stock 6. The three new top amplitudes are all $\sqrt2$. The incoming derivatives $u'=d'=-3$ imply $\Delta'=-6\sqrt2$ at the event because $h=\zeta=0$. A candidate rule that takes the first inward zero of $-\Delta$ therefore admits this preparation. Its local crossing is isolated on $[-10^{-4},0]$ by the same argument as §3 with $|\Delta''|\le10368$. The top amplitudes are nonzero, so this is a different event predicate from the cell-root test. The support calculation does not make the unrestricted map injective.

For a second control take $u=d=0$, the same $y$, and all six neighbors at $+1$. Both old cells have transverse roots with slopes $-3$. The bare map conserves support, and the signed demand touches zero with zero first derivative. This control meets a cell-root condition without meeting a strict inward budget crossing. Both controls admit the two acceleration outcomes of §4.

## 3. Joint event test on the full closed carrier

The computational labels are $F=(0,78,81)$ and $(a,b)=(84,87)$. At $s=0^-$ prescribe
$$
y=B_3(U+D),\qquad u=0,\quad d=2\sqrt6,\quad r_i=1
$$
and zero other top data. Section 4 gives the vertex and edge data. On the old flow the face and top sector evolves independently in this preparation. Indeed $B_2y=0$ and $B_2^\top x=0$ persist because $y$ is a top boundary and $x$ a vertex gradient. The two sectors exchange no power under the fixed skew generator.

**Exact event predicates.** $U$ has zero amplitude with slope $-3$. The other local slope is also $-3$. Each neighbor has slope $+1$. The native currents give
$$
R=6,\quad R'=12,\quad G=6,\quad G'=-6\sqrt6,\quad
\Delta=-6,\quad \|P_{\ker M}c\|^2=12.
$$

In the original fixed-reserve observer with an external reserve of 6, the margin $6-G$ crosses zero with slope $6\sqrt6$. In the six-neighbor observer the margin $R-G$ crosses with slope $12+6\sqrt6$. Since $K=r_\perp=0$ at the test point, $H^2$ also has value 6 and derivative 12. The latter observer is a new test. The two reserve conventions are separate. With external memory a receipt would debit 6 from an external stock and retain 12 in memory, leaving neighbors unchanged. The candidate local reset instead embeds that memory in the odd neighbor channel. Its net neighbor stock increases by 6.

**Bounded crossing interval.** The restriction to the face/top sector has support 36. The full old incidence matrix has maximum absolute row and column sum 12, so $\|A\|_2\le12$. The quadratic gain matrix has norm $3/2$ and is supported on coordinates disjoint from the neighbor projection. Either margin has $|F_{\rm margin}''|\le4(3/2)12^2(36)=31104$. Also $|u''|\le12^2\sqrt{36}=864$. These bounds certify the direction and uniqueness of the local crossings over $[-1/10000,0]$. The endpoints are witness preparation choices in generator units.

**Global root check.** To rule out an earlier cell-root competitor in that interval, the replay tests all 600 tops. In coherent coordinates $z''=-B_3^\top B_3 z=(A_{\rm dual}-4I)z$ where $A_{\rm dual}$ connects neighboring tetrahedra. Integer recurrence in $1,\sqrt6$ and independent signed boundary contractions give the derivatives through order 48. For each cell factor $s^k/k!$ from its series, with $k$ the first nonzero derivative order. All 600 have $k\le26$, and the leading coefficient has magnitude at least one. The sum of all remaining magnitudes on this interval is below $1/2$ after factoring. For the order-49 remainder use $\|z^{(49)}\|_\infty\le 12\cdot 8^{24}$ from $\|z'\|_\infty\le12$ and the dual operator row bound 8. No top has any zero in the half-open interval $[-1/10000,0)$.

At zero only $U$ is transverse. Only one of its four incident faces has zero amplitude. Requiring a transverse cell root and unchanged shell amplitudes therefore singles out the displayed face at this instant. The candidate reserve test passes there as well. This is a prepared finite-window result. Global startup, a uniquely sourced trigger and its preservation under repeated events remain open.

## 4. A deterministic acceleration counterexample at the selected site

**Strengthening of v0.2.** The earlier examples matched mean histories using different spectra. Here both states are deterministic and lie in the same vertex eigenspace. Their pre-event scalar histories, entire face and top histories, neighbor currents, selected face, incoming rate and edge vector at the event agree. Vertex and individual vertex-to-edge current histories need not agree.

Let $\varphi=(1+\sqrt5)/2$, $X$ be the doubled 600-cell coordinate matrix and $L=B_1B_1^\top$. Exact arithmetic gives $X^\top X=120I_4$ and $LX=\lambda X$, $\lambda=12-6\varphi$. The selected apex direction $q=(X_b-X_a)^\top/2$ has unit length. Choose unit vectors $k,t$ making $q,k,t$ orthonormal. For $q=(q_0,q_1,q_2,q_3)$ the replay uses
$$
k=(-q_1,q_0,-q_3,q_2),\qquad
t=(-q_2,q_3,q_0,-q_1).
$$
Choose any unit $\eta\perp k$, $0<r_0<\sqrt\lambda$, and $\beta=\sqrt{\lambda-r_0^2}$. At zero set
$$
\psi=Xk,\qquad x=B_1^\top\psi,\qquad
v=-r_0\psi+\beta X\eta .
$$
Here $r_0$ is a logarithmic growth rate, distinct from the neighbor vector $r$. With the high grades of §3, solve backward using $\psi'=-v,\ v'=L\psi$. Orthogonality and the common eigenvalue yield
$$
S(s)=120\lambda\left[1+\frac{r_0}{\sqrt\lambda}\sin(2\sqrt\lambda\,s)\right].
$$
This holds for all old-carrier times and every allowed $\eta$. The total vertex and edge support is $240\lambda$. Thus at the switch, $S=120\lambda$, $S'=2r_0 S$, $S''=0$ and $\mathcal A^-=-r_0^2$. The edge sector is entirely gradient before and immediately after, since $\psi_b-\psi_a=0$ and the new edge is inserted at zero.

For completeness, on either fixed side $x''=-(B_1^\top B_1+B_2B_2^\top)x$. At the event the new edge velocity is $-(v_b-v_a)$ and all old and new triangle circulations vanish. The old edge velocities agree across the move. The v0.2 local jump reduces to $[S'']/2=(v_b-v_a)^2$. This uses only the edge and face transport. Top changes do not enter this instantaneous identity by $B_2 B_3=0$. It holds for the unmodified map and for the neighbor correction described here, with full Q169 flow on the new complex. A separately projected generator must be tested again.

**EXACT CONDITIONAL selection criterion.** Put $\xi=(q^\top\eta)^2\in[0,1]$. Then
$$
\boxed{\mathcal A^+=-r_0^2+\frac{\lambda-r_0^2}{30\lambda}\xi},
\qquad
\mathcal A^+>0\iff \xi>\frac{30\lambda r_0^2}{\lambda-r_0^2}.
$$
Every value of $\xi$ in this interval is attainable by rotating $\eta$ between $t$ and $q$. The interval is sharp. Positive acceleration is possible in this family exactly for $r_0^2<\lambda/(30\lambda+1)$. At equality the maximum is zero. This result describes the kinematics of the given event. It supplies no probability or preference for alignment.

At the rational demonstration rate $r_0=1/10$ the replay applies the complete signed generator twice on each carrier, retaining even and odd powers of $\beta$ separately.

| Vertex polarization | $\xi$ | $\mathcal A^-$ | $\mathcal A^+$ |
|---|---:|---:|---:|
| $\eta=t$ | 0 | $-1/100$ | $-1/100$ |
| $\eta=q$ | 1 | $-1/100$ | $(419-\varphi)/18000>0$ |

The parameter is a constructed witness in an open interval, unrelated to a cosmological measurement. The same pair can be superposed on either conserving control in §2.4. This ambiguity does not require a broken chain equation.

**NO-GO, precise scope.** A selector using only the face/top history, the six top reserve and its currents, the tested root and budget predicates, the scalar history and the occupied eigenvalue with its total power cannot select a unique sign on these states. This includes a unique site under the specified conditions of §3. A law that inspects the polarization inside the eigenspace or local vertex-to-edge currents can distinguish the states. There is no general non-identifiability result for the full chain state.

## 5. A local pre-event readout

Use any old two-edge path $a\to i\to b$ with $i\in F$. Let $w_1,w_2$ denote its directed edge coefficients and $s_j=w_j^2$. Each $s_j'$ is the signed net incidence current into the corresponding edge. If $B_2 y=0$, a gradient preparation has $w_1+w_2=\psi_b-\psi_a$ and $w_1'+w_2'=v_a-v_b$. At the event used above $w_1=-w_2$. Consequently, for $s_1>0$,

$$
s_1'-s_2'=2w_1(v_a-v_b),\qquad
\boxed{\mathcal A^+=\mathcal A^-+
\frac{(s_1'-s_2')^2}{4s_1 S}} .
$$

Thus the local current contrast and a nonzero edge stock recover the missing jump using only data just before the event. The baseline $\mathcal A^-$ and global $S$ are still needed for the total sign. A path where both amplitudes vanish cannot be divided through. The formula assumes the potential drop vanishes and the coexact velocity input is zero. With a nonzero potential drop the gradient jump instead includes the three incomplete circulation terms $-3(\psi_b-\psi_a)^2$. More general states require the full v0.2 incidence formula.

| Equatorial vertex | $s_1=s_2$ | Readout on both arms |
|---|---:|---|
| 0 | $2-\varphi$ | Both exact signs recovered |
| 78 | 0 | Undefined and excluded |
| 81 | $5-3\varphi$ | Both exact signs recovered |

These are mathematical predictions from pre-event observables checked against full post-event derivatives in the same construction. There was no blind or empirical test. The identity is a diagnostic, not a rule forcing events to occur when the diagnostic is positive. Selecting those events to make acceleration positive would require a new constitutive justification.

## 6. Verification and provenance

**Status.** Constructor proof and exact arithmetic. Development only. Independent review, empirical correspondence, physical energy, duration and a native event controller are open. No repository or registry modification. The claim and dependency ledger is included as ledger.csv. Preserve the v0.2 results within their stated domains. Freeze any extension from smooth flux to automatic finite payment, from conservation of support to global chain compatibility, or from spectral power alone to a unique acceleration sign.

Extract the archive and run the following command with Python 3.10 or newer. No packages are required.

~~~sh
python replay.py
~~~

The replay verifies the manifest and recomputes the following results in separate Python processes. All sign decisions use exact integer or field arithmetic. The original helper files are byte-checked against the preceding package during construction.

| Code | Main checks |
|---|---|
| reservoir.py | 1,200 site geometries, six-neighbor Gram matrix, oriented support balances, three event controls and restricted isometry |
| observer.py | All 600 top trajectories through derivative order 48 by two recurrences, rigorous Taylor bound and the two path readouts |
| selection.py | 600-cell graph eigenvectors, oriented gradient input, full derivatives before and after, local jump and exact sign tests |
| neutral.py | Chain-preserving controls with and without a transverse top root |
| verify.py, ensemble.py, sectors.py | Retained v0.2 geometry, orientation and exact field helpers, imported by the new scripts |

**Project records consulted 18 December 2026**

- [UD project portal, Papers I–III v1.1.1 and IV v0.1](https://tetrahedral-packet-complexes.ben-w-mayes.chatgpt.site/). The supplied Coefficient Provenance Ledger v0.39 Q165–Q166, Q169–Q173 and Q177–Q179 defines support, currents and ownership. SHA-256 1281aa8454013fbbdbcf8ada07af0aefe81014003f25a27f3929ad43afffae63. Governance proposal v1.0 §§1–5, SHA-256 8e9e8159fe2e5c4bdc234712e02db0151fc77f4a92c140372279a1e9717689a4.
- UD Cosmological Closure v0.2 §§1, 5.1–5.3, archive SHA-256 075f0ea092227c2cb9a4f20e1024f0cb13eeda44d171b21ea6dfeb26bc08e401. The new proof replaces ensemble matching by deterministic histories in one eigenspace. It does not revise the old result.
- UD [600-cell and Hopf-sector assessment v0.1, declared carriers and quaternionic construction](https://github.com/ud-tetra/UD/blob/2eeca91844a381b4ac2d5b604aaaf59e853eff0c/docs/UD_600Cell_Hopf_Sector_Assessment_v0.1.md) and [600-cell reduced dynamics v0.1 §1](https://github.com/ud-tetra/UD/blob/2eeca91844a381b4ac2d5b604aaaf59e853eff0c/docs/UD_600Cell_Reduced_Dynamics_v0.1.md). The overall time sign follows UD-Physics and v0.2.
- UD-Physics [state transport v0.1, equivariant rational map](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-state-transport/README.md) and [interface audit v0.1, state, map and memory obligation](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-interface-defect/README.md) for $M,\Delta,G$.
- UD-Physics [local jump current v0.1, exact Hasse cut](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-local-jump-current/README.md) and [event actuator v0.1, frozen records](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-event-actuator/README.md) for prior restrictions on a native actuator. Section 2 treats a new exterior update on the closed carrier.
- UD-Physics [first-entry trigger v0.1, objects, rule and event domain](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-trigger-lift/README.md), [recovered observer gate v0.8, exact two-cell audit](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-timing-budget/RECOVERED_GATE_v0.8.md) and [cell-root observer v0.9, nominal and perturbed tests](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-timing-budget/CELL_ROOT_v0.9.md). The fixed-reserve observer and the cell-root condition are tested as predicates. Their coincidence in §3 is prepared. No universal equivalence or validation of projected post-event dynamics is asserted.

**Next discriminants.** Test whether a change to the face transport confined to the adjacent tetrahedra can remove the boundary residual without losing the old shell, positivity or the stock balance. Check the lower-grade boundary equations as well. Independently, derive the least local current information required when the potential drop or the face-to-edge input is nonzero. Preserve a zero-denominator outcome as undefined until a second valid path is available.
