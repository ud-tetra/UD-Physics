"""Exact three-site charge-sensitive exchange and breakup comparison."""
from itertools import combinations, product
import json

import numpy as np
import sympy as sp

from ud_A3_mirror_replay import carrier
from ud_three_cell_joins import CASES

G = sp.Symbol("g", nonnegative=True, real=True)
X = sp.Symbol("x")
SAMPLES = (0, sp.Rational(1, 2), 1, 2)

# Independent closed-form spectra. Cases reuse all v1.0 gluing geometries.
MIRROR_BASE = {
    "Central vertex": (0, 0, 0),
    "Common edge": (0, 0, 0),
    "Face chain": (-sp.sqrt(2), 0, sp.sqrt(2)),
    "Face cycle": (-2, 1, 1),
    "Face book": (-1, -1, 2),
}
MIRROR_CHARGED = {
    "Central vertex": (0, 0, 0),
    "Common edge": (0, 0, 0),
    "Face chain": ((G-sp.sqrt(G**2+8))/2, G, (G+sp.sqrt(G**2+8))/2),
    "Face cycle": (-2+G, 1+G, 1+G),
    "Face book": (-1+G, -1+G, 2+G),
}


def face_gram(cells):
    _, index, boundary, exterior, _ = carrier(cells)
    rows = [i for face, i in index.items() if len(face) == 3]
    B = boundary[np.ix_(rows, [index[tet] for tet in cells])]
    return B.T@B, index, boundary, exterior


def refined_gram(cells, gram, old_index, old_boundary, exterior):
    parent = cells[0]
    center = max(v for tet in cells for v in tet)+1
    children = [parent[:i]+parent[i+1:]+(center,) for i in range(4)]
    fine = children+cells[1:]
    _, index, boundary, fine_exterior = face_gram(fine)
    assert exterior == fine_exterior
    lift = np.zeros((len(fine), 3), dtype=int)
    lift[:4, 0] = [(-1)**(3-i) for i in range(4)]
    lift[4, 1] = lift[5, 2] = 1
    parent_boundaries = boundary[:, [index[tet] for tet in fine]]@lift
    target = np.zeros_like(parent_boundaries)
    for face, old_off in old_index.items():
        if len(face) == 3:
            target[index[face]] = old_boundary[old_off, [old_index[tet] for tet in cells]]
    np.testing.assert_array_equal(parent_boundaries, target)
    parent_gram = parent_boundaries.T@parent_boundaries
    np.testing.assert_array_equal(parent_gram, gram)
    return parent_gram


def occupancy_operator(gram, charge):
    # Basis k marks the one minority occupation. Its type is p at Q=1 and n at Q=2.
    basis = [tuple(int(i == k) if charge == 1 else int(i != k) for i in range(3))
             for k in range(3)]
    matrix = sp.zeros(len(basis))
    for column, state in enumerate(basis):
        for i,j in combinations(range(3), 2):
            weight = int(gram[i,j])
            if state[i] != state[j]:
                swapped = list(state)
                swapped[i], swapped[j] = swapped[j], swapped[i]
                matrix[basis.index(tuple(swapped)),column] += weight
            elif state[i]:
                matrix[column,column] += abs(weight)*G
    assert matrix == matrix.T
    return matrix


def spectrum_check(matrix, expected):
    charpoly = matrix.charpoly(X).as_expr()
    assert sp.simplify(sp.expand(charpoly-sp.prod(X-e for e in expected))) == 0
    for g in SAMPLES:
        a = np.array(matrix.subs(G,g),dtype=float)
        evals = np.linalg.eigvalsh(a)
        np.testing.assert_allclose(evals, sorted(float(sp.sympify(e).subs(G,g)) for e in expected),
                                   rtol=0,atol=2e-12)
    return str(sp.factor(charpoly))


def breakup_rows(gram):
    # Keep each candidate dimer edge on its own. The remaining site is a spectator.
    out = []
    for i,j in combinations(range(3), 2):
        cut = np.zeros((3,3),dtype=int)
        cut[i,j] = cut[j,i] = gram[i,j]
        w = abs(int(gram[i,j]))
        polynomials=[]
        for q in (1,2):
            expected = (-w, w, 0 if q == 1 else w*G)
            polynomials.append(spectrum_check(occupancy_operator(cut,q),expected))
        out.append({"dimer_sites":[i+1,j+1], "lowest_h_and_he":-w,
                    "characteristic_polynomial_by_charge":polynomials})
    for q in (1,2):
        spectrum_check(occupancy_operator(np.zeros((3,3),dtype=int),q),(0,0,0))
    return out


def evaluate(name, cell_names):
    cells = [tuple(map(int,label)) for label in cell_names]
    gram,index,boundary,exterior = face_gram(cells)
    rgram = refined_gram(cells,gram,index,boundary,exterior)
    matrices = [occupancy_operator(gram,q) for q in (1,2)]
    for q,H in enumerate(matrices,start=1):
        assert occupancy_operator(rgram,q) == H
        # Arbitrary tetrahedron reorientations induce basis sign changes.
        for orientation in product((-1,1),repeat=3):
            d=sp.diag(*orientation)
            oriented=np.asarray(d*sp.Matrix(gram)*d,dtype=int)
            assert occupancy_operator(oriented,q) == d*H*d
    spectra=(MIRROR_BASE[name],MIRROR_CHARGED[name])
    polynomials=[spectrum_check(H,e) for H,e in zip(matrices,spectra,strict=True)]
    rows=breakup_rows(gram)
    threshold=min(0,*(row["lowest_h_and_he"] for row in rows))
    hi,he=map(sp.sympify,(spectra[0][0],spectra[1][0]))
    margin=sp.simplify(threshold-he)
    event=sp.solve(sp.Eq(he,threshold),G) if he.has(G) else []
    if name in ("Face cycle","Face chain"):
        assert hi < threshold and event == [1]
        assert margin.subs(G,sp.Rational(1,2)) > 0 and margin.subs(G,2) < 0
        assert sp.simplify(sp.diff(he,G)).subs(G,0) > 0
    if name == "Face book":
        assert hi==threshold and margin == -G
    if name in ("Central vertex","Common edge"):
        assert hi==he==threshold==0
    return {"case":name,"G":gram.tolist(),"H3":str(hi),"He3":str(he),
            "mirror_energy_split":str(sp.simplify(he-hi)),
            "initial_mirror_slope":str(sp.diff(he,G).subs(G,0)),
            "min_contact_breakup_threshold":threshold,
            "margin_He_below_threshold":str(margin),"threshold_roots_g":[str(r) for r in event],
            "characteristic_polynomials":polynomials,"breakup_partitions":rows,
            "parent_refinement_and_orientation_checks":"PASS"}


def compare_face_loops(records):
    by_case = {row["case"]:row for row in records}
    cycle = np.array(by_case["Face cycle"]["G"])
    book = np.array(by_case["Face book"]["G"])
    np.testing.assert_array_equal(np.abs(cycle),np.abs(book))
    assert int(cycle[0,1]*cycle[1,2]*cycle[2,0]) == -1
    assert int(book[0,1]*book[1,2]*book[2,0]) == 1
    for q, expected in zip((1,2), (MIRROR_BASE["Face book"], MIRROR_CHARGED["Face book"]), strict=True):
        assert occupancy_operator(np.abs(cycle),q) == occupancy_operator(book,q)
        spectrum_check(occupancy_operator(np.abs(cycle),q),expected)
    gap = sp.simplify(MIRROR_CHARGED["Face chain"][0]-MIRROR_CHARGED["Face cycle"][0])
    assert sp.simplify((4-G)**2-(G**2+8)) == 8-8*G
    return {"cycle_chain_H3_energy_advantage":str(sp.simplify(MIRROR_BASE["Face chain"][0]+2)),
            "cycle_chain_He3_energy_advantage":str(gap),
            "cycle_more_below_breakup_for_both_at":"0 <= g < 1",
            "unsigned_cycle_spectrum_matches_book":"PASS",
            "loop_products":{"face_cycle":-1,"face_book":1}}


if __name__ == "__main__":
    rows=[evaluate(name,cells) for name,cells in CASES.items()]
    print(json.dumps({"cases":rows,"face_loop_control":compare_face_loops(rows)},indent=2))
