# Radial-edge flatness and apex displacement in the icosahedral cone v1.0

**EXACT / CONDITIONAL. Physical Promotion = 0.** We rederive the cone metric from the local edge angle, then test which part survives when the apex moves. The [twenty-cell cone audit, §§1–3](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/icosahedral-cone/README.md) establishes the convex shell, incidence and geometric centre. The original records are [UD #617](https://github.com/ud-tetra/UD/pull/617) and [UD-Physics #488](https://github.com/ud-tetra/UD-Physics/pull/488).

## 1. The common-radius metric is unique at zero radial deficit

Fix shell-edge length \(a>0\), choose a common radial length \(r\), and set \(y=r^2/a^2\). Equip each tetrahedron with an equilateral base and three equal lateral edges. The nondegenerate domain is \(y>1/3\), since the equilateral base circumradius is \(a/\sqrt3\). Glue cells by shared faces. This defines an intrinsic piecewise-Euclidean metric with a spatial \(m\)-cycle as the link of each considered interior radial edge.

In a cell \(OPQR\), project \(Q\) and \(R\) onto the plane perpendicular to \(OP\). Their equal distances to \(O\) and equal distances to \(P\) give the same axial coordinate. Their perpendicular projections have squared radius
\[
D^2=r^2-\frac{(r^2-a^2/2)^2}{r^2}
    =a^2\frac{4y-1}{4y}.
\]
Their separation remains \(a\). The interior radial dihedral \(\psi\) is the angle between these projections, so
\[
\cos\psi=1-\frac{a^2}{2D^2}=\frac{2y-1}{4y-1}.
\]
The cosine increases strictly with \(y\), with derivative \(2/(4y-1)^2\). Thus \(\psi\) decreases from \(\pi\) to \(\pi/3\) over the open metric domain, and the local deficit \(\delta_m=2\pi-m\psi\) strictly increases. For integer \(m\ge3\), zero deficit has exactly one finite solution for \(m=3,4,5\). For \(m=6\) it occurs only in the limit \(r/a\to\infty\), and for \(m>6\) it is impossible in this family. These are local edge tests. Global embedding requires separate verification.

| Edge valence \(m\) | Zero-deficit \(r^2/a^2\) |
| --- | --- |
| 3 | \(3/8\) |
| 4 | \(1/2\) |
| 5 | \((5+\sqrt5)/8\) |

For \(m=5\), the angle target is \(2\pi/5\) with cosine \((\sqrt5-1)/4\). Solving yields \(r/a=\sqrt{10+2\sqrt5}/4\), the centre-cone ratio. The icosahedral shell has twelve radial edges of valence five, one at each shell vertex, and the Euclidean centre cone realizes this ratio globally. With regular cells \(y=1\), \(\psi=\arccos(1/3)\) and the deficit is \(2\pi-5\arccos(1/3)>0\). The rounded shortening and angle in the intake were known. The derivation uses the local closure equation with zero fitted parameters.

## 2. A fixed shell allows flat off-centre cones

Let \(v_i\in\mathbb R^3\) denote the twelve fixed regular-shell vertices, with the geometric centre at the origin, and let \(R_0=\|v_i\|\). Any point \(x\) in the strict interior of the convex shell gives a geometric cone with the same incidence and a complete angle sum around every radial edge. Its twelve squared radial lengths are \(d_i^2=\|v_i-x\|^2\). The vertex set has zero mean and second moment \(R_0^2 I/3\) by coordinate sign and cyclic symmetry, so
\[
\frac1{12}\sum_i d_i^2=R_0^2+\|x\|^2,\qquad
\frac1{12}\sum_i\left(d_i^2-R_0^2-\|x\|^2\right)^2
=\frac{4R_0^2}{3}\|x\|^2.
\]
Consequently the centre is the unique apex with equal radial lengths. The second identity is the variance of squared geometric lengths and has units of length to the fourth power. Bulk flatness holds throughout the interior apex family. Choosing the centre requires the equal-length condition or a separate selection law.

## 3. Replay and scope

    python3 verify_radial_metric.py

The script checks the zero-deficit solutions, ordering witnesses and shell moment identities with exact rational and quadratic-field arithmetic. Monotonicity and the metric-domain limits follow from the proof above. This is a separate derivation and exact constructor replay in the same project. Dynamical selection, material strain modelling, independent review and physical correspondence remain open.
