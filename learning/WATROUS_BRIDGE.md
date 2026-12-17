# From quantum-information foundations to Bernoulli stopping cost

Suppose a black-box source encodes an unknown parameter in a qubit. The task is not to output an estimate of that parameter. It is to output a **single random bit** whose success probability is a specified nonlinear function of the parameter. The apparatus may continue for a random number of resource calls, but it must eventually return on every run except a probability-zero event.

The scientific question is how the actual stopping cost depends on whether the black box supplies a reapplicable coherent rotation or only independent physical specimens. The two resources are deliberately different even though measuring either after one use gives the same raw Bernoulli probability.

## The single educational anchor

John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018. The author's [official source page](https://cs.uwaterloo.ca/~watrous/TQI/) identifies April 2018 as the publication date and provides an author's pre-publication manuscript dated January 2018 in its [front matter](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf). Section numbers in this bridge refer to that manuscript. The source is linked, not redistributed here.

| Needed for this project | Targeted anchor sections |
| --- | --- |
| Complex vectors, inner products, tensor products, linear maps | [Chapter 1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf), §§1.1.1–1.1.2 |
| Euclidean and operator norms; Cauchy–Schwarz | Chapter 1, §§1.1.1, 1.1.3 |
| Probability and expected quantities | Chapter 1, §1.2.2 |
| Classical records, pure states, joint registers, purification | [Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), §§2.1.1–2.1.3 |
| Quantum channels, Kraus operators and isometric dilation | Chapter 2, §§2.2.1–2.2.2 |
| Measurement probabilities and projective measurements | Chapter 2, §§2.3.1–2.3.2 |
| Distinguishability, overlap, fidelity and distances | [Chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf), §§3.1.1, 3.2.1–3.2.2 |

These are focused conceptual lookups. Watrous establishes the state, operation and comparison language, but does not establish this project's fractional-power mixture, stopping tail, variable-duration hybrid or approximation laws. Those ingredients belong to the scientific sources listed below. The [milestone map](MILESTONES.md) identifies when each prerequisite is needed.

## 1. Translate the basic objects

Watrous writes vectors as ordinary linear-algebra vectors, the conjugate transpose as a superscript star and a pure-state density operator as an outer product. This project's ket notation describes the same objects. A normalized two-level vector corresponds to a pure qubit; its computational basis consists of the vectors with coordinates $`(1,0)`$ and $`(0,1)`$. Projection onto the second basis direction followed by the Born rule gives the probability of observing one.

Define the supplied state and clean rotation by

```math
|\psi_\theta\rangle=\cos\theta\,|0\rangle+\sin\theta\,|1\rangle,
\qquad U_\theta=e^{-i\theta Y},
```

where $`Y`$ is the Pauli matrix taking the first basis direction to the second with the appropriate phase. Applying the rotation once to zero prepares the displayed state. The probability of observing one is

```math
p=\sin^2\theta.
```

The nonlinear output target is not the raw probability $`p`$. For fixed $`0\lt \alpha\lt 2`$, define

```math
C_0=\frac{1}{\pi}\int_0^\pi\sin^\alpha t\,dt,
\qquad c_\alpha=\frac{1}{2C_0},
\qquad f_\alpha(\theta)=c_\alpha p^{\alpha/2}.
```

The constant makes the later Fourier coefficients into mixing probabilities, while ensuring the desired bit probability stays between zero and one. Because $`\sin^\alpha t\geq\sin^2t`$ on this interval, $`c_\alpha\leq 1`$. The null setting is $`\theta=0`$: the desired bit is zero with certainty. Nevertheless, an exact factory may have to spend a random, potentially heavy-tailed number of calls even there, because it cannot assume that the unknown setting is exactly zero.

See [the model](../science/model.md) for the full promise and counted resources.

## 2. One-use equality is not interchangeable access

With a reapplicable clean rotation, the same qubit can experience $`k`$ rotations before a measurement. Rotation angles add, so the probability of observing one is $`\sin^2(k\theta)`$. At a small angle the amplitude changes on an inverse-angle scale.

With fresh specimens, the apparatus receives $`k`$ independent physical states, not $`k`$ unknown rotations. If it compares the joint pure state at angle $`\theta`$ with the null joint state, their overlap is $`(\cos\theta)^k`$. At small angle the deviation of this overlap from one is of order $`k\theta^2`$. A joint measurement on the specimens may be arbitrary, but it cannot use a missing implementation of the unknown rotation as a free extra operation.

The exact result is not obtained by this heuristic alone: [the coherent lower bound](../science/stopping-lower.md) controls adaptive quantum histories with random numbers of resource calls, and the same source proves a different bound for fresh-state histories. Watrous's §§1.1.1 and 3.2 provide the vector and overlap language for these comparisons.

## 3. Build an exact probability, not an estimator

The [coherent construction](../science/coherent.md) derives a convergent expansion of the target into positive weights $`w_k`$ on the probabilities $`\sin^2(k\theta)`$. It supplies the Fourier recurrence, verifies the signs and normalization, and turns the weights into a stopping hazard. The clean-rotation procedure retains one qubit, applies one rotation in each active round, and either finishes and measures or continues. The randomness choosing the stop length is independent of the unknown angle.

The [fresh-specimen construction](../science/specimens.md) starts from the raw coin with probability $`p`$. A positive binomial-series expansion of $`p^{\alpha/2}`$ turns into a random deadline with a first-hit rule; a known independent coin of probability $`c_\alpha`$ gives the final thinning. This fractional-power factory is inherited from classical Bernoulli-factory work; its quantum-specimen converse is part of the present account.

Neither procedure estimates $`p`$, thresholds an estimate, or postselects favorable runs. Every supplied resource until the actual stop is charged, and both constructions stop almost surely, including at the null.

### Worked example: the absolute-sine target

Set $`\alpha=1`$. Then $`C_0=2/\pi`$, $`c_1=\pi/4`$, and the coherent target is $`f_1(\theta)=(\pi/4)|\sin\theta|`$. The first two rotation-length weights are

```math
w_1=\frac{2}{3},\qquad w_2=\frac{2}{15}.
```

One first applies the unknown rotation to the qubit and finishes after this call with probability $`2/3`$. Otherwise a second rotation is applied and the conditional chance of finishing is $`2/5`$. The unconditional chance of finishing exactly after two calls is therefore $`(1/3)(2/5)=2/15`$. Additional rounds have declining hazards. A stop at length $`k`$ gives a measurement bit of success probability $`\sin^2(k\theta)`$.

At the null, every terminal measurement gives zero. The resource usage is still random: the chance of needing at least $`k`$ calls is $`1/(2k-1)`$. The mean of the first $`N`$ possible rounds grows logarithmically in $`N`$. Fresh independent specimens with the same raw probability use the first-hit construction at fractional power $`1/2`$, whose truncated null mean instead grows like $`\sqrt N`$. The complete protocols, not just their first two rounds, are necessary for these exact bias and cost statements.

## 4. Keep the stop event inside the mathematics

A random cost $`T`$ is the number of actually used resource calls or specimens. For an integer round $`t\geq1`$, let $`q_t`$ be the probability, at the null, of still being active before that call. Thus $`q_t=\Pr_0(T\geq t)`$. The truncated null mean is exactly

```math
A_N=\mathbb E_0\min(T,N)=\sum_{t=1}^N q_t.
```

The sum arises because a run of length three contributes to the first three survival events. Likewise, summing the increments of $`t^r`$ gives the truncated moment of order $`r>0`$. These are elementary probability identities, not an assumption that the resource count is fixed.

An almost-sure finite $`T`$ need not have finite expectation. If survival decays like an inverse power of the round, moments at the critical exponent have logarithmic divergence. The [stopping proof](../science/stopping-lower.md) must show that these costs are unavoidable for **every** allowed adaptive processor, not only for the proposed hazard.

## 5. Isometric histories expose the two converse mechanisms

Watrous's §§2.1.3 and 2.2.2 explain purifications and isometric representations of channels. For a finite prefix of an adaptive process, represent classical outcomes by orthogonal record states and retain otherwise discarded environments in the mathematical comparison. Known operations can be taken to act as the same isometries on both parameter values. This comparison preserves the actual probabilities; it does not grant the physical receiver extra oracle or specimen uses.

The absorbing stopping flag distinguishes accepted, rejected and still-active branches. Squared norms of their projected state vectors give their probabilities (Watrous §§2.3.1–2.3.2). Eventual success can only arise from already accepted or still-active branches at a finite horizon. At the null, an exact factory can never enter a terminal accepted branch.

The key difference is how the two physical inputs enter an active branch:

- **Rotation access.** Changing the unknown unitary at a single active round has operator-norm disturbance of order $`|\theta|`$. Applied to the null active vector, its Euclidean norm contribution is at most proportional to $`|\theta|\sqrt{q_t}`$. Telescoping through the common isometries produces a sum of these active amplitudes.
- **Specimen access.** Appending a new independent qubit changes the overlap of the histories through the factor $`\cos\theta-1`$, of order $`\theta^2`$. One must bound that overlap change using the probabilities of active branches and the accumulated distance; simply substituting an operator-norm unitary bound would throw away the stronger specimen result.

The bridge from channel language to these weighted stochastic inequalities is derived in [Stopping converses](../science/stopping-lower.md). It is not a generic fidelity bound for a fixed number of unconditional uses. In particular, the true actual stopping flag and all conditioned outcomes must be included. Cauchy–Schwarz, the triangle inequality and summation with the correct weights give the mean and critical-moment bounds.

## 6. Approximation changes the required scale, not the access model

An approximate factory is judged by the absolute bias error of its output bit, uniformly over the promised parameter values. This is also the total variation distance between the two Bernoulli output distributions. To make a simple bounded-horizon construction, terminate any unfinished run at the cap and output zero. Its bias error is at most the probability of still being active at the cap.

The converse compares the null to small alternatives whose required success probability still exceeds the allowed error by a constant factor. It therefore must account both for false accepts at the null and for still-active branches. The [accuracy analysis](../science/accuracy.md) derives the optimal expected resource cost at the null from these comparisons and the explicit truncation bounds. It does not establish an optimal deterministic cap, wall-clock runtime or gate count.

## 7. Put the physical separation together

The coherent construction has an inverse-power survival tail of exponent $`\alpha`$; the specimen construction's null tail has exponent $`\alpha/2`$. The respective lower bounds show why the exact factories cannot improve the relevant truncated mean or critical moment scaling. At $`1\lt \alpha\lt 2`$, exact coherent access has finite null mean whereas fresh specimen access cannot. At $`\alpha=1`$, the costs differ between logarithmic and square-root truncated means. Uniformly approximate output permits finite costs with distinct optimal scaling as the error tends to zero.

The coherent mechanism extends to a reversible state-preparation oracle and known success projector, with both the forward preparation and its adjoint charged. Passing to a sample stream does not supply those inverse operations. [Interpretation](../science/interpretation.md) separates this access separation from any claim of a full physical speedup.

For exact qualifications, use the [model](../science/model.md), [science](../science/stopping-lower.md) and [milestones](MILESTONES.md).
