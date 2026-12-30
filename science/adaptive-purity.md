# Learning a measurement for the Kraus rank test

Consider a fixed memoryless channel Φ from dimension d to d, with d ≥ 2. The null replaces every input by I/d. The alternative has Kraus rank at most d. At most k parallel invocations may be measured together, with only classical data retained between experiments.

**Result.** For 1 ≤ k ≤ d, worst-case error at most one third requires at most O(d^(3/2) / k^(1/4)) calls. Thus k = ⌊√d⌋ permits **O(d^(11/8))** calls. This upper bound uses product inputs and just one change of measurement based on previous outcomes per trial. The optimal exponent is open.

Averaging the [Choi swap statistic](https://github.com/GoGoKo699/Quantum-Kraus-Rank-Testing/blob/8c37471c03db26c6321604cb59c193d93a40e875/science/results.md) over independent blocks gives O(d²/k) calls for k ≤ d. Indeed the null Choi purity is 1/d² and alternative purity P ≥ 1/d. Per block with k ≥ 2 the variance is at most 4/k² + 4P^(3/2)/k. At k = ⌊√d⌋ that guarantee costs order d^(3/2). The improvement comes from measuring fresh outputs in a basis learned from earlier coherent blocks. We use the [tomography covariance estimate](https://github.com/GoGoKo699/Coherent-Block-Process-Tomography/blob/e7a7c2ce6d1ec8e87713b142119cd0acdd578510/science/upper-bound.md) on outputs of a *single random pure input*, reducing the state dimension from d² to d.

## Random inputs expose every small environment

Draw a Haar unit vector x and fix it throughout a trial. Put ρ = Φ(|x⟩⟨x|), p = Tr ρ². For an isometric dilation with complementary channel Ψ of dimension at most d, the two-copy Haar identity and the swap formula give

    E p = [Tr Φ(I)² + Tr Ψ(I)²] / [d(d+1)] ≥ 2/(d+1).

Indeed the identity term in the input moment contracts with output swap to give the first trace. The input swap passes through the two isometries as simultaneous output and environment swaps, leaving just the environment swap in the second term. Both images of I have trace d and rank at most d.

This mean cannot be confined to an asymptotically negligible set of inputs. For any matrix A and f = ⟨x|A|x⟩, write c = |Tr A|² + Tr A†A. Then

    E |f|² = c/[d(d+1)]
    E |f|⁴ ≤ 24 c²/[d(d+1)(d+2)(d+3)] ≤ 24 (E |f|²)².

For the fourth moment, contract A, A†, A, A† with the 24 permutation terms in the Haar moment. A one-cycle contributes at most √c. A longer cycle of length j contributes at most c^(j/2) by Schatten Hölder. Every matrix entry of ρ is such a quadratic form. Summing Cauchy–Schwarz over pairs of entries gives E p² ≤ 24 (E p)². Since 7/(6d) ≤ (7/8) E p for d ≥ 2, Paley–Zygmund gives

> Pr[p ≥ 7/(6d)] ≥ 1/1536.

Under the null every input gives p = 1/d. All statements about random inputs are conditional on one fixed channel.

## Estimate a direction, then measure it

Use N calls per stage, rounding up to a multiple of k. In stage one, prepare N copies of ρ and process disjoint k-copy blocks by the debiased Keyl measurement. Keep only the classical average X of the resulting Hermitian estimates. In stage two, on each of N new copies of ρ measure the observable X and average its eigenvalue outcomes to get Y. Negative eigenvalues are allowed. The estimates need not be physical states. Reject the null if Y exceeds 13/(12d).

For clarity, [Pelecanos, Spilecki and Wright, Definition 1.2, Theorems 1.3–1.4 and Lemma 6.2](https://arxiv.org/abs/2510.07788) give the measurement and moments used here. With H = X − ρ the needed consequences are E H = 0 and

    E H² ≤ [dρ + I + (2d/√k) I]/N
    E (Tr ρH)² ≤ [2 Tr ρ³ + 2p/√k]/N.

To check the contractions, for a single block the centered tensor moment has terms (ρ⊗I + I⊗ρ)W/k and E ℓ · W/k², with W the swap and E ℓ ≤ 2√k the mean diagram height. It subtracts ρ⊗ρ/k and positive multiples of (B⊗B)W for positive B. Contract the middle indices to form the matrix square, or trace against ρ⊗ρ to form the scalar second moment. The subtracted B terms give positive B Tr B and Tr(ρBρB), respectively, before subtraction. The ρ⊗ρ term also has nonnegative contractions. Averaging independent blocks divides both centered moments by N/k.

Conditionally on X the stage-two mean is Tr ρX and its variance is at most Tr(ρX²)/N. Hence E Y = p and total variance obeys

    Var Y ≤ [3p^(3/2) + 2p/√k]/N + [dp + 1 + 2d/√k]/N².

Here Tr ρ³ ≤ p^(3/2). Set N ≥ C d^(3/2) / k^(1/4). Dividing by p², using p ≥ 1/d and k ≤ d, bounds relative variance by 5/C + 4/C². The threshold is separated from the mean by at least p/14 under the null or when p ≥ 7/(6d). Chebyshev's inequality gives arbitrarily small constant error by increasing C.

Take 4096 independent trials and reject if any rejects. Choose the per-trial error on the two separated regimes below 1/49152. Under the null the union bound gives error at most 1/12. Under the alternative, missing all sufficiently pure inputs costs at most exp(−4096/1536), and the probability of any erroneous call on a sufficiently pure trial is at most 1/12. This proves the claim with a deterministic call cap. No bound on implementation time is asserted.

## What the transcript reveals

A Haar isometry from d to d × d with the environment traced out always meets the alternative promise. Averaging the preceding uniform guarantee over **one draw reused for all calls** separates the adaptive transcripts in total variation by at least one third. In fact at k = ⌊√d⌋, a logarithmic number of independent repetitions with majority vote gives variation tending to one while still using o(d^(3/2)) calls. Concentration is conditional on the channel. A new channel at each use would invalidate the two-stage correlation.

This experiment allows feedback between blocks. The fixed-measurement bounds of [Wadhwa and Chen, §5 and Appendix A](https://arxiv.org/abs/2604.07460) address a different access restriction. The [unrestricted converse](https://github.com/GoGoKo699/Quantum-Kraus-Rank-Testing/blob/8c37471c03db26c6321604cb59c193d93a40e875/science/analysis.md) still gives Ω(d). The upper bound here does not require extending its logarithmic argument to more than d calls.

For background, [Watrous, *The Theory of Quantum Information* (2018), §§2.2, 7.1 and 7.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) cover channels, symmetric projections and invariant measures. First move the two-copy swap through an isometry. Then use the four-copy symmetric projection to check why a random input detects a purity gap with constant probability.

The companion Python 3 check uses NumPy to evaluate the Haar moments at small dimensions and check the variance inequalities.

The checks use NumPy.

Run `python3 verification/check_adaptive_purity.py` from the repository root for the [companion checks](../verification/check_adaptive_purity.py).

[Overview](../README.md)
