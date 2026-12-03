# Sharp cubic disturbance at the end of the chain

The [five-spin comparison](high-temperature.md#a-matched-five-spin-example) uses the same Hamiltonian for two updates supported on two sites. The interior update on sites 1 and 2 must disturb the Gibbs state at linear order in inverse temperature. On sites 0 and 1 at the end of the chain, a compensated jump gives cubic disturbance. Here we show that the cubic order is optimal over all local channels, including channels chosen separately at each temperature.

The [endpoint support law](endpoint-support-law.md) extends the order comparison to larger terminal intervals on weighted open paths. The direct spin calculation here also identifies explicit cubic observables and the correction needed for exact stationarity on the five-spin chain.

## Statement

Take the open five-spin chain with Hamiltonian

```math
H=\sum_{i=0}^{3}w_i(X_iX_{i+1}+Z_iZ_{i+1}),
\qquad (w_0,w_1,w_2,w_3)=(6,7,8,9)/5.
```

Let $`A=\{0,1\}`$, $`B=A^c`$, and $`\rho_\beta=e^{-\beta H}/\mathrm{Tr}(e^{-\beta H})`$. Use the same whole-state trace norm and channel diamond norm as in the [high-temperature bounds](high-temperature.md). There are constants $`c,C,\beta_0\gt0`$ such that for $`0\lt\beta\le\beta_0`$,

```math
c\beta^3
\ \le\ r_A(\beta)
:=\inf_{\substack{\mathcal E\,\mathrm{CPTP}\\\mathcal E\ne\mathrm{id}}}
\frac{\|[(\mathcal E-\mathrm{id})\otimes\mathrm{id}_B](\rho_\beta)\|_1}
     {\|\mathcal E-\mathrm{id}\|_\diamond}
\ \le\ C\beta^3 .
```

The lower bound uses correlations with sites 2 and 3. The cut directly exposes two Pauli operators on site 1 at first order. The two further conditional moments that expose site 0 appear at third order.

## Conditional moments

Write $`\rho_A=\mathrm{Tr}_B\rho_\beta`$ and $`D=\rho_A^{1/2}`$. For a Hermitian Pauli word $`F`$ on $`B`$, define the Hermitian operator

```math
S_F(\beta)=D^{-1}\mathrm{Tr}_B[(I_A\otimes F)\rho_\beta]D^{-1}.
```

The inverse exists, and $`\rho_A=I_A/4+O(\beta)`$ on this fixed chain. In identities on local operators, the first nonzero terms are

| Exterior test | Conditional moment |
| --- | --- |
| $`X_2`$ | $`-\beta w_1 X_1+O(\beta^2)`$ |
| $`Z_2`$ | $`-\beta w_1 Z_1+O(\beta^2)`$ |
| $`Y_2Z_3`$ | $`\beta^3 w_0w_1w_2 Z_0Y_1/3+O(\beta^4)`$ |
| $`Y_2X_3`$ | $`\beta^3 w_0w_1w_2 X_0Y_1/3+O(\beta^4)`$ |

To see the cubic coefficient for $`F=Y_2Z_3`$, use normalized partial trace on $`B`$ to project each power of $`H`$ onto the specified exterior word. Any factor on the 3–4 bond would require a second factor on that bond to cancel its action on site 4. The resulting product cannot supply the required word in degree three, since two distinct Pauli directions at site 2 are still needed. With only the first three bonds, site 3 requires an odd number of $`Z_2Z_3`$ factors and an even number of $`X_2X_3`$ factors. Three factors on the 2–3 bond would give the same Pauli direction at sites 2 and 3. Hence there is one $`Z_2Z_3`$ factor, and the $`Y_2`$ test requires one $`X_1X_2`$ factor.

The ordered quadratic contributions cancel since the two required factors anticommute. For the cubic coefficient the only additional factor giving a nonzero sum is $`Z_0Z_1`$. A third factor touching site 2 changes the exterior word, so only the 0–1 bond can contribute. The factor $`X_0X_1`$ commutes with both required factors and leaves the ordered cancellation intact. In the order $`(Z_0Z_1)(X_1X_2)(Z_2Z_3)`$ the product is $`Z_0Y_1Y_2Z_3`$. The first and second factors anticommute, as do the second and third, while the first and third commute. The six permutations therefore sum to minus twice this Pauli word. Multiplication by $`-\beta^3/6`$ gives the stated coefficient. Interchanging $`X`$ and $`Z`$ leaves the Hamiltonian invariant. Conjugation by the Hadamard on all sites implements that interchange and sends each $`Y`$ to $`-Y`$, giving the second cubic entry. The partition function and whitening by $`D`$ cancel the leading trace-normalization factor and only affect higher orders.

Divide each moment by its leading scalar, including its sign, to form the four Hermitian operators $`T_j(\beta)`$. Their limits are $`X_1,Z_1,Z_0Y_1,X_0Y_1`$. The first pair has commutant supported on site 0. The second pair requires that site-0 operator to commute with both $`Z_0`$ and $`X_0`$, which forces a scalar. The commutator sum at the limiting operators has squared gap 4 in Hilbert–Schmidt norm: each nonidentity Pauli word anticommutes with at least one limiting operator, and $`X_0`$ anticommutes with exactly one. By continuity, for small enough $`\beta`$ there is a fixed $`\gamma\gt0`$ such that

```math
\sum_j\|[T_j(\beta),Q]\|_2^2\ge\gamma\|Q\|_2^2
\qquad (\mathrm{Tr}Q=0).
```

## From the observations to the channel norm

Take any $`\mathcal E\ne\mathrm{id}`$ in the infimum and set $`L=(\mathcal E-\mathrm{id})/\|\mathcal E-\mathrm{id}\|_\diamond`$. The Poisson expansion of $`e^{tL}`$ expresses it as a mixture of powers of $`\mathcal E`$, so $`L`$ is a trace-annihilating GKSL generator. Set

```math
u=\|(L\otimes\mathrm{id}_B)(\rho_\beta)\|_1,
\qquad
\widetilde L(X)=D^{-1}L(DXD)D^{-1}.
```

The partial trace and the exterior tests have induced trace norm at most one by trace duality. Applying them to the disturbance gives $`\|\widetilde L(I)\|_1\le C_1u`$ and $`\|\widetilde L(T_j)\|_1\le C_2u/\beta^3`$ for all four operators and all sufficiently small $`\beta\le1`$. The constants use the bounded inverse of $`D`$ and the nonzero leading scalars in the table. Also

```math
\mathrm{Tr}[\rho_A\widetilde L(X)]=\mathrm{Tr}[L(DXD)]=0
```

for every $`X`$.

Write $`L(X)=GX+XG^\dagger+\sum_\alpha R_\alpha X R_\alpha^\dagger`$ in a traceless gauge for the jumps. The transformed formula has the same form with $`\widetilde G=D^{-1}GD`$ and traceless $`\widetilde R_\alpha=D^{-1}R_\alpha D`$. For any Hermitian $`T`$, expansion gives

```math
\widetilde L(T^2)-\widetilde L(T)T-T\widetilde L(T)
  +T\widetilde L(I)T
=\sum_\alpha[\widetilde R_\alpha,T][\widetilde R_\alpha,T]^\dagger .
```

The terms with $`\widetilde G`$ cancel. Take the trace with $`\rho_A`$ and use the zero weighted trace of $`\widetilde L(T^2)`$. Each remaining left-hand term is bounded by the observed norms of $`\widetilde L(I)`$ and $`\widetilde L(T_j)`$ when $`T=T_j`$, since $`\rho_A`$ and $`T_j`$ are bounded. The right-hand side is at least $`\lambda_{\min}(\rho_A)\sum_\alpha\|[\widetilde R_\alpha,T_j]\|_2^2`$. Summing over $`j`$ and applying the commutator gap therefore gives

```math
N_R:=\sum_\alpha\|\widetilde R_\alpha\|_2^2
\le C_3 u/\beta^3.
```

Let $`M=\widetilde L(I)`$ and write $`\widetilde G=S/2-iK`$ with Hermitian $`S,K`$. Then $`S=M-\sum_\alpha\widetilde R_\alpha\widetilde R_\alpha^\dagger`$. The diamond norm of $`\widetilde L+i[K,\,\cdot\,]`$ is at most $`\|M\|_\infty+2N_R`$, by the norm bound for left and right multiplication and the sum over jumps. The trace norms of the four test operators are uniformly bounded. Evaluating this difference at each $`T_j`$ bounds $`\|[K,T_j]\|_2`$ by a constant times $`u/\beta^3`$. The same gap, applied after subtracting the scalar part of $`K`$, bounds its traceless part in Hilbert–Schmidt norm. Thus $`\|\widetilde L\|_\diamond\le C_4 u/\beta^3`$. Multiplication by $`D`$ and its inverse in the transformation costs only bounded factors in diamond norm, so

```math
1=\|L\|_\diamond\le C_5u/\beta^3.
```

This proves the lower bound with no restriction on how the channel depends on $`\beta`$. The [compensated jump](high-temperature.md#a-compensated-channel-with-cubic-disturbance) gives the fixed-displacement upper bound on this same support because the cut acts trivially on site 0.

## Minimum correction for exact stationarity

The argument after normalization also applies directly to every nonzero local GKSL generator $`\mathcal L_A`$. If a generator on the whole path has the form $`\mathcal L_A\otimes\mathrm{id}_B+\mathcal K`$ and annihilates $`\rho_\beta`$, then

```math
\|\mathcal K\|_\diamond
\ge\|\mathcal K(\rho_\beta)\|_1
=\|(\mathcal L_A\otimes\mathrm{id}_B)(\rho_\beta)\|_1
\ge c\beta^3\|\mathcal L_A\|_\diamond .
```

The same argument with the interior support instead gives the linear lower bound by the [scalar cut theorem](high-temperature.md#linear-lower-bound-for-all-local-channels). These bounds concern the entire correction to one supported generator. A decomposition into individual outside terms, a bound on a sampler’s mixing time, or a cubic law for arbitrary nonscalar cuts would require further information.

[Exact coefficient and gap checks](../verification/README.md#high-temperature-witness) · [Comparison with prior work](../references/related-work.md#high-temperature-disturbance-of-one-update)
