"""Replay the fixed A=3 mirror-pair structural test."""
from fractions import Fraction
from itertools import combinations
import json

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm

# Vertex order N,S,A,B,C,O. The third oriented tetrahedron is sorted.
PARENT = (0, 1, 2, 3)
CELLS = [PARENT, (0, 1, 3, 4), (0, 1, 2, 4)]
FACE = (0, 2, 3)
TIMES = np.arange(17)
TOLERANCES = [(1e-10, 1e-12), (1e-12, 1e-14)]


def carrier(cells):
    simplices = [sorted({face for tet in cells for face in combinations(tet, k)})
                 for k in range(1, 5)]
    keys = [simplex for layer in simplices for simplex in layer]
    index = {key: i for i, key in enumerate(keys)}
    boundary = np.zeros((len(keys), len(keys)), dtype=int)
    for simplex in keys:
        if len(simplex) > 1:
            for omitted in range(len(simplex)):
                face = simplex[:omitted] + simplex[omitted + 1:]
                boundary[index[face], index[simplex]] = (-1) ** omitted
    assert not np.any(boundary @ boundary)
    exterior = {face for face in simplices[2]
                if np.sum(np.abs(boundary[index[face], :])) == 1}
    return keys, index, boundary, exterior, list(map(len, simplices))


def evolution(generator, seed, feedback, tolerances):
    n = len(generator)

    def derivative(_, state):
        pair = state.reshape(2, n)
        return (pair @ generator.T + 1j * feedback * np.abs(pair[::-1])**2 * pair).ravel()

    rtol, atol = tolerances
    solution = solve_ivp(derivative, (0, 16), seed.ravel(), t_eval=TIMES,
                         method="DOP853", rtol=rtol, atol=atol)
    assert solution.success
    return solution.y.T.reshape(len(TIMES), 2, n)


def energy(generator, trajectory, feedback):
    transport = np.sum(np.conj(trajectory) * (trajectory @ generator.T), axis=(1, 2))
    overlap = np.sum(np.abs(trajectory[:, 0])**2 * np.abs(trajectory[:, 1])**2, axis=1)
    return np.real(1j * transport) - feedback * overlap


def replay(generator, seed, feedback):
    h_lo, h_hi = [evolution(generator, seed, feedback, tol) for tol in TOLERANCES]
    he_hi = evolution(generator, seed[::-1], feedback, TOLERANCES[-1])
    stock_h, stock_he = np.abs(h_hi)**2, np.abs(he_hi)**2
    total_h, total_he = stock_h.sum(axis=2), stock_he.sum(axis=2)
    e_h, e_he = energy(generator, h_hi, feedback), energy(generator, he_hi, feedback)
    result = {
        "feedback": feedback,
        "solver_tolerance_max_amplitude_change": float(np.max(abs(h_hi-h_lo))),
        "mirror_max_amplitude_error": float(np.max(abs(he_hi-h_hi[:, ::-1]))),
        "mirror_max_site_total_stock_error": float(np.max(abs(stock_h.sum(axis=1)-stock_he.sum(axis=1)))),
        "max_channel_stock_drift": float(max(np.max(abs(total_h-total_h[0])),
                                             np.max(abs(total_he-total_he[0])))),
        "mirror_max_model_energy_difference": float(np.max(abs(e_h-e_he))),
        "model_energy_max_drift": float(max(np.max(abs(e_h-e_h[0])), np.max(abs(e_he-e_he[0])))),
        "assigned_proton_readouts_at_start": [float(3*total_h[0,0]), float(3*total_he[0,0])],
    }
    assert result["mirror_max_amplitude_error"] < 1e-10
    assert result["solver_tolerance_max_amplitude_change"] < 1e-8
    assert result["max_channel_stock_drift"] < 1e-9
    assert result["model_energy_max_drift"] < 1e-9
    if feedback == 0:
        exact_linear = np.array([seed @ expm(t*generator).T for t in TIMES])
        result["linear_exponential_crosscheck"] = float(np.max(abs(exact_linear-h_hi)))
        assert result["linear_exponential_crosscheck"] < 1e-9
    return result


def main():
    children = [PARENT[:i] + PARENT[i+1:] + (5,) for i in range(4)]
    keys, old_index, old_boundary, exterior, counts = carrier(CELLS)
    fine_keys, new_index, new_boundary, fine_exterior, fine_counts = carrier(children + CELLS[1:])
    assert counts == [5, 10, 9, 3]
    assert fine_counts == [6, 14, 15, 6]
    assert exterior == fine_exterior and FACE in exterior
    # Twice the isometry is integral. Lower-degree original simplices are copied.
    lift2 = np.zeros((len(fine_keys), len(keys)), dtype=int)
    for simplex in keys:
        if simplex == PARENT:
            for i, child in enumerate(children):
                lift2[new_index[child], old_index[simplex]] = (-1)**(3-i)
        else:
            lift2[new_index[simplex], old_index[simplex]] = 2
    np.testing.assert_array_equal(lift2.T @ lift2, 4*np.eye(len(keys), dtype=int))
    old_generator = old_boundary-old_boundary.T
    new_generator = new_boundary-new_boundary.T
    src, dest = old_index[PARENT], new_index[FACE]
    # Four signed children cancel internal faces and reproduce the original boundary.
    np.testing.assert_array_equal((new_boundary@lift2)[:,src],
                                  (lift2@old_boundary)[:,src]//2)
    transported = int((new_generator@lift2)[dest,src])
    lifted = int((lift2@old_generator)[dest,src])
    assert lifted != 0 and Fraction(transported,lifted) == Fraction(1,2)

    seed = np.zeros((2, len(keys)), dtype=complex)
    for channel, tet in zip((0,1,1), CELLS, strict=True):
        seed[channel,old_index[tet]] = 1/np.sqrt(3)
    fine_seed = seed@(lift2.T/2)
    print(json.dumps({"exact": {
        "coarse_simplex_counts": counts, "refined_simplex_counts": fine_counts,
        "boundary_face_count": len(exterior), "old_parent_count": 3,
        "coarse_face_initial_rate_per_parent_amplitude": str(Fraction(lifted,2)),
        "refined_face_initial_rate_per_parent_amplitude": str(Fraction(transported,2)),
        "face_rate_ratio": "1/2", "face_leading_stock_ratio": "1/4",
    }, "runs": {case: [replay(A, state, strength) for strength in (0,1)]
                for case, A, state in (("three_tetrahedra", old_generator, seed),
                                       ("six_tetrahedra", new_generator, fine_seed))}},
        indent=2))


if __name__ == "__main__":
    main()
