# Reading Testing the Kraus rank of a channel

Start with [John Watrous, *The Theory of Quantum Information* (Cambridge, 2018)](https://cs.uwaterloo.ca/~watrous/TQI/). Read sections 3.3 and 7.1–7.2 on discrimination, permutations and Haar measure. For two calls the two possible pairings give an input correction factor I + swap/(dr) in the denominator. Dropping it changes the null normalization. Work from the [probe measurement](../science/results.md) to the [causal calculation](../science/analysis.md), which keeps that correction.

Each row builds on the previous one. The first 12 steps connect the source to the experiment. The remaining 18 follow the proof from its key observation to the scope of the result.

## Background and preliminaries

| ID | Question | Understanding target |
| --- | --- | --- |
| M01 | What is a call? | Distinguish forward channels from accessible isometries. |
| M02 | Why a fresh environment? | Separate fixed channel identity from memory. |
| M03 | How is rank observed? | Vectorize a Kraus decomposition. |
| M04 | Which input helps? | Produce a Choi state with an entangled pair. |
| M05 | What is the null state? | Normalize both maximally mixed registers. |
| M06 | What does purity reveal? | Relate support size to a second moment. |
| M07 | How does a swap act? | Exchange whole probe pairs. |
| M08 | What does a cycle measure? | Contract tensor indices into a trace. |
| M09 | Why combine comparisons? | Interpret one permutation class observable. |
| M10 | Can tests adapt? | Track how prior outputs feed future inputs. |
| M11 | How can a channel be random? | Trace a Haar isometry once chosen. |
| M12 | What makes a converse valid? | Keep every sampled channel within the promise. |

## Narrative and innovation

| ID | Question | Understanding target |
| --- | --- | --- |
| M13 | Which threshold separates purities? | Lower-bound the alternative gap. |
| M14 | Where does variance arise? | Count coincident pair terms. |
| M15 | Which correlations survive? | Reduce overlaps to 3-cycles. |
| M16 | How many calls suffice? | Apply Chebyshev under both hypotheses. |
| M17 | Why a positive tester? | Square a purified multilinear amplitude. |
| M18 | What does the null normalize? | Turn the summed tester into a state. |
| M19 | Which subsystem factors out? | Trace future operations after the last output. |
| M20 | How is the alternative averaged? | Pair input and output indices separately. |
| M21 | Where does r enter? | Count free environment loops. |
| M22 | Why invert an input sum? | Account for orthogonal isometry columns. |
| M23 | How is a permutation grown? | Insert its largest symbol. |
| M24 | Which operators commute? | Distinguish internal sums from full products. |
| M25 | Why does the linear term vanish? | Contract the newest output. |
| M26 | What controls overlapping swaps? | Regroup by an earlier vertex. |
| M27 | How often is a triple counted? | Derive the star square identity. |
| M28 | Why does induction close? | Compare the slot count with squared dimension. |
| M29 | How do verdicts inherit a bound? | Apply Jensen then Pinsker. |
| M30 | When is the cost sharp? | Combine the rank promise and causal lower bound. |

[Theorem](../science/results.md) · [An adaptive lower bound](../science/analysis.md) · [Reproduction](../README.md)

## Learning a measurement for the Kraus rank test

Use [John Watrous, *The Theory of Quantum Information* (2018)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), §§2.2, 7.1 and 7.2 alongside the existing milestones. Pass the two-copy swap through an isometry to compute mean output purity for a random pure input. Why must the same channel be used throughout the trial?

[Work through the argument](../science/adaptive-purity.md).

## When the channel changes between experiments

Compare four single calls to two pairs of calls. Which off-diagonal terms in the squared swap sum disappear when the channel can change? Explain why carrying memory alone cannot restore them.

[Starting result](../science/analysis.md) · [Solution](../science/changing-channels.md) · [Finite example](../verification/check_changing_channels.py)
