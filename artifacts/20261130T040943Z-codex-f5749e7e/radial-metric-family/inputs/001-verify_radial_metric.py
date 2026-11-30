#!/usr/bin/env python3
"""Exact tests for the radial metric family and fixed-shell moments."""
from fractions import Fraction as Q
from itertools import product


def multiply(x, y):
    """Multiply a+b√5 and c+d√5 in Q(√5)."""
    a, b = x
    c, d = y
    return a * c + 5 * b * d, a * d + b * c


def radial_cosine(y):
    return (2 * y - 1) / (4 * y - 1)


assert radial_cosine(Q(3, 8)) == -Q(1, 2)
assert radial_cosine(Q(1, 2)) == 0
assert radial_cosine(Q(1)) == Q(1, 3)
assert radial_cosine(Q(1, 3)) == -1  # Degenerate endpoint limit.
assert Q(1, 3) < Q(3, 8) < Q(1, 2) < Q(5, 8)
# For m=5: cos(2π/5) * (4y-1) = 2y-1 at y=(5+√5)/8.
assert multiply((-Q(1, 4), Q(1, 4)), (Q(3, 2), Q(1, 2))) == (
    Q(1, 4), Q(1, 4)
)
# 1/3 > cos(2π/5) follows from 7/3 > √5.
assert Q(49, 9) > 5

vertices = []
for s, t in product((-1, 1), repeat=2):
    # a=2 shell coordinates with phi=(1+√5)/2.
    base = ((0, 0), (s, 0), (Q(t, 2), Q(t, 2)))
    vertices.extend(base[i:] + base[:i] for i in range(3))
assert len(set(vertices)) == 12


def sum_field(values):
    return tuple(map(sum, zip(*values)))


for i in range(3):
    assert sum_field(v[i] for v in vertices) == (0, 0)
    for j in range(3):
        actual = sum_field(multiply(v[i], v[j]) for v in vertices)
        # 12 * (5+√5)/2 * I/3 at a=2.
        assert actual == ((10, 2) if i == j else (0, 0))

print("PASS: rational valences 3/4, quadratic-field valence 5, regular-cell deficit sign")
print("PASS: exact 12-vertex shell first and second moments")
