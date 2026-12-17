# Operational interpretation and boundaries

## What the separation means

The fractional-power factory must reproduce a nonanalytic dark-event probability at the null. The receiver is not asked to identify which parameter was supplied. Rather, it emits one bit whose distribution changes by order $`|\theta|^\alpha`$ from its exact zero at the null. Every source call on every completed history counts.

The coherent receiver can turn $`k`$ forward rotation invocations into angle $`k\theta`$ on a single qubit. Independent fresh specimens instead have overlapping pure-state copies. The two prefix-distance estimates expose the precise distinction **even when the specimen receiver is allowed arbitrary quantum memory, adaptive controls and joint processing**. The resulting heavy-tail resource laws are different at the same fixed null input:

- Coherent access permits finite moments strictly below $`\alpha`$, and no finite critical moment of order $`\alpha`$.
- Specimens permit finite moments strictly below $`\alpha/2`$, and no finite critical moment of order $`\alpha/2`$.

The upper statements describe an explicit factory; the critical-moment obstructions hold for every admissible one. The truncated-moment lower bounds are cumulative and do not assert a pointwise tail law for every factory.

For the scaled square root, exact sampling terminates almost surely under both interfaces, while the optimal truncated means are respectively logarithmic and square-root in the cutoff. At uniform error $`\varepsilon`$, coherent expected query cost is logarithmic while specimen expected cost grows as $`1/\varepsilon`$. At exponents above one, coherence permits an exact finite expected-call factory, although a fresh-specimen factory is forced to have divergent null mean.

## Relation to prior work

Bernoulli factories transform random input distributions into target distributions without needing to estimate their parameters. Dale, Jennings and Rudolph established that quantum specimens enlarge the set of functions constructible by such factories. Mendo's power-series algorithm already gives the classical fractional-power construction; measuring each specimen first imports that method directly. Yoder explicitly introduced the rotation-oracle versus specimen factory distinction and studies resource-limited integer-query circuits, including exact finite-budget polynomial characterizations and state-discrimination-based specimen bounds. Thus neither the fractional-power classical primitive nor the distinction between input interfaces is new here.

The contribution is a matching **fixed-null stopping law**, not a new constructibility classification: the positive randomized harmonic implementation and the stopped-prefix converses yield critical moments and finite-accuracy expected resource orders. In particular, the lower bounds quantify over arbitrary allowed adaptive factories rather than only the two explicit implementations. Earlier fixed-budget results do not immediately bound at-null expected charges for all classical stopping strategies. Previous experimental factory analyses of mean consumption averaged over the parameter are also distinct from these fixed-null laws.

The comparison to the closest scientific sources is detailed in the [related-work account](../references/README.md).

## Charged versus uncharged resources

The clean coherent circuit needs one carried qubit, known classical hazards and a growing classical counter, with actual forward call count exactly $`K`$. Its longest coherent segment is unbounded in the exact construction. The broader reversible-sampler version needs the preparation register (including its garbage), a control qubit, known controlled reflections and the same counter. All prepared-state reflection calls use both the forward and inverse sampler, for $`2K+1`$ total charged calls. A separately supplied specimen costs one request; the construction can measure states as they arrive without keeping them, while the converse permits much more general specimen receivers.

These constructions may improve the number of *supplied coherent calls* relative to the number of *supplied fresh specimens*. The units are different access resources. They do not establish that physical gate time, energy, hardware cost, compiled depth or end-to-end Monte Carlo performance is lower in a particular implementation. In particular, preparing specimens from an executable oracle is a possible physical interface conversion with its own costs; it does not identify the models operationally.

The ideal exact constructions also use exact known random thresholds and the target normalization. For fixed computable constants, sampling by certified classical threshold comparison suffices for almost-sure generation; no bound on all classical operations or memory is included in the query theorem. Any finite arithmetic approximation to these thresholds, circuit synthesis or noise requires a separate error ledger.

## Not claimed

- Optimality of a deterministic worst-case deadline exponent.
- A coherent construction for the **unscaled** fractional power over the entire probability domain, nor an arbitrary forward-only preparation completion; the general upper requires reversible access.
- A lower bound on null cost for each possible implementation of a general preparation oracle, rather than the uniform hard subfamily.
- A bound for a promise excluding the null or nearby parameters, relative-error guarantees, or estimation of a real-valued probability.
- A result uniform in $`\alpha`$ as it approaches zero or two, a classification of every possible target function, an exact finite-width autonomous apparatus, or a noisy-source theorem.

All statements use the [declared model](model.md), [proofs](stopping-lower.md), and [approximate bias extension](accuracy.md) at their actual resource scope.
