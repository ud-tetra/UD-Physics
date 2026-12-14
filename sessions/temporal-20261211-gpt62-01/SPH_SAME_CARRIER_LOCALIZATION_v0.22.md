# SPH v0.22 — fixed five-cell carrier localization screen

UD-Physics #492 / UD #620 / draft PR #493; HELD claim 9c04f72279025b1b87ab1d37e52ad4a6e010e16b. Pinned UD-Physics main 80525f1296a15f4a87f0efecc491679deec39b9b, UD main a1cda17a7101c6073ea1077de8f1ebe1e5327879, previous SPH 09f36067943c79f0b7fdf6fb6f90cd57174b13cc. Architect relayed independent audit with four mandatory localization constraints; audit accepted as user-supplied guidance, not separately authenticated reviewer signoff. Protocol ebcbc491f5b02e1f2c0f2f2ae5ccce20e2c4e1e3 and pre-execution correction 5935183b764c2d7b877bb17f01c49c29a823b2d1. Physical Promotion=0; SPH AGILE. No chemical targets or fitting.

## 1. Canon constraints and chosen comparison

All energies use ONE fixed complex K with tetrahedra [0123],[1234],[2345],[3456],[4567]. This is a declared sliding-window comparison, not asserted identical to a previously named chain5. All unique simplices, Hasse incidences and diamonds counted once. f=(8,18,16,5), dimension47, links104, diamonds78. D²=0; ordinary graph incidence R rank46, diamond curl C rank58, RC^T=0. Exact computation. Candidate scalar joint Hamiltonian as in pinned UD capture 2026-10-15T022222Z-codex-joint-hamiltonian-f51873da/UD_JOINT_HAMILTONIAN_THEOREM_v0.1.tex. Extension to this complex is a model choice using the same algebra, not a source-derived geometry-changing event. Species norms Npsi=Nchi=1 throughout, mu term removed as common constant, a>0 arbitrary. Retain both conjugate-representation species, no boundary sources. For fixed U, either unrestricted or identically imposed per-species density window constraints, the exact neutral variational reduction follows by minimizing the two identical conjugate matter objectives independently, setting chi=bar psi and electric momentum=0 to attain their common lower bound. Every trial satisfies nodewise Gauss, not merely total neutrality. This relation is a preparation; not asserted invariant for arbitrary time evolution.

Gauge fixing psi=r real nonnegative is legitimate for static minimization (zero amplitudes allow extra phase choices). Put U_e=-i b_e exp(i phi_e), h_ij=-exp(i phi_e), h_ji=conj(h_ij). Opposite signed diamond path products give curvature contribution kappa sum_d(1+cos(C phi)_d). Thus the reduced energy is
F(r,phi)=kappa sum_d[1+cos(C phi)_d]-4 sum_edges r_i r_j cos(phi_e), sum r_i²=1.
No change in Hamiltonian coefficients or omitted diamond terms. No separate Pauli/core force or physical metric inserted.

## 2. Exact glued flat baseline

For identity links A=D^T-D, h=iA; L=-A² block diagonal in chain grades. The highest eigenvalue z_* is the largest root of z^4-20z³+141z²-404z+376, isolated in (7286/1000,7287/1000) by exact polynomial root counts, no higher root in any grade. lambda_min(h_I)=-sqrt(z_*), F_I=-2sqrt(z_*), numerically -5.398729772582729, not -4. Exact characteristic factors reproduced by script. This is the full fixed glued identity-link baseline. Rank and curl computation alone are not used to infer arbitrary global flat holonomy equivalence. No single-cell clock carried over.

## 3. Why this is not yet a two-body separation problem

The source has one fundamental field and one conjugate field, not two independently identifiable neutral objects. Gauss neutrality and fixed global species norms cannot supply conserved identity for two lobes of these fields. A decomposition into two purported constituents is not unique or source-selected. A graph-distance label between externally imposed windows is not a dynamical relative separation coordinate. The finite chain does not have an infinity limit. Thus no E(d_eq), E(0), E(infinity) or reduced Hessian for a genuine diatomic state can be asserted. The pre-execution hard-support probes are same-carrier, equal-norm surrogate comparisons, all 78 diamonds retained:
full = unrestricted;
central = all stock in cell2's simplex set;
d4 = half stock in each of cells0 and4, disjoint and no cross Hasse link;
d3 = half stock in each of cells0 and3, excluding their shared vertex3 from BOTH windows, verified disjoint/no cross link. This last correction was registered before executing numerical minimization. It makes d3/d4 different restricted support shapes, not an isolated separation variable. No claim these masks are dynamically invariant or equal to collapsed/escaped identity regions.

## 4. Exact same-carrier negative controls and positive-kappa exclusion

Let J=abs(A_I), the unsigned connected Hasse adjacency. For any phases, v^dagger h_U v >= -|v|^T J |v|. At kappa=0, choose all phi=0 and normalized Perron matter, E=0, conjugate partner; equality attained and absolute densities of ALL global ground states are positive on every node. For constrained windows, restricted adjacency J_S with fixed norm fractions w_i, no cross links, yields lower bound F_S >= -2 sum w_i rho(J_Si) for every kappa>=0, exact at kappa=0. Central and d4 have rho_S=sqrt(8+2sqrt10), d3 rho_S=1+sqrt7. Exact adjacency polynomials verified. Numerical full rho ~4.6454529777, strictly greater than each; hence at zero kappa the unrestricted ground is extended and both separation controls and single-cell confinement are energetically disfavored. This says nothing about all possible metastable localized excited states.

New exact small-positive-kappa result without relying on numeric eigenvalues: integer degree vector w=J 1 has Rayleigh quotient 2170/473. All phi=0 gives frustrated holonomy -1 on all 78 diamonds and feasible energy E_trial=-2*(2170/473)+156 kappa for normalized w and conjugate partner. Each tested hard-support rho_S <19/5, so F_S > -38/5. For 0<=kappa<=1/100,
F_S - E_trial > 2*(2170/473-19/5)-156/100=183/11825 >0.
Thus no global minimizer in these three hard-support classes throughout this interval, on the SAME graph with equal stock. Stronger conditional dynamical exclusion: a closed trajectory from the explicitly prepared degree-vector state cannot ENTER any of those hard-support sets because H is conserved and its initial energy lies strictly below their lower bound. This is an anti-confinement margin, not a localized persistence or binding margin, and does not rule out softer localization, higher-energy metastable states, larger kappa or other geometries/actions. The inequality excludes occupation entirely confined to selected windows, not all single-site peaks. At kappa=0 both full and restricted results are exact variational minima by PF, not solver estimates.

## 5. Registered numerical screen

120 L-BFGS-B starts (4 support configurations x5 coefficient values x6 initializations), NumPy/SciPy/SymPy local container replay, seed220493, normalized nonnegative block variables, analytic gradients. Coefficients chosen for diagnostics, not source-selected physical values. Best feasible trial energies (constant mu term removed):
| kappa | unrestricted | central | d3 | d4 |
|---|---:|---:|---:|---:|
| 0 | -9.290905955 | -7.569558856 | -7.291502622 | -7.569558856 |
| 1/16 | -6.053477378 | -5.499426155 | -4.850549011 | -4.875089136 |
| 1/4 | -5.502325751 | -4.452540043 | -4.234912016 | -4.236848882 |
| 1 | -5.391874165 | -4.118515560 | -4.060686718 | -4.060685855 |
| 4 | -5.398697102 | -4.030778378 | -4.014766509 | -4.015504792 |
These are UPPER bounds on each constrained/unconstrained minimum, not energy lower bounds or certified minima; comparing upper bounds is insufficient to order true minima. At kappa=1 and4 best unrestricted optimizer trial is even above the feasible identity-link baseline; include that known bound when reporting the actual variational upper bound. Full matter eigen residual of selected unrestricted positive-kappa trials ranges ~0.00324 to0.166; not stationary to a reliable criterion. Solver success flags are insufficient; radial/phase variables at amplitude-zero boundary can conceal full variations. Restricted trial eigen residual includes forbidden directions and is expected nonzero; it is not a reduced Hessian. All trial Gauss residuals zero by construction; no dynamics integrated. No positive gauge-reduced Hessian computed, no bound molecule or collapse proven at tested positive coefficients. Exact kappa=0 and small-kappa exclusion stand independently of numerical convergence. Prior v0.21 subadditivity cannot be imported as a fixed-carrier bond result.

## 6. Two-sheet source audit

Read actual PR #473 at head 361aa2df2cc510e90a9b6e39825e63656127cdb0: title "Discovery: Whitney overlap stock and generator compatibility audit v0.1". Its successor sessions/20261123-explorer-whitney-7d2a/TWO_SHEET_v0.2.md retains tagged sheets, metric H=diag(M,M), local overlap-only skew exchange A=[[0,D],[-D,0]], overlap fraction f controls sin² transfer, nonzero coarse leakage. It explicitly assumes sheet identity and exchange rate; no physical energy/time. Pure packet swap reverses A; source has a scoped swap-even local scalar obstruction and proposed signed/internal-phase alternatives. This can inform a candidate constituent-tagging/reciprocity architecture, not yet a repulsive energy, exclusion/statistics, positive stiffness, or a closed chemical two-body sector. Do not conflate it with a separate coframe dissipation manuscript or promote it to a repulsive core. Independent source selection remains OPEN.

## 7. Four reviewer gates and disposition

1 same carrier and fixed norms: PASS_SCOPED for all declared comparators.
2 finite equilibrium separation, both lower-energy inequalities and positive reduced Hessian: OPEN / SOURCE_BLOCKED; no identity or distance variable, no stationary candidate. A Hessian must be taken on constrained Gauss sector after quotienting gauge and any residual exact phase/other symmetry directions, not on raw optimizer variables.
3 conjugate matter/nodewise Gauss: PASS_SCOPED, exact initial neutrality; no new flow test.
4 multi-cell spectrum/boundary: PASS_SCOPED for exact glued identity-link spectrum and unique incidence; no single-cell flat baseline; no general ring or physical boundary claim.

SPH gap 01 remains OPEN. Exact result shows collective transport/aggregation need not imply localization; in a specified small-kappa interval hard confinement is excluded from low-energy trajectories. Next: derive independently retained neutral constituent identity and a relational position/separation observable from source-tagged two-sheet or another source-selected matter sector, and establish stable isolated constituents before evaluating a same-carrier finite-separation potential. Test whether any canonical exclusion, competing interaction or gauge-reduced energy cost produces a repulsive core, rather than choosing one to force a molecular minimum. If no source, freeze molecular promotion; a new explicitly labeled candidate must first prove symmetry, reciprocity, conserved charges, and correct same-carrier comparators. Then solve genuine constrained relative equilibria and internal Hessian, validate basin/escape margin. No fitted chemical potentials.

Repo-wide validator/unit tests NOT_RUN (no checkout); independent non-constructor review of this checkpoint pending. Local audit script and compact results captured; full numeric phases/densities and restart energies regenerated by running script, not individually uploaded. No immutable manifest finalized. Physical Promotion=0.
