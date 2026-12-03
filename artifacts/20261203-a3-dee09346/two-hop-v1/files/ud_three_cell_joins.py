"""Compare five three-tetrahedron attachment cases on the common UD operator."""
from argparse import ArgumentParser
import csv
from fractions import Fraction
from math import factorial
from pathlib import Path
import json

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import eigh, expm

from ud_A3_mirror_replay import carrier

CASES = {
    "Central vertex": ("0123", "0456", "0789"),
    "Common edge": ("0123", "0145", "0167"),
    "Face chain": ("0123", "0124", "0145"),
    "Face cycle": ("0123", "0134", "0124"),
    "Face book": ("0123", "0124", "0125"),
}
CLOCK = np.linspace(0, 16, 1025)
PLOT_COLORS = ("#626b78", "#8f9daa", "#006da8", "#008b6c", "#ac4c25")


def transfer_orders(generator, rows, columns):
    """Exact first nonzero propagator order, using Cayley-Hamilton."""
    if not columns:
        return []
    operator = generator.astype(object)
    current = np.eye(len(operator), dtype=object)[:, columns]
    orders = [None]*len(columns)
    for order in range(len(operator)):
        projected = current[rows]
        for j, previous in enumerate(orders):
            if previous is None and any(projected[:, j]):
                orders[j] = order
        if all(value is not None for value in orders):
            break
        current = operator@current
    return orders


def top_transfer(generator, source, target):
    order = transfer_orders(generator, [target], [source])[0]
    if order is None:
        return {"amplitude_order": None, "leading_stock_coefficient": "0"}
    value = int(np.linalg.matrix_power(generator.astype(object), order)[target, source])
    coefficient = Fraction(value, factorial(order))
    return {"amplitude_order": order, "leading_stock_coefficient": str(coefficient**2)}


def traces(generator, top, lower, linear_top_stock):
    n = len(generator)
    seed = np.zeros((2,n), complex)
    seed[0,top[0]] = 1/np.sqrt(3)
    seed[1,top[1:]] = 1/np.sqrt(3)

    def solve(g, rtol, atol):
        def rhs(_, z):
            y = z.reshape(2,n)
            return (y@generator.T + 1j*g*np.abs(y[::-1])**2*y).ravel()
        out = solve_ivp(rhs, (0,16), seed.ravel(), t_eval=CLOCK, method="DOP853",
                        rtol=rtol, atol=atol)
        assert out.success
        return out.y.T.reshape(-1,2,n)

    results = []
    sampled = []
    for g in (0,1):
        loose = solve(g,1e-10,1e-12)
        tight = solve(g,1e-12,1e-14)
        measured = np.abs(tight)**2
        stock_delta = np.max(abs(measured.sum(axis=2)-measured.sum(axis=2)[0]))
        error = np.max(abs(tight-loose))
        assert stock_delta < 1e-9 and error < 1e-8
        target = 3*measured[:,0,top[2]]
        low = measured[:,:,lower].sum(axis=(1,2))
        item = {"feedback":g, "max_plus_target_fraction":float(target.max()),
                "max_total_stock_on_vertices_edges":float(low.max()),
                "max_amplitude_tolerance_change":float(error),
                "max_channel_stock_drift":float(stock_delta)}
        if g == 0:
            exact = np.array([seed@expm(t*generator).T for t in range(17)])
            check = np.max(abs(tight[::64]-exact))
            assert check < 1e-9 and np.max(abs(target-linear_top_stock)) < 1e-9
            item["max_linear_exponential_check"] = float(check)
        results.append(item)
        sampled.append((target, low))
    return results, sampled


def leading_edge_feedback(A, boundary, top, faces, edges):
    # Original channel amplitudes are the integer seeds divided by sqrt(3).
    seeds = np.zeros((2, len(A)), dtype=int)
    seeds[0, top[0]] = 1
    seeds[1, top[1:]] = 1
    face_drives = seeds[:, top] @ boundary[np.ix_(faces, top)].T
    weighted = face_drives * face_drives[::-1]**2
    edge_drives = weighted @ boundary[np.ix_(edges, faces)].T
    # Check the general coefficient by independently expanding the ODE.
    # At rescaled amplitude the cubic coefficient is i/3.
    series = [seeds.astype(object)]
    for k in range(5):
        cubic = np.zeros_like(series[0])
        for a in range(k+1):
            for b in range(k+1-a):
                d = k-a-b
                cubic += series[d] * series[a][::-1] * np.conjugate(series[b][::-1])
        series.append((series[k] @ A.T + (sp.I/3)*cubic)*sp.Rational(1,k+1))
    assert all(not np.any(coefficient[:,edges]) for coefficient in series[:5])
    assert np.array_equal(series[5][:,edges], edge_drives.astype(object)*(sp.I/60))
    return str(Fraction(int(np.sum(edge_drives**2)),10800))


def capture(name, cell_names):
    cells = [tuple(map(int,label)) for label in cell_names]
    keys,index,boundary,exterior,counts = carrier(cells)
    A = boundary-boundary.T
    top = [index[tet] for tet in cells]
    faces = [index[f] for f in keys if len(f) == 3]
    lower = [index[k] for k in keys if len(k) <= 2]
    edges = [index[k] for k in keys if len(k) == 2]
    B3 = boundary[np.ix_(faces,top)]
    gram = B3.T@B3
    np.testing.assert_array_equal((-A@A)[np.ix_(top,top)], gram)
    top_spectrum = sp.Matrix(gram).eigenvals()
    top_eigenvalues = {str(value):count for value,count in sorted(top_spectrum.items(), key=lambda t: float(t[0]))}
    x = sp.Symbol("x")
    full_char = sp.factor(sp.Matrix(-A@A).charpoly(x).as_expr())
    owners = {key: [i for i,tet in enumerate(cells) if set(key) <= set(tet)] for key in keys}
    target_rows = [index[k] for k,owner in owners.items() if owner==[2]]
    grades = []
    for grade in range(4):
        seeds = [k for k,owner in owners.items() if owner==[0] and len(k)==grade+1]
        orders = transfer_orders(A, target_rows, [index[k] for k in seeds])
        finite = [v for v in orders if v is not None]
        grades.append({"grade":grade, "first_any_amplitude_order":min(finite,default=None),
                       "transfer_capable_seed_count":len(finite),
                       "individual_seeds":{"".join(map(str,k)):o for k,o in zip(seeds,orders,strict=True)}})

    roots,vectors = eigh(1j*A)
    p = vectors[top[2]]*np.conj(vectors[top[0]])
    profile = np.abs(np.exp(-1j*np.outer(CLOCK,roots))@p)**2
    check = np.array([expm(t*A)[top[2],top[0]]**2 for t in range(17)])
    assert np.max(abs(profile[::64]-check)) < 1e-12
    transfer = top_transfer(A,top[0],top[2])
    if transfer["amplitude_order"] is None:
        assert profile.max() < 1e-20
        profile = np.zeros_like(profile)
    runs, sampled = traces(A,top,lower,profile)
    small_t = 1e-2
    if transfer["amplitude_order"] is not None:
        leading = (float(Fraction(transfer["leading_stock_coefficient"])) *
                   small_t**(2*transfer["amplitude_order"]))
        assert abs(expm(small_t*A)[top[2],top[0]]**2/leading-1)<1e-3
    record = {"case":name, "tetrahedra":cell_names, "simplex_counts":counts,
              "boundary_face_count":len(exterior),
              "face_multiplicity_counts":{str(m):sum(len(owners[k])==m for k in keys if len(k)==3)
                                          for m in (1,2,3)},
              "top_squared_frequencies":top_eigenvalues, "full_squared_frequency_charpoly":str(full_char),
              "top_to_top":transfer, "max_linear_target_top_stock":float(profile.max()),
              "linear_target_peak_time":float(CLOCK[profile.argmax()]) if profile.any() else None,
              "exclusive_source_scan":grades,
              "g1_edge_stock_taylor_coefficient_order_10":leading_edge_feedback(A,boundary,top,faces,edges),
              "two_channel":runs}
    if name in ("Central vertex","Common edge"):
        assert transfer["amplitude_order"] is None
        assert all(row["max_plus_target_fraction"]<1e-26 and
                   row["max_total_stock_on_vertices_edges"]<1e-26 for row in record["two_channel"])
    return record, profile, sampled[1]


def plot(records, profiles, output):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.colors import ListedColormap

    fig,(line,heat) = plt.subplots(2,1,figsize=(9.1,7.1),
                                  gridspec_kw={"height_ratios":[2.2,1.4]},
                                  layout="constrained")
    for name,profile,color in zip(CASES,profiles,PLOT_COLORS,strict=True):
        if name not in ("Central vertex","Common edge"):
            line.plot(CLOCK,profile,label=name,color=color,lw=2)
    line.axhline(0,color="#626b78",ls="--",label="Vertex and edge joins")
    line.set(xlabel="Model time",ylabel="Stock in third tetrahedron",
             title="Unit impulse on the first tetrahedron")
    line.legend(frameon=False,ncol=2,fontsize=9,loc="upper right")
    line.spines[["top","right"]].set_visible(False)
    line.set_ylim(-.025,1)
    table = np.zeros((len(CASES),4),dtype=int)
    texts = []
    for i,record in enumerate(records):
        labels = []
        for j,d in enumerate(record["exclusive_source_scan"]):
            order = d["first_any_amplitude_order"]
            absent = not d["individual_seeds"]
            table[i,j] = 0 if absent else 1 if order is None else order+1
            labels.append("n/a" if absent else "zero" if order is None else str(order))
        texts.append(labels)
    cmap=ListedColormap(["#f4f4f4","#e5e8ee","#abd9ed","#82c4df","#b8db9d","#eacc94"])
    heat.imshow(table,aspect="auto",vmin=0,vmax=5,cmap=cmap)
    for i,row in enumerate(texts):
        for j,label in enumerate(row):
            heat.text(j,i,label,ha="center",va="center",fontsize=10)
    heat.set_xticks(range(4),["Vertex","Edge","Face","Tetrahedron"])
    heat.set_yticks(range(5),list(CASES))
    heat.set(xlabel="Exclusive starting simplex",title="First linear amplitude order into the exclusive target region")
    heat.spines[:].set_visible(False)
    heat.tick_params(length=0)
    output.parent.mkdir(parents=True,exist_ok=True)
    fig.savefig(output,dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--plot",type=Path)
    parser.add_argument("--csv",type=Path)
    args=parser.parse_args()
    pairs=[capture(name,cells) for name,cells in CASES.items()]
    records,profiles,feedback_profiles=zip(*pairs,strict=True)
    if args.plot:
        plot(records,profiles,args.plot)
    if args.csv:
        with args.csv.open("w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(("case", "model_time", "linear_target_stock",
                             "feedback_plus_target_fraction", "feedback_vertex_edge_stock"))
            for case, baseline, (target, lower) in zip(CASES,profiles,feedback_profiles,strict=True):
                writer.writerows((case,t,b,p,l) for t,b,p,l in zip(CLOCK,baseline,target,lower,strict=True))
    print(json.dumps(records,indent=2))
