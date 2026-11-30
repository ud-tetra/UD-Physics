# Icosahedral centre cone — regularity obstruction v1.0

**EXACT / CONDITIONAL. Physical Promotion = 0.** This addendum records the regular-cell obstruction for the centre cone of a regular Euclidean icosahedron. The [existing UD-Physics audit, §§1–3](https://github.com/ud-tetra/UD-Physics/blob/80525f1296a15f4a87f0efecc491679deec39b9b/experiments/icosahedral-cone/README.md) establishes the incidence, cell metric and flat Euclidean realization. The comparison below keeps that incidence fixed and changes the metric.

## Carrier and closure

Let \(a>0\) be the shell edge length and \(R\) the common distance from the centre to a shell vertex. Cone each of the 20 triangular faces to the centre. Each tetrahedron has three shell edges of length \(a\) and three radial edges of length \(R\).

| Simplex | Boundary | Interior | Total |
| --- | ---: | ---: | ---: |
| Vertices | 12 | 1 | 13 |
| Edges | 30 | 12 | 42 |
| Triangles | 20 | 30 | 50 |
| Tetrahedra | 0 | 20 | 20 |

Here “interior” means a simplex outside the boundary subcomplex. Each of the 12 radial edges is incident to five cells. Each of the 30 shell edges is incident to two. The cone is a triangulated 3-ball with Euler characteristic \(13-42+50-20=1\).

With \(\varphi=(1+\sqrt5)/2\), the cyclic coordinate families \((0,\pm1,\pm\varphi)\), \((\pm1,\pm\varphi,0)\), and \((\pm\varphi,0,\pm1)\) have shell edge length 2 and squared circumradius \(1+\varphi^2\). Thus

\[
\frac{R}{a}=\frac{\sqrt{10+2\sqrt5}}4,\qquad
100(1-R/a)\approx 4.89434837\%.
\]

The spatial link of each radial edge is a five-cycle. The congruent cells cover a complete transverse turn, giving interior dihedral \(2\pi/5\) and zero radial deficit. An independent dot-product check uses three pairwise adjacent shell vectors \(u,v,w\), with \(u^2=v^2=w^2=B=\varphi+2\) and \(u\cdot v=u\cdot w=v\cdot w=\varphi\) in the edge-length-2 coordinates. Projecting \(v,w\) perpendicular to \(u\) yields dihedral cosine \(\varphi/(B+\varphi)=(\varphi-1)/2=\cos(2\pi/5)\).

## Regular-cell control

Assign all six edges of every cell length \(a\) under the same gluing. The interior dihedral of a regular tetrahedron is \(\arccos(1/3)\), so each radial edge has positive interior deficit

\[
\delta_{\rm reg}=2\pi-5\arccos(1/3)\approx 7.35610317^\circ .
\]

The sign follows from \(1/3>(\sqrt5-1)/4\) and monotonicity of arccos. This is a valid piecewise-Euclidean metric with edge deficit. It obstructs an everywhere-flat Euclidean realization with these regular cells and the prescribed fivefold incidence. In the regular-shell embedding, the radial shortening is a geometric length ratio. A constitutive model would be needed to interpret it as material strain or predict clustering.

## Verification and sources

Run with Python 3 from this directory.

    python3 verify_icosahedral_cone.py

The replay enumerates the coordinate incidences in \(\mathbb Z[\varphi]\), checks the two dihedral cosines through exact products and inequalities, and prints decimal values for readability. This is constructor verification of a static geometry. The intake already exposed the rounded values; the derivation uses no fitted parameter.

- [Wolfram MathWorld, Regular Icosahedron, Eqs. (10)–(13)](https://mathworld.wolfram.com/RegularIcosahedron.html)
- [Wolfram MathWorld, Regular Tetrahedron, Eq. (9)](https://mathworld.wolfram.com/RegularTetrahedron.html)
