# Can three triangles make a light cone?

**Unified Dynamics · Open triangle note v0.1 · 30 December 2026 · Physical Promotion = 0**

**RESULT.** The red, green and blue tips can become one event while the blank center becomes the open rim. Flat panels give a three-sided cone. If they can bend without stretching, the same joined material also admits a round conical shape. The distinction between a shape and the arrival of a signal is testable.

[Explore the fold](fold.html) · [Checks](check_cone.py) · [Claim ledger](ledger.json)

## 1. What the drawing specifies

The source is the contributor's three-colour drawing, 30 December 2026, central region marked empty. Equilateral sides of common length $a>0$ are a modeling assumption, not a measurement of the drawing. Label the rim $A,B,C$. Each colored panel has one of $AB,BC,CA$ as its base and an outward free tip. The center is absent. A rigid triangular frame, or three fixed-distance vertex joints, keeps the base edges in place. With no central material, a paper model needs real joints at the corners. The free sides must be joined in pairs when the tips meet. Merely overlapping them does not identify points or transmit a signal.

**EXACT fold.** Let $O$ be the rim centroid. Its distance to an edge midpoint is $r=a/(2\sqrt3)$. The panel altitude is $b=\sqrt3a/2=3r$. If $n_i$ is the outward unit normal to rim edge $i$ within the plane, the tip during a simultaneous rotation $\alpha$ is
$$
T_i(\alpha)=O+(r+b\cos\alpha)n_i+b\sin\alpha\,\hat z .
$$
Each panel remains rigid. The three tips meet precisely when the transverse coefficient vanishes. Hence
$$
\alpha_*=\arccos(-1/3)\simeq109.4712^\circ,\qquad
h=b\sin\alpha_*=a\sqrt{2/3}.
$$
This is rotation **from the outward flat position**. The supplementary interior fold angle in a cross-section is $\arccos(1/3)\simeq70.5288^\circ$. For $0<\alpha<\alpha_*$ the projected tips remain on distinct outward rays. Before the panels pass vertical their interiors project outside the rim on separate sides. Afterwards each projection lies within its own centroid-to-edge subtriangle. At vertical the planes meet along lines through the vertices and the finite panels touch only at those vertices. Thus the panels can close without passing through one another.

After joining the seams, the surface is the three lateral faces of a regular tetrahedron. Its apex $P$ is **not** the empty center. In oriented chains let $c=[A,B]+[B,C]+[C,A]$. Then
$$
\partial\big([P,A,B]+[P,B,C]+[P,C,A]\big)=c,\qquad \partial c=0 .
$$
Each new radial edge cancels twice with opposite signs. There is no $[A,B,C]$ face. The blank triangle is the sole boundary loop, not a hole through the joined surface: $V-E+F=4-6+3=1$ and the surface is the cone on that loop, a disk. Before joining the three panels touch only at vertices, with $6-9+3=0$. The topology changes at **identification**, not at rotation. No solid tetrahedral cell is assumed.

## 2. Three different angles, three different questions

**Rigid faces.** From the apex the three seams make angle $\arctan(1/\sqrt2)\simeq35.264^\circ$ with the axis, since the circumradius of the rim is $2r$ and the height is $h$. The rays to the three edge midpoints make angle $\arctan(1/(2\sqrt2))\simeq19.471^\circ$. The factor of two between transverse radii persists at every horizontal slice. There is no single circular opening angle.

**Bending permitted.** Unroll the joined panels about the apex, cutting one seam. The three tip angles sum to $\pi$. In intrinsic polar coordinates $s$ is distance along a ray and $0\le\phi\le\pi$ with endpoints identified. Each of the three consecutive angular intervals has width $\pi/3$. Set
$$
X(s,\phi)=\left(\tfrac s2\cos(2\phi),\ \tfrac s2\sin(2\phi),\ \tfrac{\sqrt3\,s}{2}\right).
$$
Here the third component is $\sqrt3\,s/2$ measured from the apex toward the opening. Direct differentiation gives $\|X_s\|=1$, $\|X_\phi\|=s$, and $X_s\cdot X_\phi=0$. Thus the intrinsic metric remains $ds^2+s^2d\phi^2$, with no stretch. The radius is $s/2$, so the half-angle is exactly $30^\circ$. This is a different **embedding** with bent panels and a flexible rim, not a fourth stage of rigid hinge rotation. The angle deficit at the apex remains $2\pi-\pi=\pi$.

**The edge of the blank region is not automatically a circle.** Within each sector write $\psi$ for angle from its middle ray. The original edge terminates the sheet at $s_{\max}=b/\cos\psi$, with $|\psi|\le\pi/6$. A complete round section fits for $s\le b$; outside this, three lobes continue as far as $s=a$. A rigid straight rim must be released to allow this embedding. The interactive figure retains those lobes.

## 3. When can the construction represent a light cone?

Use a **comparison** spacetime with two space coordinates and one time coordinate. Restrict the Minkowski metric in [D. Tong, General Relativity, §1.2.1](https://davidtong.org/teaching/general-relativity/grhtml/S1) to two spatial coordinates. With $c>0$ and elapsed time $t\ge0$, the future cone of the origin has
$$
x^2+y^2=c^2t^2 .
$$
The axis in the drawing is originally spatial. Giving it a time meaning is additional structure.

**NO-GO, rigid faces under a linear clock.** Choose the conversion from axial distance $z$ so that the three seams are null: $ct=z/\sqrt2$. On each rim chord the transverse position is $z((1-\lambda)n+\lambda m)/\sqrt2$, where consecutive unit corner directions satisfy $n\cdot m=-1/2$. Therefore
$$
\|x_\perp\|^2-c^2t^2=-3\lambda(1-\lambda)c^2t^2.
$$
Only the corners of each positive-time section are null. The midpoint radius is $ct/2$. More generally, no invertible linear coordinate change can turn an open flat face into part of a nondegenerate Lorentz null cone in $2+1$: a quadratic form vanishing on that patch vanishes on the entire spanning plane, so by polarization the plane is contained in its own one-dimensional orthogonal complement, impossible.

**DERIVED representation, bendable panels.** For the round embedding, taking $ct=z/\sqrt3=s/2$ makes every generator null. This is an exact representation of a bounded portion of the future cone, not a measurement of $c$. The Euclidean metric used to check stretching is not the spacetime metric. Reversing the time convention represents a past sheet. A full $3+1$ spacetime light cone would have spherical spatial sections and one more dimension.

## 4. A signal test specific to this drawing

**CANDIDATE A: motion along the sheet.** Launch from $P$ at generator time zero. Suppose signals travel along the joined surface at constant intrinsic speed $v>0$, without a seam delay. For any path, length $\int\sqrt{\dot s^2+s^2\dot\phi^2}\,dt$ is at least its radial increment, attained by the radial path. First arrival is thus $t=s/v$. This proof works in either embedding. A small intrinsic circle has circumference $\pi s$; it senses the deficit even if an outside observer redraws the sheet. The three rim midpoints are reached at $b/v$ and the three rim vertices at $a/v$:
$$
\frac{t_{\rm midpoint}}{t_{\rm vertex}}=\frac{\sqrt3}{2}.
$$
An equal-time rim at one axial height would instead give 1. An isotropic planar pulse from the projected centroid at fixed speed gives $r/(2r)=1/2$. These predictions test different **choices of distance or clock**. No speed fitting is required for the ratios. A measurement would need a defined medium, matched detectors, common trigger, seam-delay control and timing uncertainties.

**CANDIDATE B: three directed steps.** In a different model allow any one of three planar vectors of common length $\ell$ separated by $120^\circ$ per update, from the origin. Write them $\ell u_i$ with $\sum u_i=0$. After $N$ updates the destinations are $\ell\sum n_i u_i$ with nonnegative integer $n_i$, $\sum n_i=N$. Frequencies $n_i/N$ are barycentric coordinates, so the convex hull of reachability is exactly the triangular section of scale $N\ell$. All counts are distinct at fixed $N$ because the only linear dependence is the common shift. There are $(N+1)(N+2)/2$ sites, with $3N$ on the rim for $N\ge1$. The center returns exactly when $3$ divides $N$. At $N=3$ one of each step fills the center. An empty geometric face does **not** force empty dynamical support. A rule forbidding such histories or a proved cancellation would be needed.

**Native dynamics check.** On any fixed finite carrier of [CC v0.10 §1](https://github.com/ud-tetra/UD/blob/40e41a51392cd522fc0364a2e672610aa60e24c8/captures/2026-12-30T155527Z-codex-24446ab4-f33b-4f4e-ab1e-dc20af764b58/UD_Cosmological_Closure_v0.10.md), a component $\langle f,e^{tL}u\rangle$ is analytic. If its entire value is zero on a positive waiting interval it is identically zero by the power series identity theorem. The same argument applies to each component of a zero projected squared norm. Thus a strict delayed first nonzero signal on a fixed dwell cannot follow from that finite matrix exponential alone. A discrete update, a detection threshold, switching or an appropriate limit changes the hypotheses. This is distinct from the finite controlled transition in [CC v0.11 §3](UD_Cosmological_Closure_v0.11.md).

**OPEN.** Derive a transport rule, clock and readout and predict the midpoint/vertex ratio before examining any arrival data. A folded shell alone does not choose between these mechanisms.
