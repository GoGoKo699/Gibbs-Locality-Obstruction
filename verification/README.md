# Verification

The suite combines exact rational checks of commutator ranks and leading Taylor coefficients with high-precision checks of conditional moments and full-state disturbance.

## Run

Python 3.10 or newer is required. From the repository root:

```sh
python -m pip install -r verification/requirements.txt
python verification/verify.py
python verification/verify_high_temperature.py
python verification/verify_endpoint_support.py
python verification/verify_boundary.py
```

The first script writes `verification/results.json` and exits unsuccessfully if an expected rank, conserved observable, or channel property fails. It accepts an optional `--output PATH`. The output records the Python and SymPy versions; no random seed is needed.

## What is computed

For a support $`A`$, expand a traceless Hermitian observable in the Pauli basis and form the real linear map

```math
K_A(H):Q_A\longmapsto\frac{[Q_A\otimes I_{A^c},H]}{2i}.
```

The matrix has $`4^n`$ rows and $`4^{|A|}-1`$ columns. Its coefficients are rational for all Hamiltonians in this suite. `SymPy DomainMatrix.rref`, explicitly over the field `QQ`, gives the rank. The full local commutant has dimension

```math
1+\bigl(4^{|A|}-1-\mathrm{rank}K_A(H)\bigr).
```

The added one is the identity, which is excluded from the input basis. Site labels start at zero, with site 0 the leftmost tensor factor. The result file lists every Hamiltonian as a Pauli coefficient dictionary.

An independent check reconstructs all 15 commutator columns on the disconnected support $`A=\{0,2\}`$ of a three-qubit weighted path. It compares the Pauli implementation against direct dense Kronecker products. This checks phases, normalization, and tensor ordering using a separate matrix representation.

## High-temperature witness

The [high-temperature verifier](verify_high_temperature.py) uses exact dense SymPy matrices with the existing dependency. It checks the weighted five-spin path with bond weights 6/5, 7/5, 8/5, and 9/5. The two equal-size supports have squared commutator gaps 144/25 on sites 1–2 and zero on sites 0–1. For the compensated jump on the end support, the constant, linear, and quadratic coefficients vanish exactly. The observable $`Z_0 Z_1`$ detects a cubic coefficient of $`-232/125`$ for the generator's action on the normalized Gibbs state. The [analytical theorem](../science/high-temperature.md#a-matched-five-spin-example) derives the corresponding fixed-time channel coefficient and the volume-uniform bounds. The same script checks that the two exterior moments on sites 2 and 3 vanish through second order, that each has leading coefficient 112/125 in the corresponding local Pauli direction, and that the limiting four-operator squared commutator gap is 4. The [endpoint converse](../science/endpoint-converse.md) uses these identities to bound every channel on the endpoint pair.

## Endpoint support scaling

The [endpoint support verifier](verify_endpoint_support.py) checks all leading entries of the nearest three-by-three covariance block for a weighted six-spin path using exact rational arithmetic. After stripping the distance and bond factors, the leading principal minors are $`1,-1/3,-1/135`$. The same verifier reconstructs the conditional-moment identity using full four-spin matrices and checks the sign from the exterior Majorana convention.

For endpoint sizes one, two, and three, the verifier constructs the mode-dependent attenuator and tests the two positive matrices that certify its complete positivity. It reconstructs the whole Gaussian density operator in each particle-number sector and computes the trace disturbance with 45-digit working precision. At endpoint size three, the trace disturbance divided by $`\beta^5`$ is approximately 46.05, 45.56, and 45.40 for $`\beta=0.04,0.02,0.01`$, respectively. These finite checks audit the construction and scaling. The arbitrary-channel converse and the proof for all fixed endpoint sizes are on the [science page](../science/endpoint-support-law.md).

## Expected results

For the graph witnesses,

```math
H_G=\sum_{\{i,j\}\in E}w_{ij}(X_iX_j+Z_iZ_j).
```

The path uses weights $`1,5/4,3/2`$; the star uses the same weights on the three edges incident on its center; the cycle uses $`1,5/4,3/2,7/4`$. These are bounded, positive rational weights with distinct squared weights at each vertex.

| Case | Support checked | Expected rank | Full commutant dimension |
|---|---|---:|---:|
| Weighted path, $`n=4`$ | Each of the four three-site subsets | 63 | 1 |
| Weighted star, $`n=4`$ | Each of the four three-site subsets | 63 | 1 |
| Weighted cycle, $`n=4`$ | Each of the four three-site subsets | 63 | 1 |
| Homogeneous open TFIM, $`n=4`$, $`J=g=1`$ | Each of the four three-site subsets | 63 | 1 |
| Equal-weight star, $`n=4`$ | Its three leaves | 59 | 5 |
| Commuting open Ising chain, $`n=4`$, $`g=0`$ | Site 0 | 2 | 2 |
| Homogeneous open TFIM, $`n=3`$, $`J=g=1`$ | Disconnected endpoints $`\{0,2\}`$ | 14 | 2 |

Here the transverse-field Ising convention is

```math
H_{\rm TFIM}=-\sum_{j=0}^{n-2}Z_jZ_{j+1}-g\sum_{j=0}^{n-1}X_j.
```

Checking every support of size $`n-1`$ covers every smaller proper support for that same Hamiltonian: any smaller-support commuting operator can be extended by identities to an $`n-1`$-site support. A nonzero traceless observable remains nonzero and traceless under this extension. Thus the 16 positive rank checks establish scalar commutants for every proper subset of each of these four explicit four-qubit Hamiltonians.

### Why the exceptions are included

- **Repeated boundary weights:** the equal-weight star preserves permutations of its leaves. The script constructs `SWAP(1,2)` as a computational-basis permutation and verifies its commutator exactly. The three-leaf collective-spin commutant has dimension $`1^2+2^2=5`$, explaining rank 59. This checks the failure of individual-spin separation when the Vandermonde nodes coincide. Distinct squared weights are a sufficient witness condition, not a claimed necessary condition for every rigid Hamiltonian.
- **Commuting interactions:** at $`g=0`$, the Ising chain commutes with $`Z_0`$. Local dephasing in the $`Z_0`$ basis therefore preserves its Gibbs state at every temperature. The script verifies the conserved observable directly.
- **Symmetry-restricted families:** for the odd three-site homogeneous TFIM, reflection is `SWAP(0,2)` and acts trivially on the central site. It is a nonscalar conserved operator with proper disconnected support. Thus all-subset genericity in the full interaction space cannot simply be transferred to the homogeneous reflection-symmetric family. This exception does not concern the theorem for proper contiguous intervals.
- **Infinite temperature:** at $`\beta=0`$, every Hamiltonian has Gibbs state $`I/16`$ in the four-site example. The nonidentity local CPTP channel $`\mathcal E(M)=(M+Z_0MZ_0)/2`$ fixes that state exactly. It changes the valid probe state $`(I+X_0)/16`$ and sends $`X_0`$ to zero. This verifies why the finite-temperature rigidity statement excludes $`\beta=0`$.

## What these checks do and do not establish

These are exact finite checks of representative graph geometries, the disconnected-support issue, and explicit scope boundaries. They are not a proof of the arbitrary-size theorem or an estimate of how often a randomly chosen Hamiltonian is rigid. The general proof must establish boundary coefficient isolation, Vandermonde separation, iterative removal of boundary sites, and the nonzero-polynomial genericity argument.

The passage from scalar local commutants to channel rigidity uses the known characterization of sensitivity to nonidentity local channels, together with

```math
[Q_A\otimes I,e^{-\beta H}]=0\quad\Longleftrightarrow\quad[Q_A\otimes I,H]=0
\qquad(0\lt |\beta|\lt \infty).
```

The channel characterization is due to Lie and Ng, *Physical Review A* **108**, 012417 (2023), Theorem 3: [arXiv:2303.02376](https://arxiv.org/abs/2303.02376). The suite does not independently prove that characterization. Its exact Lindbladian consequence concerns individually valid GKSL terms that each annihilate the Gibbs state. The high-temperature check verifies the finite example and supports the separate analytical estimates for one update.

## Cost and limits

For a Hamiltonian with $`T`$ Pauli terms, assembling a support matrix takes $`O(nT4^{|A|})`$ elementary Pauli operations. Exact Gaussian elimination is exponential in the support size; a dense arithmetic-operation bound is $`O(4^n(4^{|A|})^2)`$, with additional rational bit growth. The largest matrix used here is $`256\times63`$; there are 19 rank computations in total. This is a small-system verification tool, not a many-body scalability benchmark. Runtime is printed by the script, while the JSON omits timing so its scientific content remains reproducible.

## Short exteriors

[Boundary propagation](../science/boundary-propagation.md) uses several weightings of the same conditional moment. The [exact check](verify_boundary.py) expands the unnormalized four-spin Gibbs operator through degree three with bond weights 1, 2 and 3. The normalization cancels in the score equation. With site 3 outside, the traceless commutant on sites 0–2 has dimensions 15, 3 and 0 at depths zero, one and two. Removing just the first $`ZZ`$ term changes the last dimension to one.

The [Gaussian check](verify_endpoint_support.py) includes support/exterior sizes (2,1), (3,1) and (3,2). It tests the completed basis, physical auxiliary covariance, exact marginal target to numerical tolerance and full-state trace change. For (3,1) the trace change divided by $`\beta^5`$ is approximately 46.04, 45.42 and 45.11 at $`\beta=0.04,0.02,0.01`$ respectively, for the hopping weights specified in the script. These sample ratios test the channel construction. The all-channel lower bound uses the proof.

## Optimal disturbance

Run `python verification/verify_optimal_disturbance.py` with the same SymPy environment. It checks coefficient cancellation through twice each order and positive definiteness through depth nine. For the [branching example](../science/optimal-disturbance.md#a-branching-example) the first two commutators of the seed commute with both exterior Pauli directions. The third reaches the exterior.

The direct matrix calculation uses the four generator terms on the unnormalized exponential. The maximum absolute entry is zero at degrees zero through four and $`7306/3`$ at degree five. Dividing by the partition function divides this leading coefficient by 32. This checks the generator residual on one tree. The all-depth positivity proof and the passage to the channel are in [the theorem](../science/optimal-disturbance.md).

## One-shell witness

Run `python verification/verify_local_certificate.py` with the same SymPy requirements. On two through four sites it expands the depth-one generator directly, with a transverse field and a ZZ boundary bond. It checks that the first three coefficients vanish and that a cubic coefficient survives tracing out sites beyond the neighbor. The rows report system size and the largest absolute entry of that normalized local coefficient. Uniformity in volume is established in the [proof](../science/local-certificate.md).

## Temperature band

[Proof](../science/temperature-band.md) · [Script](check_temperature_band.py)

A direct two-spin Gibbs calculation checks the marginal difference quotient at relative and cubic widths. It does not optimize over channels.

Run with Python 3.11 or later with NumPy and SciPy at the repository root, keeping assertions enabled.

```bash
python3 verification/check_temperature_band.py
```

Expected output follows.

```text
Two widths and two temperatures recover the interior term
```

## How fast does disturbance fall as the support grows?

[Proof](../science/growing-endpoints.md)

Run `python3 verification/check_growing_endpoints.py` from the repository root with NumPy. The test solves weighted equations in the energy basis of two and four spins and compares the reconstructed orbit with a commuting control. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.
