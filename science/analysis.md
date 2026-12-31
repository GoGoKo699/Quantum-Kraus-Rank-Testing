# An adaptive lower bound

Use unnormalized Choi matrices J on input A and output B in a fixed basis. Draw one Haar isometry from d to $`d r`$, trace out dimension r and apply this same channel every time with a fresh environment. Every draw meets the rank promise.

## Tester normalization

A t-call experiment has positive tester effects $`T_z`$ such that outcome probabilities are $`\mathrm{Tr}(T_z J^{\otimes t})`$. Indeed, purify the controls and refine the final measurement. Each path amplitude is multilinear in the entries of t channel Kraus operators, so its squared modulus is a positive form on their vectorized tensor product. Summing Kraus and path labels yields the stated contraction. Pad early stops with ignored uses.

Under the null $`J=I/d`$, so $`T=d^{-t}\sum_z T_z`$ is a state. Its marginal on slots through j factors as a state on prior slots and $`A_j`$ times $`I_{B_j}/d`$. To see this, contract later slots with null channels and sum outcomes. Later trace-preserving operations disappear. On the last remaining slot summing the output basis contracts bra and ket output indices with the identity independently of the prepared input. Normalization gives the stated factor. Earlier outputs can still influence the current input.

## A relative Choi moment

Write $`X_j=\sum_{i\lt j}S^A_{ij}`$ and $`Y_j=\sum_{i\lt j}S^{AB}_{ij}`$. For $`t\le r/2`$ the alternative moment relative to the scalar null is

```math
L=d^t\mathbb E J^{\otimes t}
=\left[\prod_{j=1}^t(I+Y_j/r)\right]
 \left[\prod_{j=1}^t(I+X_j/(dr))\right]^{-1}.
```

The unitary [Weingarten formula](../references/README.md) on dimension dr pairs output indices by a permutation σ and inputs by τ. Tracing the environment gives one factor r per cycle. Writing c for the cycle count, the moment before multiplication by $`d^t`$ is the sum of

```math
r^{c(\sigma)}\mathrm{Wg}_{dr}(\sigma^{-1}\tau)
 P_B(\sigma)P_A(\tau)
```

over both permutations with consistent convention. The central Weingarten element is the convolution inverse of the element with coefficients $`(dr)^{c(\tau)}`$. Set $`\tau=\sigma\pi`$. The first sum becomes a weighted simultaneous permutation, the second the inverse input sum. The identity

```math
\sum_{\pi\in S_t}u^{c(\pi)}P(\pi)
=\prod_j\left(uI+\sum_{i\lt j} S_{ij}\right)
```

follows by adding j as a new cycle or inserting it after an earlier symbol. Pulling out scalar powers gives L. Each family of transposition sums commutes internally because each sum is a difference of central class sums at consecutive sizes. The two **whole** products commute because the input product is central under input permutations. Individual factors across families need not commute. All factors are strictly positive since their perturbation norms are below one half.

## A causal second moment

For the null expectation $`\langle F\rangle=\mathrm{Tr}(TF)`$, contracting the last output gives $`\langle Y_j\rangle=\langle X_j\rangle/d`$. For the square, define

```math
Z_i=\sum_{k\lt j,\ k\ne i} S_{ik}^{AB},\qquad
v_j=\langle Y_j^2\rangle
=j-1+\frac1d\sum_{i\lt j}\langle Z_i S_{ij}^A\rangle.
```

Off-diagonal products satisfy $`(ij)(kj)=(ik)(ij)`$, and tracing the final B with normalized identity leaves the factor 1/d. Set $`s=j-1`$. Counting the identity and both orientations of each triple gives

```math
\sum_{i=1}^s Z_i^2=3\sum_{p=1}^s Y_p^2-\binom s2 I.
```

Each triple appears for all three central vertices on the left and only for its largest vertex in the right-hand sum before tripling. The diagonal multiplicities are $`s(s-1)`$ and $`\binom s2`$ respectively. Cauchy–Schwarz in the state T yields

```math
v_j\le j+\frac1d\sqrt{3j\sum_{p\lt j}v_p}\le 4j.
```

The induction starts at zero. Substituting $`4p`$ gives a bound of $`j+\sqrt6 j^{3/2}/d`$, sufficient through $`j\le d^2`$.

## From operators to decisions

Let p and q be the null and averaged alternative verdict laws. For each nonzero effect the ratio q/p is the expectation of L in its normalized effect state. Scalar Jensen in the spectral basis gives

```math
D(p\|q)\le-\mathrm{Tr}(T\log L)
\le\sum_j \frac{v_j}{r^2}
\le\frac{2t(t+1)}{r^2}.
```

Split the log using the commuting products, then each family separately. Use $`\log(1+x)\le x`$ on input factors and $`-\log(1+y)\le-y+y^2`$ for $`|y|\le1/2`$ on joint factors. The linear terms cancel by causality. For $`1\le t\le r/10`$, Pinsker bounds total variation below one third, while the required verdicts differ by at least one third. At least one call is necessary for smaller r as well.

[Main theorem](results.md) · [Sources](../references/README.md) · [Overview](../README.md)

## When the channel changes between experiments

With known intervals of constant channel, the number of within-interval query pairs determines detectability up to constants. A stream of single uses is untestable, even with unlimited coherent memory. See the [derivation and assumptions](changing-channels.md).
