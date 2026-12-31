# Reproducing the calculations

[Overview](../README.md) · [Original checks](check.py)

## changing-channels

[Proof](../science/changing-channels.md) · [Script](check_changing_channels.py)

Different Pauli mixtures indexed by interval. The Choi eigenbasis is a common Bell basis within each interval. Build the entire ordered swap class sum, evaluate its diagonal mean and squared matrix row norms against product probabilities, and compare to the purity and cubic expression. All probabilities and resulting matrix entries are dyadic, so 1e-12 is ample.

Run with Python 3.11 or later and NumPy at the repository root, keeping assertions enabled.

```bash
python3 verification/check_changing_channels.py
```

Expected output follows.

```text
ordered pairs 20 null 5.0 37.5 alternative 16.75 11.4375
```

Checks the direct witness variance, not the adaptive causal entropy bound numerically. A persistent channel across intervals would invalidate the factored prior.
