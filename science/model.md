# Model and main results

## One output bit, not an estimate

Fix a known exponent $`0\lt \alpha\lt 2`$. Define

```math
C_0=\frac{1}{\pi}\int_0^\pi\sin^\alpha x\,dx,
\qquad c_\alpha=\frac{1}{2C_0},
\qquad F_\alpha(p)=c_\alpha p^{\alpha/2}.
```

Here and throughout, the expression for the exponent in the integral is interpreted as a nonnegative real power on $`[0,\pi]`$. Equivalently the normalization is

```math
c_\alpha=
\frac{\sqrt\pi\,\Gamma(1+\alpha/2)}
{2\Gamma((1+\alpha)/2)}.
```

Since $`\sin^2 x\le\sin^\alpha x\le 1`$ on this interval, $`1/2\lt c_\alpha\lt 1`$ for the specified open exponent range. The requested random bit $`B`$ has probability $`F_\alpha(p)`$ of being one. The task is to sample this one binary variable, **not** to report a number estimating $`p`$ or its power with high probability. For an output having one-probability $`g(p)`$, error is the absolute bias error $`|g(p)-F_\alpha(p)|`$, equivalently the total variation distance of the two binary distributions. All terminating outcomes count.

The scale $`c_\alpha`$ is fixed and known. It is needed to normalize the positive harmonic mixture used in the coherent construction. An unscaled fractional power over the complete interval is not asserted as the coherent upper theorem. At the square-root point $`\alpha=1`$, the target is $`(\pi/4)\sqrt p`$.

## Matched access interfaces

For the clean one-qubit family, take

```math
U_\theta=e^{-i\theta Y},
\qquad |\psi_\theta\rangle=U_\theta|0\rangle
=\cos\theta|0\rangle+\sin\theta|1\rangle,
\qquad p=\sin^2\theta.
```

The promise can be $`0\le\theta\le\pi/2`$. The clean constructions in fact have the displayed bias for all real angles. The lower bounds only use positive angles approaching zero and the exact null $`\theta=0`$.

- **Coherent query model:** The unknown rotation can be invoked on arbitrary inputs. Every physical invocation costs one query. The lower bound also grants inverses, controlled versions and adaptive choice of the target register; the elementary upper needs only forward calls.
- **Specimen model:** Each request returns an independent pure copy of $`|\psi_\theta\rangle`$; one request costs one specimen. Neither the preparation circuit nor its inverse is supplied. Arbitrary processing, including adaptive instruments, quantum memory, and joint measurements across previously acquired copies, is allowed.

A broader model supplies a fixed but arbitrary unitary preparation $`A`$ and matching inverse on a finite register, with a known initial state $`|0\rangle`$ and a known success projector $`\Pi`$. The target probability is

```math
p=\langle0|A^\dagger\Pi A|0\rangle.
```

The reversible model supplies the controlled **known** reflections about $`|0\rangle`$ and $`\Pi`$; it does not require controlled black-box preparation. Each invocation of $`A`$ or $`A^\dagger`$ is charged. In its specimen counterpart the apparatus instead supplies independent preparations $`A|0\rangle`$ and the known measurement $`\{\Pi,I-\Pi\}`$. Arbitrary unknown preparation completions are allowed; thus the clean qubit promise is an admissible hard subfamily of these broader access models. The clean forward-only upper is not an upper for arbitrary forward-only completions.

## Actual stopping and charged cost

Let $`T`$ be the integer number of charged invocations or specimens used before emitting the classical bit. Stopping is a recorded classical event, with an absorbing stopped history. Protocols terminate almost surely for every promised input. They admit a prefix instrument after any fixed number of charged uses, which records whether the next use will occur or an output has already been emitted. In particular, a coherent controlled invocation that may act on a quantum superposition is charged as one actual use, not discounted by its amplitude. Classical stopping times are not assigned to unmeasured superpositions of runtimes.

All known operations, classical random bits, computation, memory and ancillas are free in the *query model*, not in a physical runtime model. Local operations are independent of the unknown parameter, except through previously acquired data. No postselection, hidden state-oracle use or free intermediate resupply is allowed. Every failure branch retained by an algorithm is included in its output distribution and actual-use count.

For an algorithm with exact bias at every promised input, its null cost can diverge even though every run terminates almost surely. Define, at the null,

```math
q_t=\Pr_0(T\ge t),
\qquad
A_N=\mathbb E_0[\min(T,N)]=\sum_{t=1}^N q_t.
```

There is no supremum over nearby angles in this definition. It charges the same fixed input $`\theta=0`$ at every cutoff.

## Exact stopping laws

For exact factories, as $`N\to\infty`$ with fixed exponent, every admissible factory obeys the relevant lower order in the table; a single explicit factory in each interface attains the corresponding upper orders simultaneously at all cutoffs.

| Exponent | Coherent $`A_N`$ | Specimen $`A_N`$ |
|---|---|---|
| $`0\lt \alpha\lt 1`$ | $`\Theta_\alpha(N^{1-\alpha})`$ | $`\Theta_\alpha(N^{1-\alpha/2})`$ |
| $`\alpha=1`$ | $`\Theta(\log N)`$ | $`\Theta(\sqrt N)`$ |
| $`1\lt \alpha\lt 2`$ | $`\Theta_\alpha(1)`$ | $`\Theta_\alpha(N^{1-\alpha/2})`$ |

The critical truncated moments are also tight:

```math
\begin{aligned}
\mathbb E_0[\min(T,N)^\alpha]&\ge c\log N
&&\text{(coherent)},\\
\mathbb E_0[\min(T,N)^{\alpha/2}]&\ge c'\log N
&&\text{(specimens)}.
\end{aligned}
```

Different positive constants may depend on the fixed exponent, and on a fixed promise neighborhood if it is smaller than the displayed interval, not on the algorithm. The explicit constructions attain the log orders and have finite moments of every positive order strictly below their respective critical exponent. In particular, finite null expected cost is possible for coherent access if and only if $`\alpha>1`$ in the declared family. It is never possible with specimens at any $`0\lt \alpha\lt 2`$. The finite coherent mean for $`\alpha>1`$ achieved by the construction is uniform in the input. No pointwise lower bound at every non-null input is implied.

## Uniform approximate bias laws

An approximate factory is required to terminate almost surely and satisfy

```math
\sup_{\theta\in[0,\pi/2]}
|g(\theta)-c_\alpha\sin^\alpha\theta|\le\varepsilon.
```

For the general reversible/specimen interface the guarantee is uniform over admissible $`A,\Pi`$ at the same target law. At the null, the optimal order of expected charges as $`\varepsilon\downarrow0`$ is

| Exponent | Coherent | Specimens |
|---|---|---|
| $`0\lt \alpha\lt 1`$ | $`\Theta_\alpha(\varepsilon^{-(1-\alpha)/\alpha})`$ | $`\Theta_\alpha(\varepsilon^{-(2-\alpha)/\alpha})`$ |
| $`\alpha=1`$ | $`\Theta(\log(1/\varepsilon))`$ | $`\Theta(1/\varepsilon)`$ |
| $`1\lt \alpha\lt 2`$ | $`\Theta_\alpha(1)`$ | $`\Theta_\alpha(\varepsilon^{-(2-\alpha)/\alpha})`$ |

The lower bounds permit a nonzero bias at the null up to the error budget. The upper protocols have deterministic caps of order $`\varepsilon^{-1/\alpha}`$ and $`\varepsilon^{-2/\alpha}`$ in the respective interfaces. Those are constructive sufficient caps, **not** asserted to be optimal deterministic caps. Their expected costs also obey the stated upper orders uniformly in the input.

The proof routes are [coherent construction](coherent.md), [specimen construction](specimens.md), [stopped-instrument converses](stopping-lower.md) and [uniform accuracy](accuracy.md). These results concern fixed $`\alpha`$, fixed parameter interval and the stated limits; constants are not claimed uniform as $`\alpha`$ approaches zero or two.
