# Testing the Kraus rank of a channel

**Distinguishing complete depolarization from a channel with at most r Kraus operators takes order r calls.** The result covers every r up to half the squared system dimension, even when the tester carries arbitrary quantum memory between calls.

Prepare one maximally entangled probe per use, keep the references and measure the sum of swaps between complete output–reference pairs. This estimates purity. The lower bound averages over a fixed random channel and uses the order in which an adaptive experiment receives its outputs.

The promise is essential. The test resolves two specified alternatives. It does not estimate an unknown rank exactly or certify a general channel distance.

## Follow the argument

[Model and theorem](science/results.md) · [An adaptive lower bound](science/analysis.md) · [Prior work](references/README.md) · [Source bridge and 30 milestones](learning/README.md) · [Reading map](llms.txt)

## Reproduce the example

Python 3.10+ with NumPy checks the permutation identity through eight vertices and verifies the relative Choi trace at d = r = t = 2. The latter identity holds there by direct inversion even though the proof uses a smaller call range for the logarithmic estimate. Both checks should pass.

```sh
python3 verification/check.py
```

## Learning a measurement for the Kraus rank test

With at most ⌊√d⌋ parallel calls per experiment, O(d^(11/8)) calls suffice to distinguish complete depolarization from Kraus rank at most d at worst-case error one third. A single reused Haar isometry gives distinguishable transcripts.

A purity gap separates the completely depolarizing channel from channels of Kraus rank at most d. See also [Coherent-Block-Process-Tomography](https://github.com/GoGoKo699/Coherent-Block-Process-Tomography). The covariance of a debiased block estimate lets fresh outputs be measured along a direction learned from earlier blocks.

[Result and argument](science/adaptive-purity.md) · [Reproducible checks](verification/check_adaptive_purity.py)

## When the channel changes between experiments

With known intervals of constant channel, the number of within-interval query pairs determines detectability up to constants. A stream of single uses is untestable, even with unlimited coherent memory.

[Proof and scope](science/changing-channels.md) · [Reproduce the calculation](verification/README.md#changing-channels)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
