# Cosmological closure across a 2 → 3 Pachner move

**UD development amendment v0.1 • 18 December 2026 • Physical Promotion = 0**

**EXACT CONDITIONAL.** Under the boundary-fixed state map and the unit-incidence skew flow, the entire past history of the unique-edge stock can agree in two preparations while their accelerations immediately after the same flip have opposite signs. This holds on the full 600-cell boundary. Section 4 extends the sign ambiguity to symmetry-invariant ensembles at a common positive expansion rate, with equal mean support changes. The missing datum for the instantaneous change is an oriented local quadratic form. Its value does not follow from counting the additional tetrahedron.

**OPEN.** The map from stock to scale, a physical clock, the choice of event, the stress–energy source and a homogeneous sector all require additional input. The result rules out a universal autonomous scalar continuation over the declared states. A restricted state ensemble or a different event law requires its own test.

## 1. Objects and conventions

Use the boundary of the regular 600-cell, a simplicial 3-sphere with counts $(120,720,1200,600)$ in degrees 0 through 3. Each real oriented simplex coefficient occurs once. The positive unit coefficient metric gives total support $S_\mu=\sum_{d=0}^3\|c_d\|^2$. Put $S=\|c_1\|^2$. An equivalent per-cell expression for $S$ is

$$
S=\sum_{\tau\in K_3}\sum_{e\subset\tau}\frac{c_e^2}{n_3(e)},\qquad
n_3(e)=\#\{\tau\in K_3:e\subset\tau\}.
$$

The supplied cosmology note sums 600 per-cell quantities. Its map to a 720-edge vector is unspecified in the sources located. This analysis chooses equal-share ownership, as in Q177–Q178, and holds the scale normalization fixed through the flip. Interpreting each occurrence as an independent unit contribution would give 5 copies per edge initially, then differing multiplicities. The readout convention is consequential.

Let $B_d:C_d\to C_{d-1}$ be the signed simplicial boundary. Let $B$ be the total boundary and $A=B-B^\top$ on each carrier. The parameter $s$ is continuous generator time. The UD-Physics switch ledger uses this sign. The UD 600-cell reduced-dynamics note §1 uses the opposite overall sign at unit weights. Reversing the sign reverses first derivatives, and preserves the second derivative and acceleration comparison. Reversing the vertex preparation as well restores the positive initial rate. All numerical values below use the ledger sign.

At a prescribed triangular face $f=012$, replace $0123,0124$ by $0134,0234,1234$. These are local labels. The full complex has 601 tetrahedra after the event. Keep the exterior unchanged. Use the rational chain map of the state-transport note. Its degree-zero map is identity and its edge map $J$ keeps all old edges and puts zero on the new edge $34$. The face map obeys $B_2^+ M_2=J B_2^-$. This is one prescribed transition. A physical trigger, counting measure over sites, event duration, and reverse evolution are outside this assumption.

For the test only define $a_\star=a_0\sqrt{S/60}$ for $S>0$ with $a_0>0$ fixed. Derivatives are in $s$ unless a proper-time derivative is shown explicitly. The witness uses a constant unit lapse in native units. A discrete event index supports differences, and requires an interpolation or dynamical clock for these derivatives.

## 2. Exact local jump formula

Write $x=c_1$, $v=x'=-B_1^\top c_0+B_2c_2$, and $L_1=B_1^\top B_1+B_2B_2^\top$. On either fixed side, $B^2=0$ yields

$$
x''=-L_1x,\quad S'=2x^\top v,\quad
S''=2\|v\|^2-2\|B_1x\|^2-2\|B_2^\top x\|^2 .
$$

For the switch, $x^+=Jx^-$, $B_1^+J=B_1^-$ and $v^+=Jv^--(c_{0,4}-c_{0,3})e_{34}$ in the orientation $3\to4$. The added component is perpendicular to $Jx^-$. Thus $S^+=S^-$ and $(S')^+=(S')^-$ for every state. The squared norm of the velocity picks up the square of the vertex difference. The old internal triangle disappears and the three triangles incident to the new edge appear. With $b_g$ the oriented boundary column of face $g$, define

$$
\mathcal J_f=(c_{0,4}-c_{0,3})^2+
   |b_{012}^\top x^-|^2-\sum_{i=0}^2 |b_{i34}^\top Jx^-|^2 .
$$

Direct subtraction gives

$$
[S'']=2\mathcal J_f,\qquad
\left[\frac{a_\star''}{a_\star}\right]=\frac{\mathcal J_f}{S},
\qquad [z]=z^+-z^- .
$$

This is a difference of one-sided derivatives. There is no delta impulse in the first derivative of the scale. The result concerns native acceleration. For a shared smooth lapse $N>0$, the proper-time acceleration jump is $\mathcal J_f/(N^2 S)$. The individual signs below use constant lapse. The form $\mathcal J_f$ is computable before the event once a site is supplied. It neither selects the site nor supplies a source of physical energy.

## 3. Counterexample on the full 600-cell

Use $c_0=r e_0$, $c_2=c_3=0$. Prepare a unit outgoing edge from vertex 0. In A the edge belongs to the removed triangle, $x=e_{01}$. In B it runs from the same equator vertex to one apex, $x=e_{03}$. An exact coordinate reflection fixing 0 maps the first edge to the second on the old 600-cell. The script verifies its action on all old simplices. The induced signed permutation is orthogonal, commutes with $A$, and preserves degree. Therefore $S_A(s)=S_B(s)$ for every pre-event time, including all derivatives, if the initial data are these states evolved backward from the switch. The prescribed site is held fixed in the comparison. Alternatively hold the full initial state fixed and reflect the site.

Every vertex initially has degree 12 and each edge belongs to five triangles. Thus $S=1$, $S'=2r$, $\|v\|^2=12r^2$, and $\langle x,L_1 x\rangle=2+5=7$. This gives $a_\star''/a_\star=11r^2-7$ before the switch. The two jumps are $+1$ and $-1$. Opposite signs occur for **every** $6/11<r^2<8/11$. The rational $r=4/5$ was chosen to demonstrate the open interval. It is a test preparation, with no observational fit.

| Native observable | Before, both | After A | After B |
|---|---:|---:|---:|
| Tetrahedra | 600 | 601 | 601 |
| Total support $S_\mu$ | 41/25 | 41/25 | 41/25 |
| Unique-edge stock $S$ | 1 | 1 | 1 |
| Unweighted edge occurrences, squared sum | 5 | 4 | 6 |
| $S'$ | 8/5 | 8/5 | 8/5 |
| $S''$ | 34/25 | 84/25 | −16/25 |
| $a_\star'/a_\star$ | 4/5 | 4/5 | 4/5 |
| $a_\star''/a_\star$ | 1/25 | 26/25 | −24/25 |
| $-a_\star a_\star''/(a_\star')^2$ | −1/16 | −13/8 | 3/2 |

In the replay's global indexing, the common face is $(0,78,81)$, the two apices are $(84,87)$ and the chosen edges are $(0,78)$ and $(0,84)$. The coordinates and reflection axis are recorded in results.json. One sign convention for the whole generator suffices for the comparison.

**Independent calculation within this run.** For the fixed preparation A, every original face gives a legal alternative combinatorial move. The code checks all 1,200 separately, starting from the original carrier each time. It computes the answer from local degree changes and again by reconstructing each entire post-event complex and applying the signed incidence generator twice. The two methods agree at all sites.

| $a_\star''/a_\star$ after the event | Number of sites |
|---:|---:|
| −24/25 | 5 |
| −8/25 | 5 |
| 1/25 | 1,170 |
| 17/25 | 15 |
| 26/25 | 5 |

There are ten decelerating sites in this particular enumeration. Counts are combinatorial multiplicities. A probability would require a measure on preparations and a transition kernel. An FLRW sector could exclude these inhomogeneous states. Any such restriction must be specified and its preservation by the flow and the allowed moves established.

**NO-GO, scoped.** There is no deterministic single-valued law for the post-switch acceleration from the history of $S$, total support, the carrier and prescribed move alone over all the declared preparations. Even the entire old scalar history and knowledge of the chosen face leave an ambiguity. The local quantity $\mathcal J_f$ suffices for the jump given the incoming acceleration. Future evolution of this quantity is an additional closure question.

## 4. Symmetry averaging and the support-jump control

**EXACT CONDITIONAL.** The ambiguity persists for covariance ensembles invariant under every simplicial symmetry of the original 600-cell. This strengthens the result beyond a localized preparation. It concerns the scale of the mean edge stock $\bar a=a_0\sqrt{\bar S/60}$ with $\bar S=\mathbb E\|c_1\|^2$. The arithmetic mean of individual square-root scales would be a different observable. Finite group invariance is the tested symmetry, with the FLRW continuum identification still open.

Take zero-mean real preparations with block covariances in degrees $0,1,2,3$ given by
$$
C_G=\frac{\mathrm{diag}(B_1B_1^\top,B_1^\top B_1,0,0)}{1440},\qquad
C_C=\frac{\mathrm{diag}(0,B_2B_2^\top,B_2^\top B_2,0)}{3600}.
$$
The denominators are the incidence traces $2(720)$ and $3(1200)$. Both are positive semidefinite and can be realized by centered Gaussian laws. The gradient preparation G concentrates edge power in $\mathrm{im}\,B_1^\top$. The curl preparation C concentrates it in $\mathrm{im}\,B_2$. Both covariance matrices commute with the old skew generator by $B_1B_2=B_2B_3=0$ and with every signed simplicial automorphism. Therefore the undisturbed covariance is stationary. Both have $\bar S=1$, $\mathbb E S_\mu=2$ at every earlier time.

Fix a legal face before observing the state, or sample a face independently of the state. The mean response below is the same for any site. A state-conditioned choice of face requires conditioning the input covariance.

| Contribution to $\mathbb E\mathcal J_f$ | G, numerator over 1440 | C, numerator over 3600 |
|---|---:|---:|
| Vertex difference on the new edge | 24 | 0 |
| Removed triangle circulation squared | 0 | 21 |
| Subtract the three new circulations squared | −6 | −30 |
| **Mean acceleration jump at unit mean edge stock** | **$1/80$** | **$-1/400$** |

For G, the apices are nonadjacent old vertices of degree 12. Gradients have zero old circulation. Each new triangle has a missing gradient contribution on the zero-initialized apex edge, giving variance 2 before normalization. For C, the diagonal entry of $(B_2^\top B_2)^2$ is $3^2+3(5-1)=21$. Each new triangle uses two old legs of variance 5 apiece. The legs have no common old triangle because the apices were nonadjacent. The three variances sum to 30. These are covariance contractions, with no statistical sampling error.

### Equalizing the mean total support change

Under the rational cap map, a unit internal face $f$ maps to $b$, the mean of the two oriented caps. Its six nonzero face coefficients have magnitude $1/2$, so $\|b\|^2=3/2$ and $B_2^+b=J B_2^- f$. In C, write $c_2=B_2^\top z/\sqrt{3600}$ for identity-covariance $z$ on the old edges. The internal component $u$ equals $b^\top y$ for the six old cap amplitudes $y$, by the boundary identity. Its variance is $3/3600$. The face stock increment is $2u(b^\top y)+u^2/2=5u^2/2$, averaging $1/480$. The unaugmented G preparation has zero support increment.

Add an independent mean stock $5/4$ in the normalized top fundamental cycle to G and the same mean stock in the normalized constant vertex mode to C. Both are harmonic before and after the switch. The chain map sends the old positive fundamental chain to the new one, hence multiplies this top **stock** by $601/600$. The constant vertex is fixed. This controlled extra stock was determined by solving $(5/4)/600=1/480$ to match outcomes, and has no status as a predicted coefficient. The two ensembles now have mean support $13/4$ before and $1561/480$ after. The mean stock jump is identical. All edge histories and acceleration jumps above persist.

### Positive common expansion rate

To avoid a turning-point interpretation, form the same covariance mixture in each arm, with weight $\eta$ on a common growing preparation and $1-\eta$ on the corresponding matched ensemble. The added preparation is $c_0=z/\sqrt{1440}$, $c_1=-B_1^\top z/\sqrt{1440}$, $c_2=c_3=0$ for identity-covariance vertex $z$. It is invariant under the old simplicial symmetries. At the switch it has $\bar S=1$, $\bar S'=2$, $\bar S''/2=-12$, $\mathbb E\mathcal J_f=-1/360$. In detail, $v=x$ and $\mathrm{tr}(L_0^2)/\mathrm{tr}(L_0)=13$ on a 12-regular graph for $L_0=B_1B_1^\top$. The new vertex and three incomplete triangle terms contribute $(2-6)/1440$.

Consequently the pre-event mean scale histories are identical, the mean support histories and their jumps match, and the common incoming logarithmic rate is $\eta$. For $j_G=1/80$ or $j_C=-1/400$,
$$
\left(\bar a''/\bar a\right)^+=-12\eta-\eta^2+(1-\eta)j_{G,C}-\eta/360.
$$
Every $0<\eta\le 1/2000$ gives opposite signs. For G the positive expression decreases with $\eta$ and remains positive at the right endpoint. For C all terms are negative. The exact endpoint replay gives $58429/9000000$ and $-153007/18000000$, respectively. The weight is a constructed counterexample parameter. It carries no clock calibration or observational input.

The additional script contracts the linear maps with independent coordinates and applies the full signed generator twice, including transport of the internal face. It also constructs consistent orientations on the 600- and 601-tetrahedron fundamental cycles, checks their common exterior and verifies both harmonic modes. The matching statement concerns means. No pathwise equality of the two random laws is required or implied.

**Consequence.** Symmetry of the original ensemble, a prescribed state-independent event, the complete mean scale history, and the mean total stock including its event change still fail to select the sign of the outgoing acceleration. The distribution of edge power across gradient and curl sectors is a concrete discriminant. More general spectra and correlations within each sector may also matter.

### A discriminating calculation within this family

Let $f$ be the G weight in a convex covariance mixture of the matched stationary ensembles, before adding the common growing component. The mean edge stock of each arm is one. At rest, the acceleration jump is
$$
\frac{f}{80}-\frac{1-f}{400}=\frac{6f-1}{400}.
$$
It changes sign at $f=1/6$. With the additional common growing weight $\eta$, the outgoing acceleration becomes $-12\eta-\eta^2+(1-\eta)(6f-1)/400-\eta/360$. At the test value $\eta=1/2000$ its zero is $153007/269865$. These thresholds refer only to the specified mixtures and observables. The first is a change of sign in the jump at rest. The second is a change of sign in the total outgoing acceleration at a positive incoming rate.

## 5. Stress–energy and the missing volume law

For signature $(-,+,+,+)$ and zero shift, the general symmetric 3+1 extension of a measured spatial stress $\Pi_{ij}$ relative to a unit slice normal $n$ has

$$
T_{\tau\tau}=N^2\rho,\quad T_{\tau i}=-Nj_i,\quad
T_{ij}=\Pi_{ij}=p h_{ij}+\pi_{ij},\qquad
p=\tfrac13h^{ij}\Pi_{ij},\quad h^{ij}\pi_{ij}=0 .
$$

The spatial block leaves one normal density and three momentum components unspecified. Vacuum form requires $j_i=0$, $\pi_{ij}=0$, $p=-\rho$, hence $T_{\mu\nu}=-\rho g_{\mu\nu}$. With this signature a positive cosmological constant appears as $+\Lambda g_{\mu\nu}$ on the geometric side. Its equivalent positive-density stress is $-\Lambda g_{\mu\nu}/(8\pi G)$. The manifest’s positive metric multiple requires an explicit side, sign and normalization before use.

If one **assumes** an effective GR fluid inversion with constant $G$, continuous $N,N'$ and no separate discontinuous geometric term, $[a_\star]=[H]=0$ implies $[\rho_{\rm eff}]=0$ and
$$
[p_{\rm eff}]=-\frac{\mathcal J_f}{4\pi G\,N^2 S}.
$$
The two preparations would require opposite pressure changes at the same density. This conditional inversion diagnoses the information loss. It does not derive a packet tensor. For a standalone pure vacuum with invariant density the jump must vanish under these hypotheses.

**Fixed-shell control.** The UD-Physics integer-coordinate bipyramid has old Euclidean volumes $(3/2,3/2)$ and new volumes $(1,1,1)$. Both totals are 3. In any genuine fixed-region geometric subdivision, additivity gives $\Delta V=0$. The abstract 600-cell flip was a combinatorial construction and supplies no new physical volume through this argument. A pressure estimate $-\Delta E/\Delta V$ at the fixed-shell switch is undefined. A change in stock at a switch is allowed by other states of the chain map, and requires explicit energy and exchange modeling.

For an isotropic material with proper volume $V$ and net energy input per proper volume per proper time $\mathcal Q$, the continuum comparison is
$$
D_t(\rho V)=-pD_t V+V\mathcal Q,\qquad
D_t\rho+3H(\rho+p)=\mathcal Q .
$$
For $H\ne0$, $p=-\rho$ is equivalent to $D_t\rho=\mathcal Q$. A constant density requires zero net exchange in a vacuum sector. A dimensionless defect trace supplies neither this exchange rate nor a metric derivative. Even if an energy $E_*$ were known at $V_*$, the constitutive family $E(V)=E_*(V/V_*)^\gamma$ agrees there for every $\gamma$ and gives $p=-\gamma\rho$ under variation at fixed material state. The pressure test needs a volume response at fixed data.

With the stipulated $49/36864$ and $1/(9\pi^2)$, the arithmetic coefficient is $49/(2654208\pi^3G_{\rm eff})$. The 192-state count alone does not imply a squared trace. The manifest supplies the trace as an input here. A dimensionless trace and coupling require an inverse-area scale to act as geometric $\Lambda$ in dimensionful GR. That scale is OPEN.

### Corrections to the supplied stress discussion

- For conserved packet number density $n$ and a density-independent $V_{\rm eff}$ and $\lambda$, $\epsilon=V_{\rm eff}n+\lambda n^2/2$ gives $p=n\partial_n\epsilon-\epsilon=\lambda n^2/2$. The pure quadratic piece has $w=1$. The mixture has $w=p/\epsilon$ when $\epsilon\ne0$. Density-dependent couplings introduce extra derivatives.
- With the displayed negative-time convention a canonical minimally coupled scalar has Lagrangian $-\tfrac12 g^{\mu\nu}\partial_\mu\phi\partial_\nu\phi-U$. For a homogeneous field, $\rho+p=(D_t\phi)^2$. Exact equality requires zero velocity, and a persistent constant solution of the unsourced equation requires $U'=0$. A positive potential with small kinetic energy gives an approximation.
- Genesis v0.7 §2 reports $\mu^2=67.2$ and $n_s=-43.8$ in a failed analogy. Its tabulated $2(0.75)(0.67)=1.005$ differs from its displayed $1.11$. Using the displayed $H_g=0.129$ gives $1.005/(0.129)^2\approx60.39$. Section 1 also reports a different tilt range. The values need a traceable computation before reuse. The qualitative large-ratio diagnosis alone gives no vacuum equation of state.

## 6. Curvature, time and boundedness

Assume a unit round 3-sphere, $c=1$, $dt=N ds$ and $N>0$. The scale ansatz implies
$$
H=\frac{S'}{2NS},\qquad
\frac{D_t^2a_\star}{a_\star}
=\frac{1}{N^2}\left[\frac{S''}{2S}-\frac{(S')^2}{4S^2}
-\frac{N'}{N}\frac{S'}{2S}\right].
$$
A consistent time reparametrization changes the lapse and coordinate derivatives together, leaving $H$ invariant. The ADM lapse is a gauge multiplier in GR. The project needs a clock map or a relational duration law for the generator, including the interpolation if the supplied variable is an event count. The kinematic substitution does not supply an Einstein constraint.

Under the GR dust-plus-vacuum equations, with $H\ne0$ and $\chi=1/(a_\star^2H^2)=60/(a_0^2 S H^2)>0$, a closed slice obeys
$$
\Omega_k=-\chi,\qquad \Omega_m+\Omega_\Lambda=1+\chi,\qquad
q=\tfrac12\Omega_m-\Omega_\Lambda .
$$
These relations follow with the critical density as denominator. They exclude the simultaneous identification of $5/16$ and $11/16$ as the two complete critical fractions for a finite closed slice. Radiation and other sectors are set to zero for this comparison only.

| Convention | $\Omega_m$ | $\Omega_\Lambda$ | $q$ |
|---|---:|---:|---:|
| Flat two-component reference | $5/16$ | $11/16$ | $-17/32$ |
| Closed with fixed composition shares | $(1+\chi)5/16$ | $(1+\chi)11/16$ | $-(1+\chi)17/32$ |
| Closed with fixed $q$ | $5/16+2\chi/3$ | $11/16+\chi/3$ | $-17/32$ |

The last row is inverse bookkeeping. The middle row preserves the supplied matter-to-vacuum ratio. Both reduce to the same reference as $\chi\to0$. The two rows express alternatives requiring an upstream normalization choice. The fixed-composition row applies at the comparison epoch. Separately conserved dust and vacuum scale differently over an expanding history. The current manuscript §11 includes radiation and uses a flat line element.

**Fixed-carrier limit.** With positive unit metric and autonomous skew $A$, $S\le S_\mu(0)$, so $a_\star\le a_0\sqrt{S_\mu(0)/60}$. The finite orthogonal evolution is recurrent and its scalar readout can also be constant. The bound alone excludes unbounded expansion, and allows finite growth intervals. With the same fixed normalization and isometric cross-carrier maps, even arbitrarily many births leave this upper bound intact. A different scale readout, changing metric, or increased accessible support is a separate model choice. A weighted skew flow requires a compatible norm bound. The statement that a closed carrier can only oscillate requires qualification.

## 7. Source and claim ledger

- **Verified project inputs.** UD Coefficient Provenance Ledger v0.39, Q165, Q169–Q170, Q174–Q179, SHA-256 1281aa8454013fbbdbcf8ada07af0aefe81014003f25a27f3929ad43afffae63. The local Distinction Dynamics manuscript PDF, p. 6 §11 Eqs. (30)–(31), SHA-256 909ac4bfbb07ab815d15463648278877a7452989797589bf630564a0afa9f1ef. Genesis Simulation Results v0.7 §§1–2, working document, 9 March 2026 file record.
- **Geometry.** [UD 600-cell and Hopf-sector assessment v0.1, declared carriers and quaternionic construction](https://github.com/ud-tetra/UD/blob/2eeca91844a381b4ac2d5b604aaaf59e853eff0c/docs/UD_600Cell_Hopf_Sector_Assessment_v0.1.md) and [reduced dynamics v0.1 §1](https://github.com/ud-tetra/UD/blob/2eeca91844a381b4ac2d5b604aaaf59e853eff0c/docs/UD_600Cell_Reduced_Dynamics_v0.1.md).
- **Switch model.** [Boundary-fixed state transport v0.1, 2→3 rational map](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-state-transport/README.md), [switch support ledger v0.1, object and exact finite result](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-switch-ledger/README.md), [bipyramid coordinates, main](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/pachner-boundary-observability/audit.py).
- **Manifest.** [v2.7 release summary, Table 1 rows 13–14](https://docs.google.com/spreadsheets/d/14p6LFb_rEQt9aKoupP0OJI0nyXSRdqMHsyY-T2JcJgQ/edit#gid=423898345&range=A13:E14) and [Table 2 rows 16–18](https://docs.google.com/spreadsheets/d/14p6LFb_rEQt9aKoupP0OJI0nyXSRdqMHsyY-T2JcJgQ/edit#gid=2098211410&range=A16:D18). Summary modified 14 December 2026. It labels the deceleration entry structural and the vacuum density candidate. The $5/16,11/16$ decomposition and scale ansatz are supplied hypotheses. The new interpretations above are a development amendment.
- **Source limitations.** The local packet_field_equation.md and master_action.md files are reconstructed placeholders. The named Discrete_Einstein_Spacetime and Higgs_Mass___Dark_Energy texts and full v2.7 §5 were not recovered in this pass. Their quoted formulas are tested as supplied. The 3+1 tensor expression is a general completion with free normal data. No source-selected microscopic stress is asserted.
- **Continuum comparisons.** [Carroll, The Cosmological Constant, §§1–2](https://ned.ipac.caltech.edu/level5/Carroll2/Carroll.html), [Wands, De-Santiago and Wang, Inhomogeneous vacuum energy](https://arxiv.org/abs/1203.6776). [Canonical general relativity, lecture II, slide 10](https://www.cosmo-ufes.org/storage/11901/a24bf93b-7380-4c12-9893-7a9f1ea0b7d6/lect.notes-2.pdf#page=10).
- **Execution.** Constructor calculation in Python 3.12.16 with integer coordinates in $\mathbb Z[\phi]$ and rational state arithmetic. Run `python verify.py` and `python ensemble.py` from the extracted folder and compare standard output to `results.json` and `ensemble_results.json`, respectively. No external dependencies. The supplied reference values were exposed before the analysis. No coefficients were inferred from measurements. No registry or public-site update.

**Next discriminant.** Test whether the source selects a fraction of edge power in the gradient sector and fixes the covariance within both sectors. Specify a source-based admissibility rule for switch faces. Test whether the range of $\mathcal J_f$ at fixed scalar data contracts to a singleton and whether that class is preserved. If the range persists, a scalar autonomous law needs additional state. Separately, a pressure derivation needs a physical volume variation and an energy-exchange observable.
