# How fast does disturbance fall as the support grows?

On the [open Ising chain](examples.md) take all fields and bonds equal to one, length 2m and A the first m spins. Use the infimum g over all nonidentity channels in the [disturbance law](optimal-disturbance.md). At every fixed sufficiently small β above zero,

```math
e^{-C_\beta m}\le g\le C_\beta e^{-c_\beta m}.
```

The upper channel has displacement bounded below independently of m. The lower bound holds for every fixed β positive with a temperature-dependent exponent. This concerns one local update. It leaves open the mixing time of a sum of generators such as those approximated in [Hahn et al.](https://arxiv.org/abs/2506.04321).

## Uniform control of a local dissipator

Order Jordan–Wigner Majoranas from the left. At each site take the string of preceding X operators followed by Z or Y. The Hamiltonian becomes a sum of adjacent Majorana bilinears with coefficients of modulus one. On the linear span, commutation with H has path matrix with imaginary off-diagonals of modulus two. Successive changes of coordinate phase give the real adjacency matrix with entries two. Its absolute column sums are at most four.

Use the [Padé construction](optimal-disturbance.md#match-the-two-sides-of-the-gibbs-state) starting at J equal to the first Z, with d = 2m−1. All required commutators through d stay on A by the path representation. For D = β ad H and a = 4β, every power of D on J has operator norm at most the corresponding power of a, by the column sums.

For term k put l = d−k. In the residual polynomial minus exponential, coefficients through degree 2l cancel. The absolute coefficient bound in that construction dominates the remaining series by the tail of exp(3a/2). For a ≤ 1/2 the trace norm of the residual after multiplying by the Gibbs state is at most

```math
a^k\sum_{j\ge 2l+1}\frac{(3a/2)^j}{j!}
\le e^{3/2}a^{k+2l+1}.
```

The commutator with the kth power costs at most twice another factor of a to power k. Integrating the physical semigroup therefore gives disturbance at most a constant times (d+1) times a to power 2d+1. Its generator differs in diamond norm from conjugation by J minus the identity map by O(a) uniformly. Indeed the zeroth B coefficient differs from J by at most exp(a/2)−1, while remaining terms cost at most a constant times the sum of a to powers 2k for k ≥ 1. Duhamel's formula and channel contraction give the same estimate for the unit-time maps. At β = 0 the channel damps an off-diagonal coherence by a factor exp(−2), proving uniform displacement for small β.

## A distant test of the entire channel

Write ρ for the global Gibbs state. Normalize the channel difference, extended by identity, to have diamond norm one and call it L. Put u = ‖Lρ‖₁, R = exp(L) and T its adjoint. The Poisson mixture gives a channel R confined to A. Hence ‖Rρ−ρ‖₁ ≤ u. With Y the last Z and F = Yρ, also ‖RF−F‖₁ ≤ u because R commutes with left multiplication by Y.

For s between one third and two thirds solve

```math
s\rho X_s+(1-s)X_s\rho=F .
```

The reciprocal of the smallest eigenvalue of ρ is at most exp(O(m)) by the norm of the spin Hamiltonian and the dimension. This also bounds the inverse of the displayed map in Hilbert–Schmidt norm. Thus ‖Xₛ‖₂ ≤ exp(O(m)). The [weighted Schwarz calculation](boundary-propagation.md#convert-small-disturbance-to-approximate-fixed-observables) gives

```math
\|(T-I)X_s\|_2\le e^{O(m)}\sqrt u.
```

Indeed the error in the weighted squared norm is at most u times the squared operator norm of Xₛ, and the cross term costs at most u times its operator norm. The lower eigenvalue bound removes the weight.

## Why interpolation costs only an exponential

Start the Majoranas at the right end, so Y is the first generator. Put N = 4m. Multiplying the equation by the inverse state on the right gives the inverse of (1−s)I + s exp(−β ad H) applied to Y. In the orthonormal coefficient basis diagonalizing the path matrix, the eigenvalues and endpoint amplitudes are

```math
\lambda_j=4\cos\frac{j\pi}{N+1},\qquad
|b_j|=\sqrt{\frac{2}{N+1}}\sin\frac{j\pi}{N+1},
\quad 1\le j\le N .
```

Choose N evenly spaced x values from 1 to 2 inclusive, setting s = 1/(1+x). The coefficient matrix has entries (1+xᵢ)bⱼ/(xᵢ+yⱼ), with yⱼ = exp(−βλⱼ). Its inverse has norm at most exp(O(N)). To see this for the Cauchy factor, interpolate the numerator polynomial of degree below N of a sum of simple fractions after multiplying by the common denominator. Recover the individual residues at −yⱼ. Lagrange interpolation gives numerator products bounded by a constant to power 2N. The two denominator products are

```math
\prod_{h\ne i}|x_i-x_h|,\qquad \prod_{k\ne j}|y_j-y_k|.
```

The first equals (i−1)!(N−i)! divided by (N−1) to power N−1, at least exponential in −N by the binomial bound and factorial estimate. The second is bounded below by the corresponding λ product times (β exp(−4β)) to power N−1. The monic polynomial with these λ roots is 2 to power N times the Chebyshev polynomial U of index N evaluated at λ/4. Differentiating its sine formula gives root derivative magnitude at least 2 to power N times (N+1)/4. Finally the smallest endpoint amplitude is at least a constant times N to power −3/2. Thus all N individual Majoranas are fixed by T within operator norm error exp(O(m))√u.

## From generators to a diamond estimate

For a Stinespring isometry V write T(X) = V†(X ⊗ I)V. For a unitary generator U fixed within error e, the squared operator norm of (U ⊗ I)V−VU is at most 2e by expanding its square. Telescope products of at most N generators. Their monomials give the Pauli basis up to phases, each fixed within exp(O(m)) times the fourth root of u. Expand any system and ancilla contraction in this basis. Each ancilla coefficient has norm at most one by normalized partial trace and there are only 4 to power 2m terms. By duality ‖R−I‖ in diamond norm is therefore at most exp(O(m)) times the fourth root of u. Conversely the exponential series gives ‖R−I‖ at least 1−(exp(1)−2) because ‖L‖ is one. This proves the converse even for channels approaching identity. A bound on the smallest individual mode spacing alone would pay a spurious logarithm in the exponent.

## Check the example

Run `python3 verification/check_growing_endpoints.py` from the repository root with NumPy. The test solves weighted equations in the energy basis of two and four spins and compares the reconstructed orbit with a commuting control. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.

[Overview](../README.md) · [Worked example](../learning/WATROUS_BRIDGE.md#growing-endpoints) · [Code](../verification/check_growing_endpoints.py)
