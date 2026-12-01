#!/usr/bin/env python3
"""Verify the cut gaps, compensated jump, and conditional Gibbs moments."""

from itertools import product

import sympy as sp

from verify import ALPHABET, dense_hamiltonian, dense_pauli, require, weighted_graph


def dissipator(jump, state):
    rate = jump.adjoint() * jump
    return jump * state * jump.adjoint() - (rate * state + state * rate) / 2


def boundary_gap(cut_coefficients):
    """Return the exact squared commutator gap on traceless two-qubit operators."""
    paulis = [dense_pauli("".join(word)) for word in product(ALPHABET, repeat=2)]
    basis = paulis[1:]
    gram = sp.zeros(len(basis))
    for coefficient in cut_coefficients:
        commutators = [coefficient * pauli - pauli * coefficient for pauli in basis]
        columns = sp.Matrix.hstack(*(commutator.reshape(16, 1) for commutator in commutators))
        gram += columns.adjoint() * columns / 4
    require(gram.is_diagonal(), "Expected the Pauli basis to diagonalize the gap matrix")
    return min(gram.diagonal())


def exterior_coefficient(operator, exterior):
    """Project onto one exterior Pauli word and keep the operator on sites 0–1."""
    exterior_dimension = exterior.rows
    return sp.Matrix(
        4,
        4,
        lambda row, col: sp.trace(
            exterior * operator[
                row * exterior_dimension : (row + 1) * exterior_dimension,
                col * exterior_dimension : (col + 1) * exterior_dimension,
            ]
        ) / exterior_dimension,
    )


def verify_conditional_moments(h, h_squared, weights):
    """Check the leading terms before whitening and the limiting squared gap."""
    first_order = [("XII", "IX"), ("ZII", "IZ")]
    third_order = [("YZI", "ZY"), ("YXI", "XY")]
    zero = sp.zeros(4)

    for word, local_word in first_order:
        exterior = dense_pauli(word)
        require(exterior_coefficient(sp.eye(32), exterior) == zero,
                f"Unexpected constant term for {word}")
        require(exterior_coefficient(h, exterior) == weights[1] * dense_pauli(local_word),
                f"Wrong first-order moment for {word}")

    h_cubed = h * h_squared
    cubic_coefficient = weights[0] * weights[1] * weights[2] / 3
    for word, local_word in third_order:
        exterior = dense_pauli(word)
        for power, operator in enumerate((sp.eye(32), h, h_squared)):
            require(exterior_coefficient(operator, exterior) == zero,
                    f"Unexpected order-{power} term for {word}")
        require(exterior_coefficient(-h_cubed / 6, exterior)
                == cubic_coefficient * dense_pauli(local_word),
                f"Wrong cubic moment for {word}")

    limiting_moments = [dense_pauli(local_word) for _, local_word in first_order + third_order]
    gap = boundary_gap(limiting_moments)
    require(gap == 4, "Wrong limiting gap for the conditional observables")
    require(cubic_coefficient == sp.Rational(112, 125), "Wrong cubic moment scale")
    return gap, cubic_coefficient


def verify_weighted_path():
    weights = [sp.Rational(w, 5) for w in (6, 7, 8, 9)]
    boundary_left = [weights[0] * dense_pauli(p) for p in ("XI", "ZI")]
    boundary_right = [weights[2] * dense_pauli(p) for p in ("IX", "IZ")]
    exposed_gap = boundary_gap(boundary_left + boundary_right)
    end_gap = boundary_gap([weights[1] * dense_pauli(p) for p in ("IX", "IZ")])
    require(exposed_gap == sp.Rational(144, 25), "Wrong interior-support gap")
    require(end_gap == 0, "The end support should have a nontrivial cut commutant")

    terms = weighted_graph(5, [(i, i + 1, weight) for i, weight in enumerate(weights)])
    h = dense_hamiltonian(5, terms)
    v = dense_pauli("XIIII")
    h_left_bond = weights[0] * (dense_pauli("XXIII") + dense_pauli("ZZIII"))
    correction = (v * h_left_bond - h_left_bond * v) / 4
    require(correction == (v * h - h * v) / 4, "The correction must act only on the end bond")

    def l0(state):
        return dissipator(v, state)

    def l1(state):
        return dissipator(v + correction, state) - l0(state) - l2(state)

    def l2(state):
        return dissipator(correction, state)

    identity = sp.eye(32)
    zero = sp.zeros(32)
    h_squared = h**2
    require(l0(identity) == zero, "The constant coefficient must vanish")
    require(l1(identity) - l0(h) == zero, "The linear coefficient must vanish")
    require(
        l2(identity) - l1(h) + l0(h_squared) / 2 == zero,
        "The quadratic coefficient must vanish",
    )
    cubic = -l0(h * h_squared) / 6 + l1(h_squared) / 2 - l2(h)
    probe = dense_pauli("ZZIII")
    coefficient = sp.trace(probe * cubic) / 32
    require(coefficient == -sp.Rational(232, 125), "Wrong cubic disturbance coefficient")
    require(v * probe * v == -probe, "The witness must decay at rate two under L0")
    gap, cubic_moment = verify_conditional_moments(h, h_squared, weights)
    return exposed_gap, end_gap, coefficient, gap, cubic_moment


if __name__ == "__main__":
    exposed_gap, end_gap, coefficient, gap, cubic_moment = verify_weighted_path()
    print(f"Cut gaps for the interior and end supports: {exposed_gap}, {end_gap}")
    print("Constant, linear and quadratic coefficients vanish exactly.")
    print(f"Cubic generator coefficient on Z_0 Z_1: {coefficient}")
    print(f"Cubic conditional-moment coefficient: {cubic_moment}")
    print(f"Limiting squared commutator gap of the four conditional moments: {gap}")
