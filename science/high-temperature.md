# How the boundary fixes the high-temperature disturbance scale

Consider the [two-body qubit Hamiltonian](model.md) on a finite graph and a nonempty proper update support $`A`$. Write $`B=A^c`$ and group the cut interactions by their distinct single-site Pauli operators $`P_j`$ on $`B`$:

```math
H=H_A\otimes I+I\otimes H_B+\sum_{j=1}^m S_j\otimes P_j.
```

Define the best whole-state disturbance per unit channel displacement by

```math
r_A(\beta)=\inf_{\mathcal E\,\mathrm{CPTP},\,\mathcal E\ne\mathrm{id}}
\frac{\|[(\mathcal E-\mathrm{id})\otimes\mathrm{id}](\rho_\beta)\|_1}
     {\|\mathcal E-\mathrm{id}\|_\diamond}.
```

The infimum includes channels that depend on the temperature. Let $`J_A=\|H_A\|_\infty+\sum_j\|S_j\|_\infty`$. Let $`W=A\cup N(A)`$ and let $`J_W`$ be the sum of the operator norms of all interaction terms meeting $`W`$, including one-site terms.

| Boundary operators on the update support | High-temperature conclusion |
|---|---|
| The common commutant of the $`S_j`$ is scalar. | $`r_A(\beta)=\Theta(\beta)`$ as $`\beta\downarrow0`$. Every local channel pays a linear disturbance relative to its diamond displacement. |
| The common commutant contains a nonscalar operator. | $`r_A(\beta)=O(\beta^3)`$. A temperature-tuned channel attains this upper bound while staying a fixed positive diamond distance from identity. |

The constants are uniform in the total number of sites for bounded update size, degree, and local interaction strength, with a positive lower bound on the cut commutator gap in the first case. The cubic result gives an achievable rate of decay. The [endpoint converse](endpoint-converse.md) makes it optimal on the weighted five-spin path below. Its exponent can depend on the support and interactions. Both cases can occur on the same Hamiltonian even when its finite-temperature Gibbs states have [exact rigidity](hamiltonian-rigidity.md) on every proper support.

## A local expansion with a volume-independent remainder

Write $`H=H_0+h`$ and $`\sigma_0=e^{-\beta H_0}/\mathrm{Tr}(e^{-\beta H_0})`$. The coefficient of $`\beta^k`$ in the ordered expansion of the numerator $`N=e^{-\beta(H_0+h)}/\mathrm{Tr}(e^{-\beta H_0})`$, with $`\sigma_0`$ evaluated at the current $`\beta`$, is

```math
N_k=(-1)^k\!\int_{\substack{t_i\ge0\\\sum_{i=0}^k t_i=1}}
\sigma_0^{t_0}h\,\sigma_0^{t_1}\cdots h\,\sigma_0^{t_k}\,dt.
```

Schatten Hölder gives $`\|\sigma_0^{t_i}\|_{1/t_i}=1`$ and bounds the integrand by $`\|h\|_\infty^k`$ in trace norm. The simplex has volume $`1/k!`$. Setting $`x=\beta\|h\|_\infty`$ gives a remainder after order $`k`$ of at most $`e^x x^{k+1}/(k+1)!`$. The partition ratio $`z=\mathrm{Tr}N`$ lies in $`[e^{-x},e^x]`$ by the eigenvalue perturbation bound. For $`x\le1`$ this yields

```math
\|\rho_\beta-\sigma_0\|_1\le 2e^2 x,
\quad
\|\rho_\beta-\sigma_0-\beta(N_1-\mathrm{Tr}(N_1)\sigma_0)\|_1
\le 3e^2x^2 .
```

For the second bound, the contribution of the unnormalized remainder and its trace is at most $`e^2x^2`$ after division by $`z`$. The change from $`1/z`$ to $`1`$ on the trace-subtracted first-order coefficient costs at most $`2e^2x^2`$. Both estimates depend on the local perturbation, while the external equilibrium state is kept exactly.

## Linear lower bound for all local channels

Use $`H_0=I_W\otimes H_{V\setminus W}`$ and retain the reduced Gibbs state on $`W`$. To first order in the normalized expansion, the interactions across the boundary of $`W`$ induce one-site fields on $`W\setminus A`$ only. In each such term the partial trace evaluates the exterior Pauli in the unperturbed exterior Gibbs state. This follows by cyclicity inside that partial trace.

Let $`d_A=\dim\mathcal H_A`$ and center each exterior Pauli by its true mean $`\mu_j=\mathrm{Tr}(\rho_\beta P_j)`$. Define the operator on $`A`$ associated with that centered moment by

```math
M_j=\mathrm{Tr}_{W\setminus A}
  [(I_A\otimes(P_j-\mu_j I))(\rho_\beta)_W].
```

The exterior fields on $`W\setminus A`$ cancel at first order. Distinct Pauli words are orthogonal in normalized trace, so the remaining linear term is $`-\beta S_j/d_A`$. For $`\beta J_W\le1`$ the error has trace norm at most $`C_\star(\beta J_W)^2`$ with $`C_\star=6e^2+4e^4`$. The first contribution is the normalized first-order remainder under the two partial-trace functionals. The second bounds $`|\mu_j|\|(\rho_\beta)_A-I/d_A\|_1`$ using the local expansion. In both cases the norm of an exterior operator test bounds the induced trace norm of the corresponding partial-trace map by trace duality.

Given a nonidentity local channel, set $`L=(\mathcal E-\mathrm{id})/\|\mathcal E-\mathrm{id}\|_\diamond`$ and $`u=\|(L\otimes\mathrm{id})(\rho_\beta)\|_1`$. The map $`L`$ generates a CPTP semigroup, since the exponential is a Poisson mixture of powers of $`\mathcal E`$. In particular it has a GKSL form. Conversely, the difference quotient of a CPTP semigroup converges to its generator in diamond norm. These observations also identify $`r_A(\beta)`$ with the infimum over unit-diamond GKSL generators. When the finite-temperature Gibbs state is exactly rigid, that infimum is positive by compactness of the unit set of generators, which is closed by the CPTP exponential criterion.

A partial trace and the centered tests bound $`\|L((\rho_\beta)_A)\|_1\le u`$ and $`\|L(M_j)\|_1\le2u`$. Therefore,

```math
\|L(I)\|_1\le d_A(u+2e^2\beta J_W),
\qquad
\|L(S_j)\|_1\le d_A(2u/\beta+C_\star\beta J_W^2).
```

To relate these observable constraints to the whole channel, use the gap

```math
\gamma=\min_{\mathrm{Tr}X=0,\,\|X\|_2=1}\sum_j\|[S_j,X]\|_2^2 .
```

It is positive precisely when the common commutant is scalar. Here $`\|\cdot\|_2`$ is the Hilbert–Schmidt norm. In a traceless gauge for the GKSL jumps $`R_\alpha`$ and the Hermitian coherent generator $`K`$, the Schrödinger-picture identity for Hermitian $`S`$ is

```math
L(S^2)-L(S)S-SL(S)+SL(I)S
=\sum_\alpha[R_\alpha,S][R_\alpha,S]^\dagger.
```

Taking traces uses trace annihilation of $`L`$ and yields, for $`N_R=\sum_\alpha\|R_\alpha\|_2^2`$,

```math
N_R\le\gamma^{-1}\left(
 2\sum_j\|S_j\|_\infty\|L(S_j)\|_1
 +\|L(I)\|_1\sum_j\|S_j\|_\infty^2\right).
```

The dissipative part has diamond and induced Hilbert–Schmidt norms at most $`2N_R`$. Apply the gap to the commutators of $`K`$, and bound their norms using $`L(S_j)`$ and the dissipative contribution. This gives

```math
\|K\|_\infty\le\|K\|_2
\le\gamma^{-1/2}\left(
\sum_j\|L(S_j)\|_1+2 N_R\sqrt{\sum_j\|S_j\|_2^2}
\right).
```

For explicit constants set $`g=2+4\sqrt{\sum_j\|S_j\|_2^2/\gamma}`$, $`a_0=g\sum_j\|S_j\|_\infty^2/\gamma`$ and $`a_1=2m/\sqrt\gamma+2g\sum_j\|S_j\|_\infty/\gamma`$. The last two bounds and $`\|L\|_\diamond\le 2\|K\|_\infty+2N_R`$ give $`1\le a_0\|L(I)\|_1+a_1\max_j\|L(S_j)\|_1`$. Choose $`\beta_0>0`$ satisfying $`\beta_0 J_W\le1`$ and

```math
\beta_0 d_A(2e^2a_0 J_W+C_\star a_1 J_W^2)\le\tfrac12 .
```

Then $`u\ge\beta/[2d_A(a_0\beta_0+2a_1)]`$ for $`0<\beta\le\beta_0`$. The lower bound covers nonunital channels as well. To match the order, choose a fixed nonidentity unital operation and use $`H_0=I_A\otimes H_B`$. The operation fixes $`\sigma_0=I_A/d_A\otimes\sigma_B`$, so the perturbation estimate gives normalized disturbance at most $`2e^2\beta J_A`$ for $`\beta J_A\le1`$.

## A compensated channel with cubic disturbance

If the commutant is nonscalar, it contains a nontrivial orthogonal projector $`P`$. Set $`V=2P-I`$ and $`D=[V,H_A]/4`$. A local single-jump dissipator with jump $`V+\beta D`$ defines a physical GKSL generator $`L_\beta=L_0+\beta L_1+\beta^2L_2`$. The correction $`D`$ is anti-Hermitian. Direct expansion using $`V^2=I`$ gives

```math
L_0(I)=L_2(I)=0,\quad L_1(I)=L_0(H_A),\quad
L_1(H_A)=\tfrac12 L_0(H_A^2),\quad
L_1(S_j)=\tfrac12 L_0(\{H_A,S_j\}).
```

The last identity follows by substituting $`H_A+sS_j`$ into the identity for $`L_1(H_A)`$ and comparing the coefficient of $`s`$. The jump correction is unchanged because $`[V,S_j]=0`$. The same commutation gives $`L_0(S_j)=L_0(S_jS_k)=0`$.

Use the ordered Gibbs expansion with $`H_0=I_A\otimes H_B`$. The terms at order zero vanish. The terms at order one cancel exactly, including the cut contributions annihilated by $`L_0`$. At order two the pure $`H_A`$ terms cancel and $`L_0`$ annihilates the double-cut terms. In the remaining mixed terms, the external factor has the form $`F_j(t)=\sigma_B^{1-t}P_j\sigma_B^t`$. Differentiation and Schatten Hölder give

```math
\|F_j(t)-F_j(0)\|_1\le\beta\|[H_B,P_j]\|_\infty .
```

Only terms touching the site of $`P_j`$ contribute to this commutator. Replacing $`F_j(t)`$ by $`F_j(0)`$ in the quadratic coefficients therefore costs order $`\beta^3`$ uniformly in volume. The frozen mixed terms cancel by the identity for $`L_1(S_j)`$. To see the dependencies explicitly, let $`c_i=\|L_i\|_\diamond`$, $`x=\beta J_A`$, and $`M=\sum_j\|S_j\|_\infty\|[H_B,P_j]\|_\infty`$. The resulting generator disturbance satisfies

```math
\frac{\|(L_\beta\otimes\mathrm{id})(\rho_\beta)\|_1}{\beta^3}
\le e^x(B_1+B_2).
```

Here the two contributions are

```math
\begin{aligned}
B_1&=(c_1+c_0\|H_A\|_\infty)M,\\
B_2&=(c_1+\beta c_2)J_A^2/2+c_2 J_A\\
&\quad +(c_0+\beta c_1+\beta^2 c_2)e^x J_A^3/6.
\end{aligned}
```

At fixed $`t>0`$, apply the local channel $`E_\beta=e^{tL_\beta}`$ to the Gibbs state. Integration and trace-norm contractivity bound the channel disturbance by $`t\|(L_\beta\otimes\mathrm{id})(\rho_\beta)\|_1`$. A balanced superposition from the two eigenspaces of $`V`$ witnesses $`\|E_0-\mathrm{id}\|_\diamond\ge 1-e^{-2t}`$. The semigroup difference formula bounds $`\|E_\beta-E_0\|_\diamond\le t(\beta c_1+\beta^2c_2)`$. This keeps the displacement bounded away from zero at sufficiently small $`\beta`$. Mixing the channel with the identity reduces its displacement and disturbance by the same factor.

## A matched five-spin example

On sites 0 through 4 use $`H=\sum_{i=0}^3 w_i(X_iX_{i+1}+Z_iZ_{i+1})`$ with $`w=(6,7,8,9)/5`$. The [weighted-path theorem](hamiltonian-rigidity.md) gives exact rigidity on every proper support.

For $`A=\{1,2\}`$, the cut supplies $`X`$ and $`Z`$ on each support site independently. The gap is $`4\min(w_0^2,w_2^2)=144/25`$, so all nontrivial updates have at least linear normalized disturbance. For the equal-size support $`A=\{0,1\}`$, the cut acts only on site 1. Choose $`V=X_0`$. It commutes with the cut coefficients and its commutator with $`H_A`$ is nonzero. On this support $`Z_0Z_1`$ detects a nonzero cubic generator coefficient, $`-232/125`$. The corresponding fixed-time channel coefficient is $`-116(1-e^{-2t})/125`$ since $`Z_0Z_1`$ is odd under $`V`$ and the generator's quadratic and lower terms vanish on the Gibbs state. The [exact verifier](../verification/verify_high_temperature.py) checks the two boundary gaps and the Taylor coefficients with rational arithmetic.

The [conditional-moment converse](endpoint-converse.md) proves that no local channel on the end support can improve the cubic order per unit diamond displacement. The linear and cubic orders are therefore both sharp on this weighted path. The comparison is between single updates of charged diamond displacement and concerns disturbance of the full Gibbs state. An aggregate Gibbs sampler requires a separate analysis of which terms it combines, their conservation or cancellation properties, and its convergence.
