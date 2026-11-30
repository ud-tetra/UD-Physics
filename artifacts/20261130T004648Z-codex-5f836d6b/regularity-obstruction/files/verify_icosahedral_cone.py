#!/usr/bin/env python3
"""Recompute the icosahedral cone incidences and radial metric."""
from collections import Counter
from itertools import combinations, product
from math import acos, degrees, sqrt


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def sub(x, y):
    return x[0] - y[0], x[1] - y[1]


def mul(x, y):
    # (a + b phi)(c + d phi), with phi^2 = phi + 1.
    a, b = x
    c, d = y
    return a * c + b * d, a * d + b * c + b * d


def dot(u, v):
    terms = [mul(x, y) for x, y in zip(u, v)]
    return tuple(map(sum, zip(*terms)))


vertices = []
for s, t in product((-1, 1), repeat=2):
    base = ((0, 0), (s, 0), (0, t))
    vertices.extend(base[i:] + base[:i] for i in range(3))

radius_squared = (2, 1)
phi = (0, 1)
assert {dot(v, v) for v in vertices} == {radius_squared}
assert {dot(u, v) for u, v in combinations(vertices, 2)} == {
    phi, (0, -1), (-2, -1)
}
shell_edges = {
    (i, j) for i, j in combinations(range(12), 2)
    if dot(vertices[i], vertices[j]) == phi
}
shell_faces = {
    face for face in combinations(range(12), 3)
    if all(edge in shell_edges for edge in combinations(face, 2))
}
centre = 12
cells = {face + (centre,) for face in shell_faces}
edge_counts = Counter(e for cell in cells for e in combinations(cell, 2))
face_counts = Counter(f for cell in cells for f in combinations(cell, 3))
assert len(vertices) + 1 == 13
assert len(shell_edges) == 30 and len(shell_faces) == 20
assert (len(edge_counts), len(face_counts), len(cells)) == (42, 50, 20)
assert {e for e, n in edge_counts.items() if n == 2} == shell_edges
assert {e for e, n in edge_counts.items() if n == 5} == {
    (i, centre) for i in range(12)
}
assert {f for f, n in face_counts.items() if n == 1} == shell_faces
assert {f for f, n in face_counts.items() if n == 2} == {
    e + (centre,) for e in shell_edges
}

# Squared lengths: a^2 = 2(B - phi) = 4 and R^2 = B.
assert mul((2, 0), sub(radius_squared, phi)) == (4, 0)
# cos(psi) = phi/(B + phi) = (phi - 1)/2.
assert mul((-1, 1), add(radius_squared, phi)) == (0, 2)
# 1/3 > (sqrt(5)-1)/4 since 7/3 > sqrt(5), as 49 > 45.
assert 7**2 > 5 * 3**2

radius_ratio = sqrt(10 + 2 * sqrt(5)) / 4
print("PASS: exact incidences and metric identities")
print("f-vector: (13, 42, 50, 20)")
print(f"R/a: {radius_ratio:.12f}")
print(f"Radial shortening: {100 * (1 - radius_ratio):.8f}%")
print(f"Regular-cell deficit: {360 - 5 * degrees(acos(1 / 3)):.8f} deg")
