# Verification

Run from the repository root with Python 3 (standard library only):

```bash
python3 verification/run_all.py
```

The script exits nonzero on a failed check. Its checks are deterministic;
the complex matrix examples use a fixed pseudorandom seed.

| Check | Evidence produced |
|---|---|
| Exact recurrences | Rational arithmetic verifies positivity, normalization including the tail, Fourier and Sibuya recurrences, survival/weight identities, finite truncated-mean identities, and the explicit linear-cusp formula at $`\alpha=1`$. |
| Truncation | Tests both output probabilities over selected angles and cutoffs near and away from the null. Discarding the unprocessed tail means returning zero on that event, not postselecting. |
| Scaling | Evaluates the constructions at a finite horizon of $`N=2^{16}`$. Checks their tail coefficients, critical-moment increments on a dyadic interval, and divergent or convergent truncated means against their analytic formulas. |
| Reversible preparation | Complex matrix examples cover multiple target dimensions and ranks of the known success projector, including probability zero and one. They verify that the unconditional $`A^\dagger,A`$ pair cancels on the inactive control branch and that the Hadamard test of the controlled Grover power has the required probability. |
| Stopped-copy overlap | Verifies the conditional-append overlap identity on finite complex vectors with orthogonal active/halted sectors. |

The recurrence checks are exact for the tested rational exponents and finite
indices. The probability, scaling, overlap, and matrix checks are numerical
sanity checks with explicit tolerances. They do **not** prove the infinite
Fourier expansion, asymptotic laws, or universal lower bounds for arbitrary
adaptive quantum instruments. Those conclusions come from the analytical
proofs in the scientific account.

The script counts and analyzes charged oracle calls or specimens. It is not a
hardware benchmark, a simulation of an entire unbounded random stopping
process, a proof of optimal deterministic approximate query caps, or a claim
about total elapsed time.

## Actual GitHub-rendering checks

The hosted mathematics workflow checks the exact same-repository pull
request head. It uses a representative actual-host probe followed by a
full comparison of mathematical expressions on pinned GitHub pages at
1440- and 760-pixel widths. The read-only job retains its diagnostic and
capture artifacts for inspection. The collector, probe, and checker in
`hosted_math/` are the unchanged generic tools already published at this
[public source revision](https://github.com/GoGoKo699/Quantum-Echo-Memory-Cost/tree/f2774d89c4a43cd58bbedfe642f6fc8df6d66fd7/verification/hosted_math).
A report from a different tree or a local source inventory is not evidence of
the current hosted rendering. An automated pass is not a substitute for
reviewing the captured pages and assessing the science.
