# Uniform bias approximation and expected charges

Exact factories may require infinite mean cost at the null. Here we ask what changes if the output law is uniformly accurate to a known tolerance $`\varepsilon>0`$. The task remains sampling one bit: a small probability error is not a confidence interval for estimating the unknown probability.

## Uniform upper bounds by forced stopping

Interrupt either exact construction at a prescribed length cutoff $`L`$. On any history for which a bit has already been emitted, keep it. On any history that is still active, force output zero. The unconditional one-probability changes by at most the probability of still being active at that cutoff; all trials, including these forced zero outputs, count.

For the clean coherent rotation factory, this is a cap of $`L`$ forward calls. The omitted mass is at most $`s_{L+1}=O_\alpha(L^{-\alpha})`$, uniformly in the angle. Choosing an integer cutoff of order $`\varepsilon^{-1/\alpha}`$ with a sufficient constant gives the required uniform bias error. Its charge is $`\min(K,L)`$ and has expected value of order

```math
\begin{cases}
\varepsilon^{-(1-\alpha)/\alpha},&0\lt \alpha\lt 1,\\
\log(1/\varepsilon),&\alpha=1,\\
1,&1\lt \alpha\lt 2.
\end{cases}
```

For the general reversible preparation, use the same harmonic-stage cutoff. At most $`2L+1`$ forward/inverse calls are required, with the same bias error and expected-order guarantees. Every inverse is charged as a black-box call; controlled known reflections are separate known operations outside the query count. The constant-factor change of primitive use count has no effect on the displayed orders.

For the specimen factory, $`\Pr_\theta(T>L)\le r_{L+1}=O_\alpha(L^{-\alpha/2})`$, because the independent length $`K`$ dominates the actual charge. Choose $`L`$ of order $`\varepsilon^{-2/\alpha}`$ with a sufficient constant. The expected charge is bounded by the null-order $`\mathbb E[\min(K,L)]`$, yielding

```math
O_\alpha(\varepsilon^{-(2-\alpha)/\alpha})
```

uniformly in the input. Neither bound assumes that an individual run is likely to estimate a probability accurately; each run emits exactly one bit.

The deterministic cutoffs just specified are sufficient construction caps. The expected-cost lower bound below does not establish that they are optimal deterministic caps.

## Lower bound when even the null may make errors

Consider any factory with $`|g(\theta)-f_\alpha(\theta)|\le\varepsilon`$ uniformly in the clean promised interval. Then at each prefix, (1) from the [stopped-instrument proof](stopping-lower.md) implies

Equation (8):

```math
\sqrt{(f_\alpha(\theta)-\varepsilon)_+}
\le \sqrt{\varepsilon}+\sqrt{q_{N+1}}+D_N.
```

The error at the null is explicit. The rest of the proof uses the same actual charge distribution $`q_t`$ at that null, even for a factory that is permitted a small false output-one probability.

For the coherent case, put $`\theta=1/N`$ for each sufficiently large $`N`$. In this local range $`f_\alpha(1/N)\ge a N^{-\alpha}`$ for a positive exponent-dependent constant $`a`$. If

```math
N_0\le N\le (a/(16\varepsilon))^{1/\alpha},
```

the target is at least $`16\varepsilon`$. Therefore subtracting $`\sqrt\varepsilon`$ from the left-hand side in (8) leaves at least a positive constant times $`N^{-\alpha/2}`$. Equations (2)–(3) then give exactly the same multiscale inequality (4):

```math
B_N\ge c N^{1-\alpha/2}
```

for every cutoff in the displayed range. Constants here do not depend on the algorithm or its chosen $`\varepsilon`$-dependent stopping strategy.

When $`0\lt \alpha\lt 1`$, choosing the largest integer cutoff in this range and using $`A_N\ge B_N^2/N`$ gives a lower bound on $`\mathbb E_0[T]`$ of order $`\varepsilon^{-(1-\alpha)/\alpha}`$. At $`\alpha=1`$, use the critical-moment multiscale argument over this same range, obtaining a logarithmic lower order $`\log(1/\varepsilon)`$. At $`1\lt \alpha\lt 2`$, choose one fixed cutoff for all sufficiently small errors, yielding a strictly positive constant lower bound.

For specimens, put $`\theta=N^{-1/2}`$. The same argument now permits a largest cutoff of order $`\varepsilon^{-2/\alpha}`$, because $`f_\alpha(N^{-1/2})\ge a' N^{-\alpha/2}`$. Use (6) in (8); whenever the target is at least $`16\varepsilon`$ the same proof as (7) gives

```math
A_N\ge c' N^{1-\alpha/2}.
```

At the largest cutoff this implies

```math
\mathbb E_0[T]\ge A_N
=\Omega_\alpha(\varepsilon^{-(2-\alpha)/\alpha}).
```

The general reversible-preparation access lower is again by the clean subfamily. Thus the charged upper and lower orders agree for both interfaces at the specified null. Since the upper orders hold uniformly in all inputs, they also match the worst-case expected orders; the lower bounds already hold on the same fixed null subfamily.

The result is asymptotic at each fixed exponent. It concerns ideal query/copy costs and absolute binary-law error, not finite gate synthesis or imperfect source drift. If only a positive lower bound on $`p`$ is promised, the null is absent, and these local lower proofs no longer apply.
