# Gibbs Locality Obstruction

**Can a physical operation confined to part of an interacting quantum system preserve its entire Gibbs state exactly?**

For generic two-body qubit Hamiltonians on any fixed finite connected graph, the answer is **only if the operation is the identity**. This holds on every proper subsystem, including disconnected subsets and regions containing all but one site, at every finite nonzero inverse temperature.

```math
(\mathcal E_A\otimes\mathrm{id}_{A^c})(\rho_\beta)=\rho_\beta
\quad\Longrightarrow\quad
\mathcal E_A=\mathrm{id}_A,
\qquad
\rho_\beta=\frac{e^{-\beta H}}{\mathrm{Tr}(e^{-\beta H})}.
```

Here “generic” means an open dense set of full measure in the real coefficient space of all allowed one-site and edge two-site interactions. The exceptional Hamiltonians form a proper algebraic set. The same generic Hamiltonian satisfies the conclusion for all finite nonzero inverse temperatures.

**How close can a local update come to preserving equilibrium?** Begin with the operators on the inside of the cut that couple to the exterior. Let $`d`$ be the first commutator depth at which they generate the full local algebra under the interior Hamiltonian. For a fixed finite system the least global trace disturbance per unit diamond displacement is

```math
\Theta(\beta^{2d+1})\qquad(\beta\downarrow0).
```

The [optimal update](science/optimal-disturbance.md) uses only the supported region. Choose an observable invisible to the boundary through depth $`d-1`$, compute its first $`d`$ commutators and combine them into a physical dissipative evolution. The channel changes some input by a fixed amount even as its effect on the Gibbs state vanishes. On a weighted path an endpoint of $`m`$ spins has $`d=m-1`$. A [branching tree](science/optimal-disturbance.md#a-branching-example) illustrates the same law beyond a chain.

**What if the bath grows?** A [one-shell certificate](science/local-certificate.md) gives the same optimal exponent uniformly over bounded-degree baths with bounded interactions, a bounded update region and a positive lower bound on its depth-d commutator gap. Measuring the region and its neighbors already witnesses the lower bound.

## Principal results

| Result | Meaning |
|---|---|
| Exact Gibbs/channel criterion | A nonidentity preserving local channel exists exactly when a non-scalar conserved observable exists on that subsystem. The state-level channel theorem is due to Lie and Ng. |
| Constructive connected-graph theorem | Weighted $`XX+ZZ`$ interactions with nonzero weights and distinct squared incident weights have no non-scalar conserved observable on any proper subset. A polynomial argument gives genericity. |
| Tight support requirement | Every nonzero physical update in an exact frustration-free Gibbs sampler must have full support. A global reset attains that support as an existence construction. |
| Optimal disturbance | A lower bound over all channels and a matching construction give the exact high-temperature exponent for every fixed finite system with a scalar local commutant. |
| High-temperature disturbance | A scalar boundary commutant forces linear disturbance per unit diamond displacement. A nonscalar commutant allows cubic disturbance for a tuned local operation. The constants depend on the local geometry and interaction scales. |
| Endpoint support law | A fixed $`m`$-spin endpoint of a weighted path has optimal normalized disturbance of order $`\beta^{2m-1}`$ with even one exterior spin. A local Gaussian dilation attains the order at fixed nonzero displacement. |
| Sharp endpoint disturbance | A cubic lower bound matches the compensated channel on the weighted five-spin path. It also bounds the correction required to make an endpoint-local generator exactly stationary. |
| Explicit Ising family | Every open transverse-field Ising chain with nonzero fields and couplings is rigid on proper intervals. The homogeneous four-spin chain is rigid on every proper subset. |

The state-level characterization is [established prior work](references/related-work.md). The [graph construction and genericity proof](science/hamiltonian-rigidity.md) supply the local-Hamiltonian result.

## Read the science

Start with the [question, model, and exact statements](science/model.md), then follow the [channel criterion](science/channel-criterion.md), [Hamiltonian proof](science/hamiltonian-rigidity.md), and [consequences for Gibbs dynamics](science/local-updates.md).

| To inspect | Read |
|---|---|
| Allowed Hamiltonians, channels, supports, and temperatures | [Model and results](science/model.md) |
| Why a preserving channel implies a conserved local observable | [Channel criterion](science/channel-criterion.md) |
| Boundary separation, Vandermonde inversion, and genericity | [Hamiltonian rigidity](science/hamiltonian-rigidity.md) |
| Exact support bound, global reset, cancellation, and approximate updates | [Local updates](science/local-updates.md) |
| Uniform high-temperature disturbance and the matched weighted path | [High-temperature bounds](science/high-temperature.md) |
| Ising proofs, classical heatbath updates, and symmetry exceptions | [Examples](science/examples.md) |
| Why cubic disturbance is optimal on the endpoint pair | [Conditional-moment converse](science/endpoint-converse.md) |
| How the sharp exponent grows with endpoint support | [Endpoint support law](science/endpoint-support-law.md) |
| Why a single exterior spin suffices and how to test other Hamiltonians | [Boundary propagation](science/boundary-propagation.md) |
| How to attain the optimal power for a general finite Hamiltonian | [Optimal disturbance](science/optimal-disturbance.md) |
| Established ingredients and comparisons with thermalization results | [Related work](references/related-work.md) and [bibliography](references/references.bib) |
| Exact finite checks and their interpretation | [Verification](verification/README.md) |

The [LLM reading guide](llms.txt) maps scientific questions to the authoritative files.

## Learn the argument

The educational route uses **John Watrous, *The Theory of Quantum Information* (2018)** as its single textbook anchor. The [Watrous bridge](learning/WATROUS_BRIDGE.md) points to the relevant sections, translates the notation, and works through examples connecting channel theory to exact Gibbs preservation and high-temperature disturbance. It identifies the additional research ingredients and the graph argument supplied by this project.

The [thirty-milestone map](learning/MILESTONES.md) organizes the route into 12 background and preliminaries milestones, followed by 18 narrative and innovation milestones. Each milestone states a central question, an understanding target, its dependencies, a conceptual connection, and source pointers. Begin with the bridge's [reading route](learning/WATROUS_BRIDGE.md#source-and-reading-route), then follow the map alongside the canonical science pages.

## Reproduce the finite checks

From the repository root:

~~~bash
python -m pip install -r verification/requirements.txt
python verification/verify.py
python verification/verify_high_temperature.py
python verification/verify_endpoint_support.py
python verification/verify_boundary.py
python verification/verify_optimal_disturbance.py
python verification/verify_local_certificate.py
~~~

The suite uses exact arithmetic for the Pauli commutant ranks, compensated jump, cubic conditional moments and leading endpoint-support covariance coefficients. Separate dense checks audit tensor ordering, the Wick conditional-moment identity, complete positivity and the resulting full-state trace disturbances for endpoint sizes one through three.

These calculations validate finite examples and the implementation. A separate exact series tests the generator on a five-spin tree. The arbitrary-graph theorem and its genericity follow from the written proof.

## Scope and interpretation

Every update in the obstruction must be physical in its own right and preserve the global Gibbs state exactly. For continuous time, each summand must itself be a Lindblad generator. Global stationarity alone does not imply these conditions.

The high-temperature bounds concern one local channel acting on the whole Gibbs state. In the linear case the lower bound is uniform in total system size at fixed bounded local scales and conditioned boundary gap. The general nonscalar-cut result gives a cubic upper bound. The general sharp power is for a fixed system. Only the separate Gaussian endpoint construction promises exact preservation of the interior marginal. The global reset establishes the spatial support bound and assumes the resources needed to prepare the target state.

The [four-spin Ising proof](science/examples.md#four-spin-ising-chain) also gives a precise mathematical comparison with an earlier numerical stabilization claim. The [related-work account](references/related-work.md) states the incompatibility and the limits of what can be inferred about that computation.

## One update for an interval of temperatures

For a fixed finite system of first full depth d, the least worst-case disturbance per unit displacement over inverse temperatures b through b+w is of order b^(2d+1)+w when 0 ≤ w ≤ b and b tends to zero.

[Proof and scope](science/temperature-band.md) · [Reproduce the calculation](verification/README.md#temperature-band)

## How fast does disturbance fall as the support grows?

At fixed sufficiently small positive inverse temperature on the open unit Ising chain of 2m spins, the least global trace disturbance per diamond displacement on the first m spins decays exponentially in m, excluding faster decay.

[Derivation and scope](science/growing-endpoints.md) · [Worked example](learning/WATROUS_BRIDGE.md#growing-endpoints) · [Finite check](verification/check_growing_endpoints.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
