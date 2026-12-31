# When the channel changes between experiments

[Overview](../README.md) · [Starting result](analysis.md) · [Finite check](../verification/check_changing_channels.py)

A schedule gives disjoint intervals of lengths bᵢ. The null is always depolarization. In each interval the alternative uses one fixed memoryless channel of Kraus rank at most r, with arbitrary unrelated choices in different intervals. The sequence is chosen before the experiment. Keep d ≥ 2 and 1 ≤ r ≤ d²/2. Allow adaptive calls and carry across all boundaries. Both errors must be at most one third.

Write H = sum bᵢ(bᵢ−1). Absolute constants c,C exist such that H ≤ c r² is insufficient and H ≥ C r² suffices. Thus with equal lengths b ≥ 2 the required number of calls is of order max(r,r²/b) when the last interval may be stopped early. Even infinitely many one-call intervals cannot give a uniform test.

## A weighted purity measurement

Ignore singleton intervals. Put hᵢ = bᵢ(bᵢ−1). Measure the [Choi swap average](results.md) separately within each remaining interval and sum the results with weights hᵢ. Reject the null above 3H/(4r). Conditional on the fixed channels these experiments are independent. Under the null the mean is H/d² and the variance is at most 2H by the exact variance formula.

Under the alternative the mean M = sum hᵢ Pᵢ is at least H/r, with Pᵢ the corresponding Choi purity. By the same formula the variance is at most

    4H + 4 sum (hᵢ Pᵢ)^(3/2) ≤ 4H + 4 M^(3/2).

Here √hᵢ ≤ bᵢ. The alternative gap is at least M/4. Both error bounds follow from Chebyshev when C is a sufficiently large absolute constant. Taking more samples from one interval need not estimate the same purity as samples from another.

## Why a coherent carry cannot join the intervals

Independently draw a Haar isometry with environment dimension r for each interval, once per interval. Averaging the tensor of channel Choi operators factors into its interval moments. The relative operator in the [causal tester proof](analysis.md) is the product of these operators on disjoint tensor factors. This statement does not factor the tester or the observed data.

If H ≤ c r² with c sufficiently small, every nonsingleton interval has length at most r/2. A singleton factor is exactly the identity, even at r = 1. Apply the log bound to the product. The null tester marginal on each interval still has the required final-output factorization for every local prefix, since one traces the earlier slots of the corresponding global marginal. Thus the same causal second-moment induction bounds the contribution by 2bᵢ(bᵢ+1)/r². This is at most 6hᵢ/r² on nonsingletons. The relative entropy of the final null verdict against the averaged alternative is at most 6H/r². Pinsker now rules out a gap of one third for small c. With only singleton factors the averaged experiment equals the null exactly.

The comparison with [restricted block readout](adaptive-purity.md) is operational. There the physical channel persists between blocks. Here the apparatus may keep all data, but the unknown channel need not persist.
