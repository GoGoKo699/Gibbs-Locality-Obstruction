# A local certificate for baths of arbitrary size

[Overview](../README.md) · [Boundary test](boundary-propagation.md) · [Optimal update](optimal-disturbance.md)

The depth law can be certified without knowing the bath volume or observing the entire bath. Only one shell of neighbors needs to be measured. A quantitative condition on the cut and interior is essential.

## Theorem

Use the two-body spin model and [Pauli grouping](high-temperature.md) with a nonempty proper region A. Let W contain A and its neighbors. Uniformly bound the number of spins in A, the degree and the individual one-site and bond norms. Drop scalar offsets. For the cut coefficients $`S_j`$ and interior Hamiltonian $`H_A`$, set $`C_{jk}=\mathrm{ad}_{H_A}^k(S_j)`$ and

```math
\gamma_d=\min_{\mathrm{Tr}X=0,\ \|X\|_2=1}
\sum_{j,\ 0\le k\le d}\|[C_{jk},X]\|_2^2 .
```

Here 2 denotes Hilbert–Schmidt norm. This is a smallest eigenvalue calculation on traceless matrices. Its positivity is equivalent to generation of the full matrix algebra, since each generator is Hermitian or skew-Hermitian and any proper unital star subalgebra has nonscalar commutant.

Fix d and a positive lower bound on $`\gamma_d`$. For any channel E on A let $`\Delta_U`$ denote the trace norm of the difference of the U marginal before and after applying E to the global Gibbs state. For U equal to W or the entire graph V define $`g_U`$ as the infimum of $`\Delta_U/\|\mathcal E-\mathrm{id}\|_\diamond`$ over nonidentity channels. Then for sufficiently small positive β,

```math
c\beta^{2d+1}\le g_W\le g_V.
```

If d is the **first** full depth for each member of the family, also $`g_V\le C\beta^{2d+1}`$. The upper channel stays a fixed positive diamond distance from identity. All constants and the temperature interval are uniform given the stated bounds. This is a high-temperature statement for fixed local resources. The size and structure of the distant bath may change with β.

## A lower bound visible on W

Let $`a=\dim A`$, $`\sigma=\rho_A`$ and let $`M_j`$ be the moment of the centered exterior Pauli from the [local expansion](high-temperature.md#linear-lower-bound-for-all-local-channels). Uniformly,

```math
\sigma=(I-\beta H_A)/a+O(\beta^2),\qquad
F_j=M_j/\beta=-S_j/a+O(\beta).
```

Indeed, deleting every term touching W costs bounded norm. In the ordered expansion around the remaining Hamiltonian, every unperturbed Gibbs power has Schatten norm one at the reciprocal power. Two or more insertions thus have trace norm O(β²) after normalization, independently of exterior dimension. The exterior contribution at first order acts on neighbors alone and disappears from the centered moment and the normalized interior reduction. This only uses the expansion to first order, irrespective of d.

Suppose a uniform bound fails. Choose a sequence with β tending to zero and normalized channel differences L of unit diamond norm for which $`u=\|(L\otimes\mathrm{id})(\rho_W)\|_1=o(\beta^{2d+1})`$. We have $`\|L\sigma\|_1\le u`$ and $`\|LF_j\|_1\le 2u/\beta`$ by trace duality on W. Pass to fixed local dimensions and a subsequence where the bounded local coefficients and maps L converge. The limiting coefficients retain the positive gap by continuity.

Apply the [weighted Schwarz estimate](boundary-propagation.md#convert-small-disturbance-to-approximate-fixed-observables) with $`T=(e^L)^*`$ and $`\Omega_s X=s\sigma X+(1-s)X\sigma`$. Its proof needs only the last two norm bounds, bounded F and a uniform positive lower bound for σ. It yields

```math
\|(T-\mathrm{id})\Omega_s^{-1}F_j\|_2
=O(\sqrt{u/\beta})=o(\beta^d).
```

The divided difference at k+1 distinct fixed interpolation points equals $`(-\mathrm{ad}_\sigma)^k`$ times the product of the corresponding inverse maps applied to $`F_j`$. Dividing by $`\beta^k`$ gives the negative limiting $`C_{jk}`$ by the first-order expansions. The limiting T therefore fixes each generator through d. It is unital and trace preserving since the limiting σ is maximally mixed and $`e^L`$ asymptotically fixes σ. The multiplicative-domain argument in the [boundary proof](boundary-propagation.md#extract-successive-commutators) forces T to be the identity. Its norm-one generator cannot exponentiate to identity because the only zero of $`e^z-1`$ in the closed unit disk is simple and at zero. This contradiction proves the local bound. Partial trace gives the comparison with global disturbance.

## Controlling the global remainder

At first full depth choose a traceless Hermitian J in the previous commutant with Hilbert–Schmidt norm one, allowing the full matrix algebra as commutant at depth −1. The [Padé update](optimal-disturbance.md) uses only $`A_k=\beta^k\mathrm{ad}_H^kJ`$ through d. Those operators stay on A by the support argument there. Its positivity proof is unchanged.

To control the modular exponential independently of the norm of H, one can avoid the infinite series. For any fixed r the r-fold commutator of J has bounded norm uniformly. With initial support size m, a term in the nested expansion after l steps touches at most m+l sites. If the sum of interaction norms incident on any site is at most b, the next step multiplies the sum of norm bounds by at most $`2b(m+l)`$. Only orders through 2d+1 are needed.

In detail, put $`D=\beta\,\mathrm{ad}_H`$. Taylor-expand $`e^{-tD}D^rJ\,\rho`$ in t through order h at zero. Its derivative of order h+1, up to sign, equals

```math
\rho^t (D^{r+h+1}J)\rho^{1-t}.
```

For $`0\le t\le1`$ its trace norm is bounded by $`\|D^{r+h+1}J\|_\infty`$ by Schatten Hölder. Thus in the [Padé residual](optimal-disturbance.md#match-the-two-sides-of-the-gibbs-state), for the term of degree i in $`q_{d-k}(-D)A_k`$, take r=k+i and h=2(d−k)−i. The retained terms cancel by the polynomial identity. Each remainder is uniformly $`O(\beta^{2d-k+1})`$. Commuting with $`A_k^\dagger`$ and integrating the resulting local semigroup gives global trace disturbance $`O(\beta^{2d+1})`$.

At β=0 the generator dephases between extreme eigenvectors of J. Its spectral diameter is at least $`1/\sqrt a`$ by normalization and tracelessness. The generator changes by O(β) in diamond norm with bounded local dimensions and coefficients, so finite displacement persists uniformly.

## What conditioning buys

The [five-spin branching example](optimal-disturbance.md#a-branching-example) keeps depth two and its positive gap when arbitrary bounded-degree bounded-strength baths are attached through the exterior spin. A fifth-order signal must already appear on the original five sites for any update of fixed displacement. Conversely, scale every bond across a full-depth-zero cut by an arbitrarily small positive factor. The algebra remains full, but the first-order disturbance of a local operation fixing the isolated marginal can shrink with that factor. For instance take zero interior Hamiltonian and fixed nonidentity unital conjugation on A. This rules out a uniform linear lower coefficient based on depth alone.
