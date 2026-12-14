# Selected-session proof dossier v1.0

14 December 2026. Discovery development; no registry entry. **Physical Promotion = 0.**

This dossier supplies written arguments and exact finite certificates for the selected research visible in this conversation. It is a retrospective consolidation after target exposure, not a target-blind preregistration. `verify_session_proofs.py` is a separate SymPy implementation by the same constructor. Neither it nor the recovered replays is nonconstructor review. Original reports and code are preserved in the two byte-verified input archives.

## P1. Counts and fractions: exact only for declared objects

**Objects and assumptions.** Let V={0,1,2,3}, K be the filled simplex on V, P its three unordered opposite-edge pairs, Theta={0,1}^P, and X=Aut(K)×Theta. These are finite sets, not particle lists. For the defect count additionally declare D={e}×(Theta minus {0}), choosing the identity exposure/reference fiber. No physical probability law is assumed.

**Proof.** Every vertex permutation preserves the complete simplex, so Aut(K)=S4 and has 4!=24 elements. Three independent binary labels give |Theta|=2^3=8. The stipulated Cartesian product therefore has |X|=24·8=192. The declared D contains 8−1=7 elements, and its complement has 192−7=185. Thus the count fractions are 7/192 and 185/192. The five-dimensional real traceless-symmetric operator space has dimension 3(3+1)/2−1=5. Dividing the first fraction by five gives 7/960, whose reciprocal is 960/7; 192=2^6·3 and 960=2^6·3·5. Each factor's object remains distinct.

**Scope and counterexample.** An explicitly uniform law on X would make |D|/|X| a probability; without that law it is only a ratio. Alternative defect rule D1={e}×{theta: Hamming weight(theta)=1} has cardinality 3 and is invariant under permutation of the three pair coordinates. Hence relabeling symmetry and the carrier alone do not force the seven-element selection. Five response dimensions do not select a physical coupling, a unique invariant metric scale, or equal dynamical allocation. This is the conditional exclusivity boundary in the pinned `AW5_STRUCTURAL_EXCLUSIVITY_AND_GAP4_DRAFT.md` §1, not a physical promotion of a historical ledger ratio.

## P2. A step law does not determine screening depth

**Domain.** X_n is a positive real scalar, n is a nonnegative integer, X0>0 is fixed, and r=185/192 is an *assumed scalar response per step*. A scalar step law is not inferred from P1's count ratio.

**Theorem and proof.** If X_(n+1)=r X_n, induction gives X_n=X0 r^n: the statement holds at zero; multiplication by r proves each successor. Since 0<r<1, r^n strictly decreases with n, so all finite stopping depths give distinct outputs. For every N≥0, the prefix (X0,...,X0 r^N) obeys exactly the same step rule. The step rule therefore admits every N and cannot single one out.

If one instead specifies an observed target Y in (0,X0], the inverse equation gives n=log(Y/X0)/log(r). It supplies an exact integer depth only if that number is a nonnegative integer. Selecting a nearest/best-matching integer is a target-informed inverse problem. An independently selected boundary, endpoint, path or stopping condition may determine a depth, but is extra information.

**Infinite series.** If a separate model genuinely has contributions a_k=a0 r^k, then sum_(k=0)^infinity a_k=a0/(1−r), and the absolute tail after order N is |a0| r^(N+1)/(1−r), by the geometric-series identity. Choosing N to meet a declared error tolerance is numerical truncation, not a theorem that a physical system performs N processes. This series is an illustration, not a recovered UD screening law. Amplitude and energy factors can also differ by squaring; their types must be declared.

## P3. Six edges are not a selected six-step closed route

**Objects.** Use only the unweighted undirected K4 one-skeleton, with real oriented edge chains and the signed vertex-edge boundary B1. A one-use closed trail is a walk using every undirected edge exactly once and returning to its start; it is a stricter object than an arbitrary product of six contacts.

**Cycle dimension.** For a connected graph, B1 has image equal to the zero-sum vertex subspace: its columns have zero sum, and differences along a spanning tree span that subspace. Hence rank B1=V−1=3, and dim ker B1=E−V+1=6−4+1=3. Six edges do not mean six independent cycles.

**NO-GO under the one-use hypothesis.** In a closed trail every arrival at a vertex pairs with a departure, so the number of used incident edges at every vertex is even. K4 has degree three at every vertex. Therefore no closed trail can use each of its six edges exactly once. The graph does have triangles and four-edge simple cycles; triangle traversal can be repeated arbitrarily often. No unique screening count follows from the edge count.

This does not refute a six-factor formula for separately specified edge interactions, an open itinerary with appropriate repeated edges, or a perturbative diagram expansion. Those require their own interaction/composition rules. The archived master's six-edge screening statement is preserved as source stratum, not promoted by this obstruction.

## P4. Finite clocks and continuous-mode recurrence

**Finite clock.** Let x_(n+1)=x_n+a modulo m, with m≥1. Return after n>0 means m divides na. Write d=gcd(a,m), a=d a', m=d m', with gcd(a',m')=1. The condition is m' divides n, so the smallest return is m/gcd(a,m). Independent clocks with a common update tick return jointly at the least common multiple of their individual periods. Coupling/gating changes the joint map and requires recalculation. This proof supplies no seconds scale.

**Continuous modes.** If both nonzero modes of frequencies sqrt(3) and sqrt(5) return with their full phases at T>0, then sqrt(3)T=2pi k and sqrt(5)T=2pi l for nonzero integers k,l, forcing sqrt(5/3)=l/k. This is irrational: in 3l^2=5k^2, the exponent of prime 5 is even on the left and odd on the right. Thus there is no common full-flow period. A single active mode has its own period; projected, approximate or projective recurrence is a different claim. The source's event count is not automatically a physical clock.

## P5. Four-coordinate invariant module and energy

**Source-bound objects.** K has tetrahedra 0123 and 0124, sorted orientations and all their faces. The chain dimensions are (5,9,7,2). Write D for the full signed boundary and A=D^T−D, with unit simplex metric and normalized real time tau. Let B3:C3→C2 be the seven-by-two block. Each tetrahedron has four faces; the common face 012 has coefficients −1 in both columns, with no other common face. Therefore

M=B3^T B3=[[4,1],[1,4]], and M^−1=[[4,−1],[−1,4]]/15.

Define z=(q,v) in R^2×R^2 and Jz by c3=q, c2=B3 M^−1v, c0=c1=0. Boundary nilpotency gives B2 B3=0. Applying A yields c3'=B3^T c2=v and c2'=−B3q; hence AJ=JA4 for A4=[[0,I],[-M,0]]. J has rank four because its top block and B3 both have rank two. This proves invariance, not just agreement of eigenvalues.

The pullback J^T J=diag(I,M^−1)=H4 follows from (B3 M^−1)^T(B3 M^−1)=M^−1. Consequently H4 A4+A4^T H4=0 and H4-energy z^T H4z/2 is conserved. Unit vectors (1,1)/sqrt(2) and (1,−1)/sqrt(2) have stiffness eigenvalues 5 and 3. Their normalized frequencies are sqrt(5), sqrt(3), and for q(0)=(1,0), v(0)=0:

q1=[cos(sqrt(5)tau)+cos(sqrt(3)tau)]/2,
q2=[cos(sqrt(5)tau)−cos(sqrt(3)tau)]/2.

This is excitation exchange in the declared model, not evidence of particle binding or a measured energy unit.

## P6. Complementary readout, exact decoding and bounded sample errors

Define ideal normalized outputs yF=−(v1+v2)/5 and yP=v1−v2. Then yF'=q1+q2 and yP'=−3(q1−q2). Therefore

q1=(yF'−yP'/3)/2, q2=(yF'+yP'/3)/2,
v1=(−5yF+yP)/2, v2=(−5yF−yP)/2.

This supplies an explicit inverse to [C4;C4 A4], proving rank four. Either channel alone loses an entire normal mode and has rank two, verified independently by its observability matrix.

For h=1/4, harmonic evolution y(t+h)=cos(wh)y(t)+sin(wh)y'(t)/w gives

q1+q2=sqrt(5)[yF(t+h)−cos(sqrt(5)h)yF(t)]/sin(sqrt(5)h),
q1−q2=−[yP(t+h)−cos(sqrt(3)h)yP(t)]/[sqrt(3)sin(sqrt(3)h)],
v1+v2=−5yF(t), v1−v2=yP(t).

For nu>0, if each of the four normalized voltage samples has additive error at most nu, sin x≥x−x^3/6 on these intervals yields sin(sqrt(5)/4)>1/2 and sin(sqrt(3)/4)>2/5. The first inequalities reduce exactly to 5·91^2>192^2 and 3·155^2>256^2. Using |cos|≤1, the sum-coordinate error is <4sqrt(5)nu<9nu and difference-coordinate error <5nu/sqrt(3)<3nu. Thus each q error is <6nu and each v error ≤3nu. Since the largest eigenvalue of M^−1 is 1/3,

||delta c||^2=||delta q||^2+delta v^T M^−1 delta v <72nu^2+6nu^2=78nu^2<81nu^2.

Hence ||delta c||<9nu for nu>0; at nu=0 reconstruction is exact, so the inclusive form ||delta c||<=9nu holds for every nu>=0. This is a deterministic ideal-model bound; calibration, sample timing, offsets and finite-load model error are additional. It is not an information-capacity or empirical-noise theorem.

## P7. Passive LC analogue: state and SI scaling

**Assumed apparatus.** Two loops each have one inductor L>0 and three exclusive capacitors C>0, plus one shared capacitor C; direct primary mutual inductance and parasitics are neglected. Signed capacitor charges X in R^7 and loop currents I in R^2 satisfy Xdot=−B3 I and L Idot=B3^T X/C. For tau=t/sqrt(LC), q=I/I0 and c2=X/(I0 sqrt(LC)), balanced preparation X in im B3 realizes P5.

Indeed q'=B3^T c2=v; differentiating gives v'=−Mq. Also X has the required c2=B3 M^−1v because B3 has full column rank. Physical energy E=L I^T I/2+X^T X/(2C)=L I0^2 H4, by P5. The five components in ker B3^T are constant offsets in the ideal circuit; they vanish only by preparation/calibration and add their own capacitor energy if present.

For mesh charges Q with X=−B3Q, I=Qdot and momentum Phi=L I, the Hamiltonian is Phi^T Phi/(2L)+[3Q1^2+3Q2^2+(Q1+Q2)^2]/(2C). The shared term gives Q1Q2/C before diagonalization. Angular frequencies are sqrt(5)/sqrt(LC) and sqrt(3)/sqrt(LC); ordinary frequencies divide these by 2pi. Thus L,C,I0 are physical design/calibration inputs, not derived universal UD constants. A drive voltage U adds input power I^T U; in normalized variables q''=−Mq+u', not −Mq+u.

The shared-face voltage normalized by I0 sqrt(L/C) is yF. An open-circuit secondary with mutual vector mu(1,−1) has emf UP=−mu d(I1−I2)/dt; its normalized negative output is yP. Nonzero mu is an independently calibrated gain. This proves a model correspondence, not a manufactured apparatus or a fundamental ontology.

## P8. Finite apparatus, exact loss and strict modal decay

Let Cs=C+Cp>0, with Cp≥0, and Cb=diag(C,...,Cs,...,C). Add shared probe conductance Gp≥0 and secondary current J with resistance Rs>0, self-inductance Ls>0 and mutuals mu(1,−1). The inductance matrix is Lmat=[[L I2,mu d],[mu d^T,Ls]]. It is positive definite exactly when LLs>2mu^2, by the Schur complement.

Write V=Cb^−1X and VF=e_s^T V. The declared equations are

Xdot=−B3 I−Gp e_s VF,
Lmat (Idot,Jdot)^T=(B3^T V,−Rs J)^T.

Differentiating E=X^T Cb^−1X/2+(I,J)^T Lmat(I,J)/2 cancels the two primary cross terms V^T B3 I, leaving Edot=−Gp VF^2−Rs J^2. This is stored electrical energy plus explicitly modeled losses; it excludes digitizer, control, recording, reset and renewal costs.

**Cubic derivation.** Let i+=I1+I2, and let a+ be the sum of signed exclusive capacitor charges contributing to the two primary loop voltages. Then adot+=−3i+, L idot+=a+/C−2VF, and Cs VFdot=i+−Gp VF. Elimination in the exponential ansatz gives

p+(s)=LC Cs s^3+LC Gp s^2+(3Cs+2C)s+3Gp.

For i−=I1−I2, the difference charge obeys adot−=−3i−, L idot−+2mu Jdot=a−/C, and Ls Jdot+mu idot−=−Rs J. Eliminating a−,J gives

p−(s)=(LLs−2mu^2)s^3+L Rs s^2+(3Ls/C)s+3Rs/C.

If Gp>0, mu≠0 and the stated positive parameters satisfy the Schur condition, both cubics have positive coefficients and their bc−ad margins are 2LC^2 Gp and 6Rs mu^2/C, respectively.

**Self-contained stability argument.** Normalize a positive-coefficient cubic to s^3+b s^2+c s+d. It has no nonnegative real root. If it had a complex pair u±iv with u≥0, its third root would be −b−2u, and direct multiplication gives bc−d=−2u[(b+u)^2+v^2]≤0. Therefore bc>d rules out that pair and forces all roots to have negative real part. Applying this to p± proves strict decay of the six modal dynamics. Four constant offsets remain at the exact benchmark; no claim of decay of all ten states is made. At Gp=0 or mu=0 the strict conclusion can fail.

At L=C=Ls=1, mu=1/10, Rs=10, Gp=Cp=1/100, the full characteristic polynomial is s^4(101s^3+s^2+503s+3)(49s^3+500s^2+150s+1500)/(101·49); the two-channel derivative observability rank is six. The separate symbolic implementation checks these finite identities exactly. Loaded-state inference must use these six dynamics; the ideal four-sample decoder is not an exact decoder of this apparatus.

For Gp=0 and no pickup loading, common stiffness changes to [3+2C/(C+Cp)]/(LC), while the difference stiffness stays 3/(LC). If Cp/C≤1/100, the common-frequency ratio is at least sqrt(503/505)>499/500. This tolerance is conditional design algebra, not a measured component specification.

## P9. Bipyramid spectra, readout degeneracy and metric-controlled refinement

The recovered bipyramid package defines three distinct carriers: five-spoke graph (6,5,0,0), filled two-tetrahedron complex (5,9,7,2), and hub subdivision (6,14,15,6). These have 11,23,41 chain coordinates. For unit metric and A=D^T−D, their squared-frequency multiplicities are respectively {0:1,1:8,6:2}, {0:1,3:8,5:14}, and {0:1,1:2,3:4,4:12,6:22}. The symbolic replay builds D afresh and checks the full characteristic polynomials, independently of the original Fraction nullity calculation. For a real skew matrix A, −A^2 is symmetric positive semidefinite; exact eigenspace nullities summing to the full dimension therefore constitute a complete finite spectrum certificate. The original 71 exact assertions additionally certify the specified port and symmetry identities.

For the graph and subdivision, the hub vertex vector h obeys L0 h=6h−1 and L0 1=0. Thus the hub diagonal resolvent is 1/(6s)+(5/6)s/(s^2+6)=(s^2+1)/[s(s^2+6)] for both models. It cannot distinguish those two carriers. The axial-difference squared frequencies are instead 1 and 4, supplying a complementary discriminator in these specified models. A port's inability to distinguish carriers is not a theorem that the carriers are dynamically equivalent.

For the weighted spoke graph, let e multiply its three equatorial incidences and b its two axial incidences. The independently checked symbolic characteristic polynomial is

z(z^2+e^2)^2(z^2+b^2)[z^4+(4e^2+3b^2)z^2+6e^2b^2].

Hence collective squared frequencies are [4e^2+3b^2 ± sqrt(16e^4+9b^4)]/2. This is an exact conditional two-weight family, not a source law fixing e,b.

**Refinement metric theorem.** Let S map coarse chains to fine chains and R retract them, with RS=I, Df S=S Dc and R Df=Dc R, as exactly certified for the supplied subdivision. Set Pi=I−SR and H=R^T R+Pi^T Pi. For any z, z^T H z=||Rz||^2+||Pi z||^2; if this is zero, z=S Rz+Pi z=0. Thus H is positive definite. The decomposition range(S) plus ker(R) is H-orthogonal, and Df preserves both summands by the chain identities. Its H-adjoint therefore preserves them as well, so Af,H=H^−1 Df^T H−Df intertwines S with Ac=Dc^T−Dc and obeys R Af,H=Ac R. Also S^T H S=I and Af,H is H-skew by direct transpose. These are exact statements for this constructed metric. The unweighted fine generator fails the same intertwiner; topology alone does not preserve the coarse clocks, and this construction does not select a material metric.

## Proof boundary and retrospective amendments

- The 44 symbolic assertions are finite exact calculations; written P1–P9 supply the general arguments and scope. Original 98 exact/14 numerical checks are replayed constructor certificates, not 112 independent theorems or experiments.
- No proof here identifies 33/256 with a Higgs observable, 64/37 with a specified dark-matter density ratio, or an unspecified expression with proton/electron masses. Those remain OPEN/SOURCE_BLOCKED, not disproved by a limited search.
- Original v0.39-based reports called G05 source-open. The pinned repository's `experiments/g05-g06-joint-proof/README.md` is an explicit later source amendment: universal G05 is retired, while restricted scalar aliases and a numerical G06 physical ratio remain separately scoped/open. This capture preserves both strata and does not reopen or promote the universal scalar.
- The video prompt is a communication artifact, not proof of its proposed physical examples. Its references and claims must remain subordinate to this proof/provenance ledger.
- Earlier user requests without recovered derivations are recorded as context only. No complete conversation export, missing image content, unexported manuscript or absent external dataset is claimed recovered.
