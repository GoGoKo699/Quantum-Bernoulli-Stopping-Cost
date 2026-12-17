# Quantum Bernoulli Stopping Cost

**How much coherence is needed to sample a nonlinear probability, rather than estimate it?**

A Bernoulli factory transforms an unknown input probability into the probability of a single output bit. We study a fractional-power factory for one unknown qubit rotation. Both interfaces have the same input-state family and target, but one supplies an executable rotation and the other supplies only independent quantum states. Every invocation or specimen is charged until an actual classical stop.

For fixed $`0\lt \alpha\lt 2`$, set

```math
C_0=\frac{1}{\pi}\int_0^\pi \sin^\alpha x\,dx,
\qquad f_\alpha(\theta)=\frac{|\sin\theta|^\alpha}{2C_0}.
```

One bit is returned with probability $`f_\alpha(\theta)`$ of being 1. Exact factories must terminate almost surely for every promised angle.

## Main result: a separation in stopping cost

At the null instance $`\theta=0`$ (where output 1 must never occur for an exact factory), let $`T`$ be the charged resource count. The optimal null-instance truncated means of exact factories have the following orders as the horizon grows.

| Exponent | Executable coherent rotation | Fresh independent qubit specimens |
| --- | --- | --- |
| $`0\lt \alpha\lt 1`$ | $`\Theta(N^{1-\alpha})`$ | $`\Theta(N^{1-\alpha/2})`$ |
| $`\alpha=1`$ | $`\Theta(\log N)`$ | $`\Theta(\sqrt N)`$ |
| $`1\lt \alpha\lt 2`$ | $`\Theta(1)`$ | $`\Theta(N^{1-\alpha/2})`$ |

The displayed costs are $`\mathbb E_0[\min(T,N)]`$, not deterministic deadline lower bounds. The optimal critical moment orders are $`\alpha`$ and $`\alpha/2`$, respectively: the corresponding truncated moments necessarily grow at least logarithmically, and the constructions attain that order. All strictly smaller positive moments are finite for the constructed protocols.

If the output probability may differ from the target by at most $`\varepsilon`$ uniformly, the optimal expected charged resource count at the same null is:

| Exponent | Coherent queries | Fresh specimens |
| --- | --- | --- |
| $`0\lt \alpha\lt 1`$ | $`\Theta(\varepsilon^{-(1-\alpha)/\alpha})`$ | $`\Theta(\varepsilon^{-(2-\alpha)/\alpha})`$ |
| $`\alpha=1`$ | $`\Theta(\log(1/\varepsilon))`$ | $`\Theta(1/\varepsilon)`$ |
| $`1\lt \alpha\lt 2`$ | $`\Theta(1)`$ | $`\Theta(\varepsilon^{-(2-\alpha)/\alpha})`$ |

These are matched resource-order laws at a fixed null instance, not a comparison of worst-case hardware execution times.

## A one-qubit sampler

Initialize a qubit in the computational zero state. In round $`k`$, apply the forward rotation once. Stop with a parameter-independent coin of bias $`\alpha/(k+\alpha/2)`$; otherwise continue. On stopping, measure in the computational basis and output the observed bit. The stopping mixture of the probabilities $`\sin^2(k\theta)`$ is exactly the fractional-power target. For $`\alpha=1`$, the probability of needing at least $`k`$ rotations is $`1/(2k-1)`$.

The fresh-specimen comparison uses the inherited fractional-power classical Bernoulli factory after measuring each state. Its larger cumulative truncated cost cannot be avoided by joint measurements or adaptive quantum processing. A generalized coherent construction for reversible preparation and a known success projector uses controlled Grover powers, charging every forward and inverse application.

## Read the science

Start at the [scientific reading route](science/README.md).

- [Operational model and exact statements](science/model.md): access, uniform promise, stopping and resources.
- [Coherent construction](science/coherent.md): positive Fourier mixture, stopping hazard and reversible-sampler extension.
- [Specimen construction](science/specimens.md): fractional-power factory and exact tail.
- [Universal stopping lower bounds](science/stopping-lower.md): active-history hybrid, overlap recursion and critical moments.
- [Uniform approximation](science/accuracy.md): matched expected null cost at finite accuracy.
- [Scientific interpretation and limits](science/interpretation.md).
- [Related work](references/README.md): inherited fixed-budget Bernoulli-factory and power-series results, and the stopping-cost distinction.

## Learn and verify

The [learning route](learning/README.md) connects a single educational anchor to 30 ordered scientific milestones. The [LLM reading guide](llms.txt) maps questions to the authoritative proofs.

Run the deterministic finite checks with Python 3:

```bash
python3 verification/run_all.py
```

The [verification guide](verification/README.md) explains what these checks reproduce and why the unrestricted converse is analytical.

## Scope

The exponent is fixed and strictly between zero and two. The promise includes a neighborhood of the null, with parameter-independent controls and classical randomness. Arbitrary allowed quantum instruments and retained ancillas are included in the converse; fresh specimens supply no access to their preparation device. All resource-consuming branches count. The one-qubit forward algorithm has a growing classical counter, and a reversible generalization requires the inverse preparation and a known success projector. The comparison is between different access resources, not a claim of advantage with equal hardware costs or of optimal deterministic approximate query caps.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
