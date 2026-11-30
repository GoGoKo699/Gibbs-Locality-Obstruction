#!/usr/bin/env python3
"""Verify the boundary gaps and first nonzero Taylor term on one weighted path."""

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
    return exposed_gap, end_gap, coefficient


if __name__ == "__main__":
    exposed_gap, end_gap, coefficient = verify_weighted_path()
    print(f"Cut gaps for the interior and end supports: {exposed_gap}, {end_gap}")
    print("Constant, linear and quadratic coefficients vanish exactly.")
    print(f"Cubic generator coefficient on Z_0 Z_1: {coefficient}")
