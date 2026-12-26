"""Check the endpoint covariance scaling and the Gaussian local channel."""

from itertools import combinations

from mpmath import mp
import sympy as sp


def exact_cross_minor():
    """The six-site weighted path has the predicted leading fifth-order mode."""
    z = sp.symbols("z")
    coefficients = sp.Poly(sp.series(sp.tanh(z) / z, z, 0, 8).removeO(), z)
    hankel = sp.Matrix(
        3,
        3,
        lambda i, j: coefficients.nth(i + j) if (i + j) % 2 == 0 else 0,
    )
    assert [hankel[:k, :k].det() for k in (1, 2, 3)] == [
        1,
        -sp.Rational(1, 3),
        -sp.Rational(1, 135),
    ]

    beta = sp.symbols("beta")
    weights = [1 + sp.Rational(j, 5) for j in range(5)]
    h = sp.zeros(6)
    for j, value in enumerate(weights):
        h[j, j + 1] = h[j + 1, j] = value
    cut = (-beta * h / 4 + beta**3 * h**3 / 48 - beta**5 * h**5 / 480)
    cross = cut.extract([2, 1, 0], [3, 4, 5])
    for i in range(3):
        for j in range(3):
            distance = i + j + 1
            if distance % 2 == 0:
                assert cross[i, j] == 0
                continue
            leading = -sp.prod(weights[2 - i : 3 + j]) * coefficients.nth(i + j)
            leading /= 2 ** (distance + 1)
            polynomial = sp.Poly(cross[i, j], beta)
            assert polynomial.nth(distance) == leading
            assert all(polynomial.nth(order) == 0 for order in range(distance))
    print("Exact six-site parity blocks and cross-correlation coefficients pass.")


def occupation_covariance(site_count, beta):
    """Use one-particle hopping 1+j/5 in a fixed open chain."""
    h = mp.zeros(site_count)
    for i in range(site_count - 1):
        h[i, i + 1] = h[i + 1, i] = 1 + mp.mpf(i) / 5
    energies, modes = mp.eigsy(h)
    occupations = mp.diag([1 / (1 + mp.exp(beta * value)) for value in energies])
    return modes * occupations * modes.T


def submatrix(matrix, rows, columns):
    return mp.matrix([[matrix[i, j] for j in columns] for i in rows])


def gaussian_density(covariance):
    """Build the full number-preserving Fock density by its exterior powers."""
    site_count = covariance.rows
    identity = mp.eye(site_count)
    odds = (identity - covariance) ** -1 * covariance
    normalization = mp.det(identity - covariance)
    density = mp.zeros(2**site_count)
    density[0, 0] = normalization
    for particles in range(1, site_count + 1):
        configurations = list(combinations(range(site_count), particles))
        indices = [sum(1 << i for i in occupied) for occupied in configurations]
        for i, rows in enumerate(configurations):
            for j in range(i, len(configurations)):
                value = normalization * mp.det(submatrix(odds, rows, configurations[j]))
                density[indices[i], indices[j]] = density[indices[j], indices[i]] = value
    assert abs(sum(density[i, i] for i in range(density.rows)) - 1) < mp.mpf("1e-35")
    return density


def majorana(site, component, site_count):
    """Represent a Majorana in the same little-endian Fock basis."""
    operator = mp.zeros(2**site_count)
    for state in range(2**site_count):
        lower_parity = (-1) ** (state & ((1 << site) - 1)).bit_count()
        phase = 1 if component == 0 else 1j * (-1) ** ((state >> site) & 1)
        operator[state ^ (1 << site), state] = lower_parity * phase
    return operator


def partial_trace_exterior(matrix, support_size):
    support_dim = 2**support_size
    exterior_dim = matrix.rows // support_dim
    return mp.matrix([
        [
            sum(matrix[i + support_dim * k, j + support_dim * k] for k in range(exterior_dim))
            for j in range(support_dim)
        ]
        for i in range(support_dim)
    ])


def check_conditional_moments():
    """Check the sign, parity string, and anticommutator with dense operators."""
    support_size = 2
    site_count = 4
    covariance = occupation_covariance(site_count, mp.mpf("0.07"))
    state = gaussian_density(covariance)
    marginal = partial_trace_exterior(state, support_size)
    support_operators = [
        (majorana(site, component, site_count), majorana(site, component, support_size))
        for site in range(support_size)
        for component in range(2)
    ]
    for site in range(support_size, site_count):
        for component in range(2):
            exterior = majorana(site, component, site_count)
            left = partial_trace_exterior(exterior * state, support_size)
            right = mp.zeros(2**support_size)
            for global_operator, local_operator in support_operators:
                product = global_operator * exterior * state
                cross_moment = sum(product[j, j] for j in range(product.rows))
                right += cross_moment * (local_operator * marginal + marginal * local_operator)
            assert mp.norm(left) > mp.mpf("1e-8")
            assert mp.norm(left - right / 2) < mp.mpf("1e-35")
    print("Wick conditional-moment identity passes in the full four-spin space.")


def support_channel(support_size, beta, exterior_size):
    site_count = support_size + exterior_size
    covariance = occupation_covariance(site_count, beta)
    support = list(range(support_size - 1, -1, -1))
    exterior = list(range(support_size, site_count))
    cross = submatrix(covariance, support, exterior)
    # Complete a short sequence of measured columns with coordinate vectors.
    basis = mp.eye(support_size)
    for j in range(exterior_size):
        for i in range(support_size):
            basis[i, j] = cross[i, j]
    modes, _ = mp.qr(basis)
    q = modes.T * submatrix(covariance, support, support) * modes
    v = modes.T * cross
    rates = [(8 * beta**2) ** (support_size - 1 - i) for i in range(support_size)]
    x = mp.diag([mp.exp(-p) for p in rates])
    normalized = [
        [(p + r) / mp.sqrt(p * r) for r in rates]
        for p in rates
    ]
    minimum = min(
        min(mp.eigsy(
            mp.matrix([
                [coefficient * r[i, j] for j, coefficient in enumerate(row)]
                for i, row in enumerate(normalized)
            ]),
            eigvals_only=True,
        ))
        for r in (q, mp.eye(support_size) - q)
    )
    assert minimum > mp.mpf("0.5")
    assert all(abs(q[i, i] - mp.mpf("0.5")) < mp.mpf("1e-35") for i in range(support_size))
    y = q - x * q * x
    w = mp.diag([mp.sqrt(1 - x[i, i] ** 2) for i in range(support_size)])
    auxiliary = w ** -1 * y * w ** -1
    occupations = mp.eigsy(auxiliary, eigvals_only=True)
    assert min(occupations) > 0 and max(occupations) < 1
    assert mp.norm(x * q * x + w * auxiliary * w - q) < mp.mpf("1e-35")
    assert mp.norm(v - x * v) > 0
    block = submatrix(covariance, exterior, exterior)
    original = mp.matrix(site_count, site_count)
    final = original.copy()
    for i in range(support_size):
        for j in range(support_size):
            original[i, j] = final[i, j] = q[i, j]
        for j in range(exterior_size):
            original[i, j + support_size] = original[j + support_size, i] = v[i, j]
            final[i, j + support_size] = final[j + support_size, i] = x[i, i] * v[i, j]
    for i in range(exterior_size):
        for j in range(exterior_size):
            row, col = i + support_size, j + support_size
            original[row, col] = final[row, col] = block[i, j]
    for i in range(exterior_size, support_size):
        assert mp.norm(v[i, :]) < mp.mpf("1e-35")
    return minimum, original, final


def check_finite_scaling():
    """Read the exponent from the full state, with no determinant underflow."""
    for support_size, exterior_size in ((1, 1), (2, 2), (3, 3), (2, 1), (3, 1), (3, 2)):
        exponent = 2 * support_size - 1
        ratios = []
        for beta in (mp.mpf("0.04"), mp.mpf("0.02"), mp.mpf("0.01")):
            minimum, original, final = support_channel(support_size, beta, exterior_size)
            difference = gaussian_density(original) - gaussian_density(final)
            norm = sum(abs(value) for value in mp.eigsy(difference, eigvals_only=True))
            ratios.append(norm / beta**exponent)
            print(
                f"m={support_size}, exterior={exterior_size}, beta={mp.nstr(beta, 3)}, "
                f"CP margin={mp.nstr(minimum, 6)}, trace / beta^{exponent}={mp.nstr(ratios[-1], 6)}"
            )
        assert min(ratios) > 0
        assert max(ratios) < mp.mpf("1.25") * min(ratios)


def main():
    mp.dps = 45
    exact_cross_minor()
    check_conditional_moments()
    check_finite_scaling()


if __name__ == "__main__":
    main()
