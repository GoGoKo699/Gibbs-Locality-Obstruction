"""Exact series for an interacting five-spin tree and positivity checks."""
from math import factorial

import sympy as sp


def coefficient(order, j):
    return ((-1)**j * sp.binomial(2*order-j, order)
            / (sp.binomial(2*order, order)*factorial(j)))


def check_polynomials():
    for d in range(10):
        gram = sp.Matrix(d+1, d+1, lambda i, j:
                         coefficient(d-min(i, j), abs(i-j)) / (1 if i == j else 2))
        assert gram.is_positive_definite
        for m in range(2*d+1):
            value = sum((-1)**m * coefficient(d, j) / factorial(m-j)
                        for j in range(min(d, m)+1))
            assert value == (coefficient(d, m) if m <= d else 0)


def at_site(pauli, site):
    return sp.kronecker_product(*(pauli if k == site else sp.eye(2)
                                  for k in range(5))).as_mutable()


def check_tree():
    x = [at_site(sp.Matrix([[0, 1], [1, 0]]), i) for i in range(5)]
    z = [at_site(sp.diag(1, -1), i) for i in range(5)]
    edges = [(0, 1, 1), (1, 2, 2), (2, 3, 1), (2, 4, 3)]
    h = sum((w*(x[i]*x[j]+z[i]*z[j]) for i, j, w in edges), x[2]+z[4])
    a = [x[3]]
    for _ in range(3):
        a.append(h*a[-1]-a[-1]*h)
    # Commuting with both exterior Paulis tests support independently of order.
    assert [all(b*p == p*b for p in (x[0], z[0])) for b in a] == [
        True, True, True, False]

    # Direct series on the entire state. Avoid replacing the four terms
    # by the commutator used to bound the residual in the proof.
    rho = [(-h)**m/factorial(m) for m in range(6)]
    maxima = []
    for m in range(6):
        residual = sp.zeros(32)
        for k in range(3):
            for j in range(3-k):
                if m < 2*k+j:
                    continue
                u, v, r = a[k], a[k+j], rho[m-2*k-j]
                term = v*r*u.H + u*r*v.H - u.H*v*r - r*v.H*u
                residual += coefficient(2-k, j)*term/2
        assert sp.trace(residual) == 0 and residual == residual.H
        maxima.append(max(map(abs, residual)))
    assert maxima == [0]*5 + [sp.Rational(7306, 3)]
    print("Maximum absolute entry by degree:", maxima)


if __name__ == "__main__":
    check_polynomials()
    check_tree()
    print("Padé identities and positive matrices through depth nine passed.")
