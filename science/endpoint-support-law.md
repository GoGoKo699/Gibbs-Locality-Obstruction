# Sharp disturbance law for endpoint supports

Consider a fixed open chain of $`N\gt m\ge1`$ spins with nonzero real weights,

```math
H=\sum_{j=1}^{N-1}w_j(X_jX_{j+1}+Z_jZ_{j+1}),
\qquad \rho_\beta=\frac{e^{-\beta H}}{\mathrm{Tr} e^{-\beta H}}.
```

Let $`A`$ consist of the first or last $`m`$ sites, and use the full-state trace norm and the local channel diamond norm. The smallest disturbance per unit displacement is

```math
r_A(\beta)=\inf_{\substack{\mathcal E\ \mathrm{CPTP}\\\mathcal E\ne\mathrm{id}}}
\frac{\|[(\mathcal E-\mathrm{id})\otimes\mathrm{id}_{A^c}](\rho_\beta)\|_1}
     {\|\mathcal E-\mathrm{id}\|_\diamond}
=\Theta(\beta^{2m-1})
\qquad (\beta\downarrow0).
```

The constants and the temperature window are for the fixed chain and support. The lower bound allows arbitrary local channels, including channels tuned to temperature. A local number-preserving Gaussian dilation attains the upper bound with diamond displacement bounded below by $`1-e^{-2}`$. The cases $`m=1,2,3`$ give linear, cubic, and fifth-order disturbance. The [five-spin calculation](endpoint-converse.md) gives a direct spin proof for its specified pair.

The [boundary propagation proof](boundary-propagation.md) establishes the lower bound even when a single spin remains outside. The covariance calculation below has two uses. It supplies an alternative lower bound if $`N\ge 2m`$ and the modes for an attaining channel for every $`N\gt m`$.

## Correlations across the cut

A product of on-site rotations maps $`XX+ZZ`$ to $`XX+YY`$, preserving both norms and the support. On an open path the Jordan–Wigner transformation gives a number-preserving quadratic Hamiltonian with one-particle matrix $`h`$, where $`h_{j,j+1}=h_{j+1,j}=2w_j`$ and $`h_{jj}=0`$. The Gibbs occupation covariance is $`C=(I+e^{\beta h})^{-1}`$. Write $`M=C_{A,A^c}`$ and index rows and columns by distances $`i,j`$ from their respective sites at the cut, starting at zero.

Let $`t_\ell`$ be the coefficient of $`z^{2\ell}`$ in $`\tanh(z)/z`$. If $`i+j`$ is odd, $`M_{ij}=0`$ by the bipartite parity of $`h`$. Otherwise the shortest walk connecting the sites has length $`i+j+1`$, and there is exactly one such walk. Let $`\alpha_i`$ and $`\zeta_j`$ be the products of within-side weights on the two legs, with empty products equal to one, and let $`w_*`$ be the cut weight. Then

```math
M_{ij}=-\tfrac12 w_*\alpha_i\zeta_j\,
\beta^{i+j+1}\big(t_{(i+j)/2}+O(\beta^2)\big).
```

This follows by expanding $`C=\tfrac12[I-\tanh(\beta h/2)]`$. Put $`r=\min(m,N-m)`$. Factor the square submatrix of the nearest $`r`$ rows and $`r`$ columns into overall $`-\beta w_*/2`$, row factors $`\alpha_i\beta^i`$, column factors $`\zeta_j\beta^j`$ and a matrix tending to the parity-block matrix $`T`$ with entries $`t_{(i+j)/2}`$ on equal parities. Each leading principal minor of $`T`$ is nonzero. Taking the logarithmic derivative of the product for $`\cosh z`$, dividing by $`z`$ and expanding around zero gives the coefficients below. [Product identity](https://dlmf.nist.gov/4.36.E2)

```math
(-1)^\ell t_\ell=\sum_{k=0}^{\infty}\mu_k x_k^\ell,
\qquad
\mu_k=\frac{8}{\pi^2(2k+1)^2},\quad
x_k=\frac{4}{\pi^2(2k+1)^2}.
```

The even-index and odd-index blocks become, after row and column sign changes and an overall sign for the odd block, positive definite moment matrices for $`\mu_k`$ and $`x_k\mu_k`$. A nonzero polynomial cannot vanish at all the distinct $`x_k`$. Thus the scaled matrices and each of their leading principal blocks have bounded inverses for small $`\beta`$. Restoring the row and column factors gives an inverse of norm $`O(\beta^{-(2r-1)})`$ for this square submatrix. In fact the last diagonal entry of that inverse is of this order, since the corresponding diagonal entry of $`T^{-1}`$ is nonzero.

## Lower bound for arbitrary local channels

This alternative proof assumes $`N\ge 2m`$, so $`r=m`$. For a shorter exterior use the [commutator argument](boundary-propagation.md#propagation-on-the-path). Use the Jordan–Wigner ordering with $`A`$ first in this argument. Let $`a_u`$ be its $`2m`$ Majorana operators and $`P_A`$ its fermion parity. For a local exterior Majorana $`f_v`$, the global Majorana is $`b_v=P_A\otimes f_v`$. Write $`c_{uv}=\mathrm{Tr}(\rho_\beta a_u b_v)`$. Majorana cross correlations are purely imaginary. In the number-preserving, real hopping model, their matrix, up to fixed signs and a reordering of the two real components at each site, is $`2i`$ times two copies of the occupation cross covariance. Choosing the two exterior Majoranas for each of the nearest $`m`$ sites therefore gives an invertible cross matrix with inverse norm $`O(\beta^{-(2m-1)})`$.

Let $`\rho_A=\mathrm{Tr}_{A^c}\rho_\beta`$ and $`D=\rho_A^{1/2}`$. Wick expansion gives the ordinary tensor-product partial trace identity

```math
\mathrm{Tr}_{A^c}\big[(I\otimes f_v)\rho_\beta\big]
=\tfrac12 P_A\sum_u c_{uv}\{a_u,\rho_A\}.
```

To see the identity, multiply the left side by $`P_A`$ on the left and test against a Majorana monomial $`a_{i_1}\cdots a_{i_k}`$. For even $`k`$ both traces vanish by parity. For odd $`k`$, pairing the last operator $`b_v`$ with $`a_{i_j}`$ gives the sign $`(-1)^{j-1}`$ multiplying the expectation of the monomial with $`a_{i_j}`$ removed. The same sign comes from the anticommutator with the tested monomial on the right. Clifford monomials form a basis, so these tests establish the operator identity.

Whitening the partial trace by $`D^{-1}`$ on both sides gives

```math
S_v=\tfrac12 P_A\sum_u c_{uv}
            (D^{-1}a_u D+D a_uD^{-1}).
```

The marginal is Gaussian and commutes with parity. Diagonalizing its quadratic modular Hamiltonian, each Majorana pair in a local mode of modular energy $`\epsilon`$ has its sum of conjugations multiplied by $`2\cosh(\epsilon/2)`$. Thus the parenthesis defines a common invertible real linear transform of the local Majoranas, bounded together with its inverse as $`\beta`$ tends to zero. Inverting it and the cross matrix expresses every $`K_u=iP_A a_u`$ as a real linear combination of the $`S_v`$ with coefficients $`O(\beta^{-(2m-1)})`$. The $`K_u`$ themselves satisfy the Clifford relations. Their monomials span the local matrix algebra, and every nonidentity monomial anticommutes with at least one generator. Therefore, for traceless $`Q`$,

```math
\sum_u\|[K_u,Q]\|_2^2\ge 4\|Q\|_2^2.
```

For any channel in the infimum, normalize $`L=(\mathcal E-\mathrm{id})/\|\mathcal E-\mathrm{id}\|_\diamond`$ and put $`u=\|(L\otimes\mathrm{id})(\rho_\beta)\|_1`$. The normalized difference generates a completely positive semigroup by the Poisson mixture of powers of $`\mathcal E`$. The transformed map $`\widetilde L(F)=D^{-1}L(DFD)D^{-1}`$ has zero trace against $`\rho_A`$. Testing the difference on the marginal and on the selected exterior Majoranas gives

```math
\|\widetilde L(I)\|_1=O(u),\qquad
\|\widetilde L(K_j)\|_1=O(\beta^{-(2m-1)}u).
```

All exterior observables have norm one, and both $`D`$ and $`D^{-1}`$ are bounded. The [weighted commutator estimate](endpoint-converse.md#from-the-observations-to-the-channel-norm) applies with these $`K_j`$ in place of the four pair tests. The weighted carré-du-champ identity first bounds the sum of the squared norms of the transformed traceless jumps by $`O(\beta^{-(2m-1)}u)`$. Then the same commutator gap bounds the Hamiltonian part after subtracting a scalar, giving $`\|L\|_\diamond=O(\beta^{-(2m-1)}u)`$. Since $`\|L\|_\diamond=1`$, this proves the claimed lower bound.

## Local channel attaining the order

Orthogonalize the nearest $`r`$ columns of $`M`$ in increasing exterior distance. If $`r\lt m`$, append the standard support vectors $`e_r,\ldots,e_{m-1}`$ to this list before orthogonalization. These extra vectors complete a basis without introducing any fictitious exterior spins. Let $`u_i`$ be the resulting real orthonormal support modes and $`U`$ the orthogonal matrix of these column vectors. For $`s\le r`$, the span of the first $`s`$ exterior columns is a graph over the first $`s`$ support coordinates, since the leading $`s`$ by $`s`$ block of the scaled cross covariance is invertible. Restoring its row factors gives entries $`O(\beta^{k-\ell})`$ at graph row $`k\ge s`$ and input coordinate $`\ell\lt s`$. For $`s\gt r`$, first set the nearest $`r`$ coordinates by the same graph. The appended coordinate vectors adjust entries $`r,\ldots,s-1`$ freely and leave entries $`k\ge s`$ unchanged. The larger graph therefore retains the estimate with zero coefficients on the new coordinates. Membership of $`u_i`$ in the first $`i+1`$ column span gives $`(u_i)_k=O(\beta^{k-i})`$ for $`k>i`$. Orthogonality to the first $`i`$ column span, tested against each of its graph basis vectors, gives $`(u_i)_k=O(\beta^{i-k})`$ for $`k\lt i`$. Each mode also has a definite cut parity.

Set $`Q=U^\mathsf{T}C_{A,A}U`$ and $`V=U^\mathsf{T} M`$. By parity $`Q_{ii}=1/2`$. For $`i\ne j`$, the shortest-walk bound within $`A`$ and localization of both modes imply $`Q_{ij}=O(\beta^{|i-j|})`$. The cross row $`V_{ij}`$ vanishes for $`j\lt i`$ by orthogonality. For $`j\ge i`$, multiplying each site amplitude by the corresponding cross entry gives $`V_{ij}=O(\beta^{i+j+1})`$, including columns beyond the nearest $`m`$. When $`r\lt m`$, every row $`i\ge r`$ vanishes because all exterior columns appeared before the appended vectors. Hence row $`i`$ is $`O(\beta^{2i+1})`$.

For a fixed sufficiently large $`\kappa`$, choose $`p_i=(\kappa\beta^2)^{m-1-i}`$ and let $`P=\mathrm{diag}(p_i)`$. Consider the attenuation $`X_t=e^{-tP}`$ with added occupation covariance $`Y_t=Q-X_t Q X_t`$. Complete positivity follows from

```math
PQ+QP\succeq0,\qquad P(I-Q)+(I-Q)P\succeq0.
```

After congruence by $`P^{-1/2}`$, both matrices have diagonal one. For $`d=|i-j|>0`$, each off-diagonal magnitude is at most a constant times $`\kappa^{-d/2}+\kappa^{d/2}\beta^{2d}`$. Choose $`\kappa`$ first, then take $`\beta`$ small enough that every row is strictly diagonally dominant. Integrating the inequalities with $`X_t`$ gives $`0\preceq Y_t\preceq I-X_t^2`$.

For an explicit dilation at $`t=1`$, let $`X=X_1`$, $`W=(I-X^2)^{1/2}`$ and choose an auxiliary Gaussian state of occupation covariance $`W^{-1}Y_1 W^{-1}`$, which lies between zero and the identity. The orthogonal one-particle matrix with block rows $`(X,W)`$ and $`(-W,X)`$ implements passive mixing of the system and auxiliary support modes. Place the exterior first in the Jordan–Wigner order and append the auxiliaries after $`A`$. The two parity strings from exterior sites cancel in every bilinear generating the dilation, so the unitary acts on the spin support and auxiliary system only. The new whole-state covariance is Gaussian, with both marginal blocks unchanged and with cross block $`XV`$ in the chosen basis.

Row $`i`$ of the change has order

```math
O\big(p_i\beta^{2i+1}\big)=O(\beta^{2m-1}).
```

At fixed $`N`$, Wick's formula expresses each coefficient in the full Majorana operator expansion of the state as a polynomial in its covariance. On the compact domain of valid covariances these polynomials have bounded derivatives, which makes the trace disturbance $`O(\beta^{2m-1})`$. The deepest mode has $`p_{m-1}=1`$. On input with that mode occupied, its occupation decreases from one to $`(1+e^{-2})/2`$, witnessed by its norm-one parity observable. The diamond displacement is at least $`1-e^{-2}`$. This completes the upper bound.

The argument uses the quadratic hopping structure and a fixed terminal interval with at least one exterior spin. The construction gives no volume-uniform constant and makes no claim about interacting perturbations or the steady state of an aggregate sampler.

[Finite checks](../verification/README.md#endpoint-support-scaling) · [Related work](../references/related-work.md#endpoint-support-scaling)
