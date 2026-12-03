"""Face elimination, fermionic exchange and exact A=3 breakup controls."""
from itertools import combinations, product
from math import prod
import json

import numpy as np
import sympy as sp
from scipy.optimize import brentq

from ud_A3_charge_exchange import face_gram
from ud_three_cell_joins import CASES

U, G = sp.symbols("U g", nonnegative=True, real=True)
X = sp.Symbol("x")
TOL = 2e-12


def fock_basis(q):
    # Site-major orbital order: p0,n0,p1,n1,p2,n2.
    return sorted(sum(1 << i for i in p+n)
                  for p in combinations((0,2,4),q)
                  for n in combinations((1,3,5),3-q))


def lower_sign(bits, orbital):
    return (-1)**((bits & ((1 << orbital)-1)).bit_count())


def hopping(gram, q):
    basis = fock_basis(q)
    lookup = {bits:i for i,bits in enumerate(basis)}
    hop = sp.zeros(len(basis))
    double = []
    proton_pair = []
    for col,bits in enumerate(basis):
        n_p = [(bits >> (2*i)) & 1 for i in range(3)]
        n_n = [(bits >> (2*i+1)) & 1 for i in range(3)]
        double.append(sum(p*n for p,n in zip(n_p,n_n,strict=True)))
        proton_pair.append(sum(abs(int(gram[i,j]))*n_p[i]*n_p[j]
                               for i,j in combinations(range(3),2)))
        for i,j in product(range(3),repeat=2):
            if i==j or gram[i,j]==0:
                continue
            for s in (0,1):
                a,b = 2*i+s,2*j+s
                if bits & (1 << b) and not bits & (1 << a):
                    intermediate = bits ^ (1 << b)
                    dest = intermediate | (1 << a)
                    hop[lookup[dest],col] += (int(gram[i,j])*lower_sign(bits,b)*
                                              lower_sign(intermediate,a))
    assert hop == hop.T
    return basis,hop,double,proton_pair


def exchange_check(gram,q):
    basis,T,occupation,_ = hopping(gram,q)
    # Basis is ordered by minority site to compare signed and unsigned rules.
    indices = [basis.index(sum(1 << (2*i+int((i==k) != (q==1)))
                               for i in range(3))) for k in range(3)]
    assert all(occupation[i]==0 for i in indices)
    virtual = [i for i,x in enumerate(occupation) if x]
    assert all(occupation[i]==1 for i in virtual)
    assert T.extract(indices,indices)==sp.zeros(3)
    off = T.extract(indices,virtual)
    second = -off * off.T
    W = sp.Matrix([[0 if i==j else int(gram[i,j])**2 for j in range(3)]
                   for i in range(3)])
    L = sp.diag(*(sum(W[i,j] for j in range(3)) for i in range(3)))-W
    assert second==-2*L
    return [[int(entry) for entry in row] for row in second.tolist()]


def fermion_ph_spin(q):
    # c_a -> c_a^dagger, then interchange the two species.
    basis = fock_basis(q)
    matrix = sp.zeros(len(basis))
    for j,bits in enumerate(basis):
        complement = bits ^ 63
        order = [i for i in range(6) if bits & (1 << i)]
        swapped = [i^1 for i in range(6) if complement & (1 << i)]
        sign = (-1)**(sum(order)+sum(a>b for a,b in combinations(swapped,2)))
        target = sum(1 << i for i in swapped)
        matrix[basis.index(target),j] = sign
    assert matrix.T@matrix == sp.eye(9)
    return matrix


def site_gauge(q, signs):
    return sp.diag(*(prod(signs[i//2] for i in range(6) if b & (1<<i))
                     for b in fock_basis(q)))


def operator(gram,q):
    _,T,doubles,pairs=hopping(gram,q)
    return T+U*sp.diag(*doubles)+G*sp.diag(*pairs)


def compare_triangle(cycle,book):
    # At fixed charge the triangle pair operator is a scalar including doubles.
    signs = next(s for s in product((-1,1),repeat=3)
                 if all(i==j or cycle[i,j]==-s[i]*book[i,j]*s[j]
                        for i,j in product(range(3),repeat=2)))
    for q in (1,2):
        _,T,d,pair=hopping(book,q)
        ph=fermion_ph_spin(q)
        assert pair==[q*(q-1)//2]*9
        assert ph@T@ph.T==-T and ph@sp.diag(*d)@ph.T==sp.diag(*d)
        C=site_gauge(q,signs)@ph
        assert C@operator(book,q)@C.T==operator(cycle,q)


def exact_cases():
    grams={name:face_gram([tuple(map(int,x)) for x in labels])[0]
           for name,labels in CASES.items()}
    compare_triangle(grams["Face cycle"],grams["Face book"])
    rows=[]
    for name,gram in grams.items():
        ops=[operator(gram,q) for q in (1,2)]
        polys=[sp.factor(h.charpoly(X).as_expr()) for h in ops]
        rows.append({"case":name,"poly_by_charge":list(map(str,polys)),
                     "second_order_by_charge_over_t2_div_U":
                        [exchange_check(gram,q) for q in (1,2)]})
    return rows,grams


def check_face_schur(cases):
    # Face/top block of iA. Top seeds remain in range(B3) plus top coordinates.
    from ud_A3_mirror_replay import carrier
    E, delta = sp.symbols("E Delta", real=True)
    checks = []
    for name,labels in cases.items():
        cells = [tuple(map(int,label)) for label in labels]
        _,index,boundary,_,_ = carrier(cells)
        faces = [index[s] for s in index if len(s)==3]
        edges = [index[s] for s in index if len(s)==2]
        top = [index[s] for s in cells]
        B = sp.Matrix(boundary[np.ix_(faces,top)])
        assert not np.any(boundary[np.ix_(edges,faces)]@np.asarray(B,dtype=int))
        Hft,Htf = sp.I*B,-sp.I*B.T
        assert Htf@(sp.eye(len(faces))/(E-delta))@Hft == B.T@B/(E-delta)
        checks.append(name)
    return checks


def check_breakup(grams):
    qd = X**2-U*X-4
    expected = {
        1: X**2*(X-U)*((X-U)**2-1)**2*qd,
        2: X*(X-U)*(X-G)*((X-U)**2-1)*qd*((X-U-G)**2-1),
    }
    count = 0
    for gram in grams.values():
        for i,j in combinations(range(3),2):
            cut = np.zeros((3,3),dtype=int)
            cut[i,j] = cut[j,i] = gram[i,j]
            for q in (1,2):
                p = expected[q] if cut[i,j] else X**3*(X-U)**6
                assert sp.expand(operator(cut,q).charpoly(X).as_expr()-p)==0
                count += 1
        for q in (1,2):
            p = X**3*(X-U)**6
            assert sp.expand(operator(0*gram,q).charpoly(X).as_expr()-p)==0
            count += 1
    return count


def connected_nonpositive_gauge(h):
    # A basis sign gauge on the open chain exists for both species sectors.
    gauge = {0:1}
    queue = [0]
    for i in queue:
        for j in range(h.rows):
            if i==j or h[i,j]==0:
                continue
            sign = -gauge[i]*int(sp.sign(h[i,j]))
            if j in gauge:
                assert gauge[j]==sign
            else:
                gauge[j]=sign
                queue.append(j)
    assert len(gauge)==h.rows


def analytic_thresholds(grams):
    D = sp.Symbol("d", positive=True)
    triangle=grams["Face cycle"]
    chain=grams["Face chain"]
    dimer = (U-sp.sqrt(U**2+16))/2
    cub_tri = X*(X-U)**2-9*X+6*U
    cub_chain = X*(X-U)**2-8*X+6*U
    htri = X*(X-U)**2*cub_tri**2
    hchain = X*(X-U)*(X**2-U*X-2)*((X-U)**2-2)*cub_chain
    assert sp.expand(operator(triangle,1).charpoly(X).as_expr()-htri)==0
    assert sp.expand(operator(chain,1).charpoly(X).as_expr()-hchain)==0
    substitution={X:-D,U:4/D-D}
    assert sp.simplify((cub_tri-(2*U-5*X)).subs(substitution))==0
    assert sp.simplify((cub_chain-(2*U-4*X)).subs(substitution))==0
    assert sp.simplify(cub_tri.subs({X:-D-1,U:4/D-D})-2*(D**3-8)/D**2)==0
    for q in (1,2):
        connected_nonpositive_gauge(operator(chain,q))
    _,_,_,V=hopping(chain,2)
    frozen=[i for i,count in enumerate(V) if count==0]
    cutoff=operator(chain,2).extract(frozen,frozen).charpoly(X).as_expr()
    assert sp.expand(cutoff-(X-U)*(X**2-U*X-2))==0
    F = 2*D*G**3+8*G**2-D*(D**2+12)*G-8*D**2-32
    other = (4*D**2*G**3+(2*D**3+32*D)*G**2
             +(12*D**2+64-D**4)*G+32*D-4*D**3)
    determinant=operator(chain,2).charpoly(X).as_expr().subs(substitution)
    assert sp.simplify(determinant + F*other/D**4)==0
    assert sp.factor(F.subs(G,2)) == -2*D*(D+2)**2
    assert sp.expand(F.subs(G,2*sp.sqrt(2))-(4-D**2)*(8+2*sp.sqrt(2)*D))==0
    return {"dimer_energy":str(dimer),
            "triangle_ground_polynomial":str(cub_tri),
            "chain_H3_ground_polynomial":str(cub_chain),
            "chain_He3_crossing_polynomial_d_and_g":str(sp.expand(F)),
            "d_definition":"d = -E_dimer, U = 4/d-d, 0 < d <= 2",
            "triangle_critical_g_bound":"0 < g* <= 1",
            "chain_critical_g_bound":"2 < g* <= 2 sqrt(2)",
            "chain_frozen_g_to_infinity_energy":str((U-sp.sqrt(U**2+8))/2)}


def numerical_cases(grams):
    tri=grams["Face cycle"]
    chain=grams["Face chain"]

    def bottom(gram,q,u,g=0):
        return float(np.linalg.eigvalsh(np.asarray(operator(gram,q).subs({U:u,G:g}),dtype=float))[0])

    table = []
    for u in (0,1,4,16,64):
        d = 8/(np.sqrt(u*u+16)+u) # cancellation-free
        threshold=-d
        minima=[bottom(gram,1,u) for gram in (tri,chain)]
        assert minima[0]<minima[1]<threshold
        for E,b in zip(minima,(9,8),strict=True):
            assert abs(E*(E-u)**2-b*E+6*u)<2e-9
        gtri=threshold-minima[0]
        gchain=brentq(lambda g: 2*d*g**3+8*g*g-d*(d*d+12)*g-8*d*d-32,2,3,xtol=1e-14)
        errors=[abs(bottom(gram,2,u,g)-threshold) for gram,g in
                ((tri,gtri),(chain,gchain))]
        assert max(errors)<TOL
        e0=minima[0]-minima[1]
        upper=bottom(tri,2,u,gtri)-bottom(chain,2,u,gtri)
        assert e0<0<upper
        crossover=brentq(lambda g: bottom(tri,2,u,g)-bottom(chain,2,u,g),0,gtri)
        assert 0<crossover<gtri
        table.append({"U":u,"dimer_energy":threshold,"triangle_H3":minima[0],
                      "chain_H3":minima[1],"triangle_He3_critical_g":gtri,
                      "chain_He3_critical_g":gchain,
                      "He3_chain_triangle_crossover_g":crossover,
                      "max_direct_threshold_disagreement":max(errors)})
    return table


if __name__ == "__main__":
    cases,grams=exact_cases()
    print(json.dumps({"cases":cases,"face_schur_checks":check_face_schur(CASES),
                      "breakup_sector_checks":check_breakup(grams),
                      "analytic":analytic_thresholds(grams),
                      "numerical":numerical_cases(grams)},indent=2))
