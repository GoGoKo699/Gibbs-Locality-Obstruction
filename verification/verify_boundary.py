"""Taylor coefficients and commutant ranks from four physical spin matrices."""

from functools import reduce
from math import factorial

import sympy as sp

I, X, Z = sp.eye(2), sp.Matrix([[0, 1], [1, 0]]), sp.diag(1, -1)


def tensor(*ops):
    return reduce(sp.kronecker_product, ops)


def chain(length, both):
    h = sp.zeros(2**length)
    for j in range(length - 1):
        for axis in (X, Z):
            if not both and j == 0 and axis == Z:
                continue
            factors = [I] * length
            factors[j:j+2] = [axis, axis]
            h += (j + 1) * tensor(*factors)
    return h


def moment(matrix, axis):
    """Normalized contraction on the last spin alone."""
    return sp.Matrix(8, 8, lambda i, j: sp.trace(
        matrix[2*i:2*i+2, 2*j:2*j+2] * axis
    ) / 2)


def verify(both=True):
    h, local = chain(4, both), chain(3, both)
    series = [(-h)**k / factorial(k) for k in range(4)]
    marginal = [moment(term, I) for term in series]
    tests = [[], [], []]
    for axis in (X, Z):
        # Divide by the first-order coefficient -3 of the cut bond.
        f = [-moment(term, axis) / 3 for term in series[1:]]
        scores = []
        for t in (0, sp.Rational(1, 2), 1):
            coeffs = []
            for k in range(3):
                term = f[k]
                for j in range(1, k + 1):
                    term -= (t * marginal[j] * coeffs[k-j]
                             + (1-t) * coeffs[k-j] * marginal[j])
                coeffs.append(term)
            scores.append(coeffs)
        expected = tensor(I, I, axis)
        for k in range(3):
            # Equally spaced nodes 0, 1/2, 1. Lower powers must disappear.
            for power in range(k+1):
                difference = sum((
                    (-1)**(k-i) * sp.binomial(k, i) * scores[i][power]
                    for i in range(k+1)
                ), sp.zeros(8)) * 2**k / factorial(k)
                assert difference == (expected if power == k else sp.zeros(8))
            tests[k].append(expected)
            expected = local * expected - expected * local

    rows, dimensions = [], []
    for layer in tests:
        for obs in layer:
            rows.append(tensor(obs, sp.eye(8)) - tensor(sp.eye(8), obs.T))
        dimensions.append(63 - sp.Matrix.vstack(*rows).rank())
    assert dimensions == [15, 3, 0 if both else 1]
    far_x = tensor(X, I, I, I)
    assert (far_x * h == h * far_x) == (not both)
    print("Both far couplings:", both, "traceless commutant dimensions:", dimensions)


if __name__ == "__main__":
    verify()
    verify(both=False)
