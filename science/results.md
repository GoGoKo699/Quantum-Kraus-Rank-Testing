# A collective swap test

A black box applies one fixed memoryless channel from dimension d to dimension d. Under the null it replaces every input by $`I/d`$. Otherwise its minimum Kraus rank is at most $`1\le r\le d^2/2`$. Use ordinary forward channel calls with arbitrary controls, reference systems and adaptive coherent processing, without access to a dilation. Require worst-case error at most one third for a hard call budget.

**Theorem.** The minimax number of calls is $`\Theta(r)`$ with absolute constants. The upper bound is parallel. The [converse](analysis.md) covers any ordinary causal tester.

## Preparing the statistic

On each of t uses prepare a maximally entangled pair of local dimension d and send one half through the channel. The resulting states are copies of its normalized Choi matrix ρ, which has rank equal to the minimum Kraus count by vectorizing the operators. Let $`P=\mathrm{Tr}\rho^2`$. The null value is $`d^{-2}`$ and the alternative has $`P\ge 1/r`$ by Cauchy–Schwarz on the nonzero eigenvalues.

Make one spectral measurement of

```math
U=\binom t2^{-1}\sum_{i\lt j} S_{ij},
```

where each swap exchanges both registers of two specimens. This is one observable even though individual summands need not commute. It is a permutation class sum, so measuring the Young diagram and returning its sum of contents divided by the pair count is equivalent. Reject the null above $`3/(4r)`$. This is a call count with unrestricted operations and storage for t pairs. It does not price compilation of the collective measurement.

## Why overlapping comparisons help

A swap has expectation P. Two disjoint swaps have product expectation $`P^2`$, and a product on three indices is a 3-cycle of expectation $`\mathrm{Tr}\rho^3`$. These follow by summing basis indices along each cycle. Counting coincident and intersecting ordered pairs gives

```math
\mathrm{Var}(U)=\frac{1-P^2}{\binom t2}+
\frac{6\binom t3}{\binom t2^2}(\mathrm{Tr}\rho^3-P^2)
\le \frac{4}{t^2}+\frac{4P^{3/2}}t .
```

Here the last inequality uses monotonicity of vector norms. Under the null the covariance term vanishes and the threshold gap is at least $`1/(4r)`$. Under the alternative the gap is at least P/4. By Chebyshev, $`t=\lceil512r\rceil`$ suffices for both. Comparing disjoint pairs separately would leave noise of order the inverse square root of the call count even when P is small.

[An adaptive lower bound](analysis.md) · [Sources](../references/README.md) · [Overview](../README.md)
