# Fresh-specimen fractional factory

The specimen interface supplies independent native states, not the operation that prepared them. Measuring each state with the known success measurement produces a Bernoulli coin with probability $`p`$. The target $`F_\alpha(p)=c_\alpha p^{\alpha/2}`$ can be implemented using the classical fractional-power factory, without needing quantum memory.

## Inherited nonnegative power series

Write $`\beta=\alpha/2\in(0,1)`$. The binomial expansion gives

```math
p^\beta=\sum_{k\ge1}v_k\bigl(1-(1-p)^k\bigr),
\qquad
v_k=(-1)^{k+1}\binom\beta k .
```

All $`v_k`$ are strictly positive and sum to one. More directly, $`1-(1-z)^\beta=\sum_{k\ge1}v_kz^k`$ for $`0\le z\le1`$ by the binomial series and continuity at the boundary. Setting $`z=1-p`$ gives the displayed formula. This is the nonnegative series construction of the fractional-power Bernoulli factory (see Mendo, arXiv:1612.08923, Algorithm 1 and Proposition 3).

Define the survival distribution

```math
r_k=\frac{\Gamma(k-\beta)}{\Gamma(k)\Gamma(1-\beta)},
\qquad
\frac{r_{k+1}}{r_k}=1-\frac{\beta}{k},
\qquad r_1=1.
```

The gamma ratio formula gives $`r_k\asymp_\alpha k^{-\beta}`$. In particular it tends to zero and telescoping yields

```math
v_k=r_k-r_{k+1}=r_k\frac{\beta}{k}.
```

The equality with the stated binomial coefficients also follows directly from their ratios and common first coefficient $`v_1=\beta`$.

## A charged implementation

Choose an independent integer $`K\ge1`$ with law $`v_k`$. Acquire at most $`K`$ fresh specimens and measure each one in the success measurement. If at least one success occurs, emit one with independent probability $`c_\alpha`$ and zero otherwise. If no success occurs, emit zero. It is valid to stop upon the first success rather than acquiring the remaining specimens.

Given $`K=k`$, the probability of at least one success among the first $`k`$ independent potential outcomes is $`1-(1-p)^k`$, and the independent thinning multiplies it by $`c_\alpha`$. The power identity proves exact requested bias. This sampler uses no unknown-state inverse or coherent calls. It remains valid for arbitrary pure preparation registers with the known success measurement.

One can implement the independent length sequentially: after specimen index $`k`$, provided no success has occurred, independently end the sequence with hazard $`\beta/k`$. If a success is observed, finish with the specified thinning instead. The hazards realize the same stopping distribution, independently of hypothetical future measurement results. Since $`r_k\to0`$, the protocol terminates almost surely. Classical randomness and the index counter are separate from the specimen charge. Exact implementation of the known thinning probability can use certified threshold comparisons as described for the [coherent sampler](coherent.md).

## Null moments and uniform upper orders

For all inputs, the charge satisfies $`T\le K`$ using the coupling to the independently drawn length. At $`p=0`$, the success measurement never succeeds, so $`T=K`$ exactly and

```math
\Pr_0(T\ge k)=r_k=\Theta_\alpha(k^{-\alpha/2}).
```

The truncated null mean is consequently

```math
\mathbb E_0[\min(T,N)]
=\sum_{k=1}^N r_k
=\Theta_\alpha(N^{1-\alpha/2}).
```

The exact critical null moment of order $`\alpha/2`$ grows logarithmically under truncation, again by summing the moment differences against $`r_k`$. Every lower positive moment is finite in the construction. These upper bounds also hold uniformly in the input because of $`T\le K`$.

Credit for the fractional time mixture and power-series sampling mechanism belongs to the established classical factory. The new question is whether the stronger specimen receiver, allowed to retain and jointly process all acquired quantum states, can change the critical null exponent or uniform-accuracy expected-cost law. The [fresh-specimen converse](stopping-lower.md#fresh-specimen-lower-bound) treats precisely that unrestricted receiver, and yields matching orders.
