# One update for an interval of temperatures

[Overview](../README.md) · [Starting result](optimal-disturbance.md) · [Finite check](../verification/check_temperature_band.py)

## A calibration requirement

Use the finite Hamiltonian and proper region A of the [optimal disturbance theorem](optimal-disturbance.md). Assume that the first full cut algebra occurs at finite depth d. A controller knows H, b and w but has no observation of the actual temperature. It must apply **one** nonidentity channel on A at every inverse temperature in [b,b+w], with 0 ≤ w ≤ b. Minimize the maximum whole-state trace disturbance divided by this channel's diamond distance from identity.

As b decreases to zero the answer is Θ(b^(2d+1)+w), uniformly over those widths for fixed H and A. Both endpoints already suffice for the lower bound. For example, an endpoint pair of the weighted path with d = 1 needs uncertainty of order b³ or smaller to retain cubic suppression. An interval of fixed relative width restores linear disturbance.

## The upper estimate

Use the channel constructed for b. For its normalized difference L from identity, the diamond norm is one. The disturbance ratio anywhere in the interval exceeds its value at b by at most the trace distance in unhalved norm between the two Gibbs states. Differentiation gives ρ′ = −(H−Tr(Hρ)I)ρ, of trace norm at most twice the operator norm of H. Integration adds at most 2w times that norm. The update keeps the fixed displacement guaranteed by the construction.

## Why the two endpoints matter

The single-temperature lower bound at b supplies the first term. If the width bound failed, take positive widths and b tending to zero with normalized disturbances o(w) at both endpoints. Write L for the corresponding channel difference divided by its diamond norm. Pass to a subsequence converging to L₀ of norm one. At b the limiting equation gives L₀(I) = 0. Subtract the two equations and divide by w. Continuity of the Gibbs derivative at zero, **even for arbitrarily small w**, gives

```math
(L_0\otimes\mathrm{id})(H)=0.
```

Expand in an exterior basis with identity and traceless elements. This forces L₀ to kill the interior Hamiltonian and every cut coefficient separately, ignoring scalar offsets.

For each normalized difference L = (E−id)/r the exponential exp(tL) is a Poisson mixture of channel powers with mean t/r. Hence exp(tL₀) is completely positive and trace preserving for every t ≥ 0. It is unital by the first equation. It fixes the Hermitian interior and cut operators. For each such fixed X the Schwarz difference on X² is positive with zero trace, hence zero. The multiplicative domain therefore contains the algebra they generate. That algebra includes every iterated commutator in the depth test and so is full. The semigroup is identity at all times. Differentiation contradicts the unit norm of L₀.

Taking the larger of the two lower bounds gives the sum up to a constant. This is an optimum for a common local action. Separate optimization after measuring a thermometer would have a different information budget. The finite-volume derivative bound here gives no uniform claim for unbounded baths.
