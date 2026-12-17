# Project understanding map: 30 milestones

This is the common understanding map for the scientific project. It contains **exactly 30 milestones**, allocated as **12 background/preliminaries** and **18 narrative/innovation**. The first phase assembles the state, measurement, stopping and resource-access language; the second has more room because the two exact mechanisms, two adaptive converses, critical-moment results and approximation laws must be integrated into one operational separation.

The single educational anchor is John Watrous's *The Theory of Quantum Information*. The [source bridge](WATROUS_BRIDGE.md) identifies its version, selected chapter sections, notation translation and the new mathematical steps supplied locally. The linked scientific pages own the complete proofs. Each milestone joins a conceptual question to an understanding target, earlier dependencies, story role and source pointers; it is not a personal learning history.

## Phase I — Background/preliminaries (M01–M12)

### M01 — The state of a two-level system

- **Central question:** How does an unknown angle appear in a physical qubit without being a stored classical number?
- **Understanding target:** Distinguish the real amplitude coordinates of the normalized pure state from a probability distribution and from a classical description of the angle.
- **Dependencies and story role:** None. Introduces the smallest system used in both access models.
- **Conceptual connection:** A parameterized vector can be supplied as a specimen without supplying a procedure that recreates or rotates it.
- **Sources:** Watrous §§1.1.1, 2.1.2; [model](../science/model.md).

### M02 — Reading a two-level system

- **Central question:** How does a basis measurement turn the state's amplitudes into one classical bit?
- **Understanding target:** Explain the squared-norm rule, how an outcome acquires probability equal to squared amplitude, and why a single random outcome is not the probability itself.
- **Dependencies and story role:** M01. Establishes the raw Bernoulli coin obtained from a specimen or from one rotation.
- **Conceptual connection:** The final bit throughout this project has a probability specified by the factory, rather than a numerical estimate of that probability.
- **Sources:** Watrous §§2.3.1–2.3.2; [model](../science/model.md).

### M03 — Additive rotations

- **Central question:** Why does reapplying the same clean rotation to one qubit produce a multiple of the unknown angle?
- **Understanding target:** Reason from linear maps and their powers to the output probability after a chosen number of coherent uses; distinguish amplitude accumulation from repetition of measured coin flips.
- **Dependencies and story role:** M01–M02. Introduces the controllable physical mechanism that drives the coherent upper bound.
- **Conceptual connection:** A single reapplicable operation offers a family of measurable probability functions indexed by rotation length.
- **Sources:** Watrous §§1.1.2, 2.2.1; [coherent construction](../science/coherent.md).

### M04 — Independent specimens and collective measurements

- **Central question:** What information is present when the supplier sends several states but no executable rotation?
- **Understanding target:** Distinguish a tensor product of independently supplied specimens from repeated operations on one register; recognize that arbitrary collective processing of the former still does not supply the latter.
- **Dependencies and story role:** M01–M03. Separates the two resource interfaces before comparing any costs.
- **Conceptual connection:** Tensor-product overlaps multiply, whereas rotation angles add under composition.
- **Sources:** Watrous §§1.1.1, 2.1.1–2.1.3; [model](../science/model.md), [stopping converses](../science/stopping-lower.md).

### M05 — Known controls, quantum channels and records

- **Central question:** How can arbitrary known quantum operations, measurements and classical feed-forward be represented in a common model?
- **Understanding target:** Distinguish parameter-independent channels and adaptive processing from the charged, parameter-dependent resource; describe a measurement's output record.
- **Dependencies and story role:** M01–M04. Prevents the lower bound from inadvertently excluding powerful allowed receivers.
- **Conceptual connection:** A data-processing apparatus may rearrange and interrogate the supplied information without acquiring the missing unknown transformation.
- **Sources:** Watrous §§2.2.1–2.2.2, 2.3.1–2.3.2; [model](../science/model.md).

### M06 — Purified adaptive histories

- **Central question:** Why can an adaptive or partly classical process be analyzed using state vectors with orthogonal outcome records?
- **Understanding target:** Explain how a channel can be realized with a larger isometric representation, and why retaining records and environments in a mathematical proof preserves actual observed probabilities without changing the resource interface.
- **Dependencies and story role:** M05. Supplies the proof language for every finite prefix of the stopping processes.
- **Conceptual connection:** The same known isometries preserve distances and overlaps when comparing two different parameter settings; projected vectors track the relevant branches.
- **Sources:** Watrous §§2.1.3, 2.2.2; [stopping converses](../science/stopping-lower.md).

### M07 — A factory is not an estimator

- **Central question:** What is the required output, and why is its fractional-power bias a meaningful task?
- **Understanding target:** State the nonlinear bit probability, distinguish exact bias matching from estimating the raw parameter, and explain why a known scaling factor must keep it a valid probability.
- **Dependencies and story role:** M02, M03–M05. Establishes a common output task for otherwise inequivalent interfaces.
- **Conceptual connection:** The target converts a small raw probability into a larger fractional-power probability while requiring an actual bit.
- **Sources:** Watrous §§1.2.2, 2.3.1; [model](../science/model.md).

### M08 — Classical stopping and survival

- **Central question:** What does it mean for the processor to stop almost surely yet have an unbounded resource count?
- **Understanding target:** Relate the actual integer cost to survival probabilities, distinguish a stopping hazard from the unconditional stopping distribution, and explain why all trials count.
- **Dependencies and story role:** M05, M07. Defines the common clock before discussing its cost.
- **Conceptual connection:** A run requiring many rounds contributes to each previous survival event; the survival probabilities therefore determine truncated expected cost.
- **Sources:** Watrous §1.2.2 (probability foundations); [model](../science/model.md), [coherent construction](../science/coherent.md), [fresh-specimen construction](../science/specimens.md).

### M09 — Expected cost and critical moments

- **Central question:** How can an almost-surely ending protocol nevertheless have infinite mean?
- **Understanding target:** Use the survival-sum identity for a truncated mean and its weighted analogue for moments; identify why an inverse-power tail has a critical moment exponent.
- **Dependencies and story role:** M08. Supplies the quantitative language of the comparison, including logarithmic divergence.
- **Conceptual connection:** Eventual termination says little about cost without the probabilities of long runs.
- **Sources:** Watrous §1.2.2 (expectation); [model](../science/model.md), [stopping converses](../science/stopping-lower.md).

### M10 — The null and small alternatives

- **Central question:** Why is the setting with exactly zero desired success probability not automatically the easiest for an exact factory?
- **Understanding target:** Explain how uncertainty between the null and nearby alternatives forces the same apparatus to reserve a chance of continuing; distinguish the local fractional-power behavior from the raw quadratic coin probability.
- **Dependencies and story role:** M07–M09. Introduces the operating point at which the optimal mean and stopping moments are compared.
- **Conceptual connection:** Exactness is a uniform constraint on the processor over the whole parameter promise, not permission to specialize to the null.
- **Sources:** [model](../science/model.md), [stopping converses](../science/stopping-lower.md).

### M11 — What norm or overlap measures change?

- **Central question:** Which mathematical comparisons expose the difference between a perturbed operation and an appended specimen?
- **Understanding target:** Distinguish a vector norm, an operator norm and the overlap of two unit vectors; explain when an overlap difference has quadratic rather than linear dependence on the perturbation.
- **Dependencies and story role:** M03–M06. Prepares the hybrid and overlap mechanisms without presuming a fixed deterministic horizon.
- **Conceptual connection:** Norm changes accumulate under coherently different operations, while fresh-copy overlaps change multiplicatively.
- **Sources:** Watrous §§1.1.1, 1.1.3, 3.1.1, 3.2.1–3.2.2; [stopping converses](../science/stopping-lower.md).

### M12 — One scientific model, two physical interfaces

- **Central question:** How do the preceding objects assemble into the same stochastic output problem under two different kinds of quantum access?
- **Understanding target:** State the exact-output requirement, the approximate variant, the allowed controls and ancillas, the classical stopping condition, the null moment quantities and what gets charged in each model.
- **Dependencies and story role:** M01–M11. Synthesizes the prerequisites into the complete model.
- **Conceptual connection:** Comparing like outputs and like accuracy while carefully distinguishing the supplied resource makes the access separation meaningful.
- **Sources:** [model](../science/model.md), [interpretation](../science/interpretation.md).

## Phase II — Narrative/innovation (M13–M30)

### M13 — Construct a positive oscillatory expansion

- **Central question:** How can the fractional-power target be expanded in the family of probabilities physically available from repeated rotations?
- **Understanding target:** Explain why cosine Fourier coefficients are relevant to squared-sine probabilities, and why the signs of nonconstant coefficients must be controlled for a probabilistic construction.
- **Dependencies and story role:** M03, M07, M10, M12. Starts the actual coherent protocol from its output function.
- **Conceptual connection:** A function space representation becomes operational only when its coefficients correspond to real mixing probabilities.
- **Sources:** [coherent construction](../science/coherent.md).

### M14 — Identify the coefficient recurrence and decay

- **Central question:** What special structure of the fractional sine power makes all the required mixture weights positive?
- **Understanding target:** Trace how integration by parts produces a recurrence, why the first nonconstant coefficient changes sign, and how the product recurrence fixes the large-length decay.
- **Dependencies and story role:** M13. Establishes the two mathematical properties that make the exact mixture and its stopping law possible.
- **Conceptual connection:** Positivity is a feasibility condition; power-law decay is a resource condition. They follow from the same recurrence but play distinct roles.
- **Sources:** [coherent construction](../science/coherent.md).

### M15 — Normalize the exact rotation-length mixture

- **Central question:** Why do the positive weights sum to one and reproduce the requested bias at every angle?
- **Understanding target:** Connect the value of the convergent Fourier expansion at the null to normalization, explain the role of the scale factor, and interpret the resulting weighted squared-sine expansion.
- **Dependencies and story role:** M13–M14, M07. Turns a formal expansion into a random choice of physical experiment.
- **Conceptual connection:** Each mixture term is the output of an attainable coherent rotation experiment, and the choice of term is independent of the unknown parameter.
- **Sources:** [coherent construction](../science/coherent.md).

### M16 — Convert weights into a sequential hazard

- **Central question:** How can the random rotation length be generated incrementally instead of being chosen in advance?
- **Understanding target:** Distinguish conditional and unconditional stopping probabilities, recover the hazard from the survival tail, and connect the successive survival ratios to the coefficient recurrence.
- **Dependencies and story role:** M08–M09, M14–M15. Converts the mixture into an actual stopping processor.
- **Conceptual connection:** A simple counter and independent random decisions implement the long-tailed selector without a fixed finite deadline.
- **Sources:** [coherent construction](../science/coherent.md).

### M17 — The one-carried-qubit coherent factory

- **Central question:** What precise operations are performed before, during and after the chosen stopping round?
- **Understanding target:** Follow the initialization, one unknown rotation per active round, stopping decision and single terminal measurement; explain why the achieved bias is exact without rejecting trials.
- **Dependencies and story role:** M03, M15–M16. Completes the first constructive result and accounts for its actual resource calls.
- **Conceptual connection:** Coherent accumulation is maintained until a random stop rather than destroyed by intermediate measurements of the carried qubit.
- **Sources:** [coherent construction](../science/coherent.md).

### M18 — Reversible state preparation with a success subspace

- **Central question:** Can the coherent mechanism work without an explicitly supplied two-dimensional rotation?
- **Understanding target:** Explain the good/bad subspace decomposition, the two reflections that rotate within it, and a control-qubit interference test that gives the same squared-sine bias. Account for the initial forward preparation and the adjoint/forward pair for each powered step.
- **Dependencies and story role:** M03–M06, M15–M17. Extends the construction to a stronger, explicit and broadly useful access interface.
- **Conceptual connection:** Reversible preparation plus known projectors enable amplitude amplification; mere fresh specimens do not give the required reflection about their unknown state.
- **Sources:** [coherent construction](../science/coherent.md), [model](../science/model.md).

### M19 — The fractional-power Bernoulli expansion

- **Central question:** What classical random-length experiment on fresh measured coins realizes a fractional power of their success probability?
- **Understanding target:** Explain how positive binomial-series coefficients form a deadline distribution whose generating function determines the probability of at least one hit.
- **Dependencies and story role:** M02, M07–M08, M12. Begins the fresh-specimen mechanism independently of coherent rotations.
- **Conceptual connection:** The inherited fractional-power factory uses the probability of a first success before a random deadline, not coherent powers of the parameter.
- **Sources:** [fresh-specimen construction](../science/specimens.md).

### M20 — First hit, deadline and independent thinning

- **Central question:** How does the fractional-power expansion become an exact processor acting on independent specimens?
- **Understanding target:** Follow repeated success-projector measurements, stopping on a first hit or random deadline, and independent thinning by the known normalization constant. Explain why the deadline distribution governs the full cost at the null.
- **Dependencies and story role:** M08, M19. Completes the second exact constructive result.
- **Conceptual connection:** The probability law of the output is a first-hit probability times a known constant, whereas each consumed specimen counts even when no hit occurs.
- **Sources:** [fresh-specimen construction](../science/specimens.md), [model](../science/model.md).

### M21 — Compare the two constructed null tails

- **Central question:** Which cost exponents do the two explicit factories actually attain?
- **Understanding target:** Infer their truncated null means and critical truncated moments from the survival exponents; recognize the change at unit fractional-angle power for coherent access and the persistence of divergent specimen means below quadratic power.
- **Dependencies and story role:** M09, M16–M17, M20. Assembles the upper-bound resource comparison before claiming optimality.
- **Conceptual connection:** Halving the tail exponent changes both the mean-cost transition and the moment threshold.
- **Sources:** [coherent construction](../science/coherent.md), [fresh-specimen construction](../science/specimens.md).

### M22 — Set up a converse with absorbing branches

- **Central question:** What common comparison applies to all allowed adaptive factories, even ones unlike the proposed mechanisms?
- **Understanding target:** Represent active and terminal branches with orthogonal flags at a finite horizon, identify the projection capturing accepted or active histories, and explain its relation to eventual output success in an exact factory.
- **Dependencies and story role:** M06–M12. Sets up the universal argument without assuming that stopping is independent of the parameter.
- **Conceptual connection:** At the null, the already-accepted part must vanish, but the still-active branch can carry eventual success at a nearby parameter.
- **Sources:** Watrous §§2.2.2, 2.3.1–2.3.2; [stopping converses](../science/stopping-lower.md).

### M23 — The active-amplitude hybrid for rotation calls

- **Central question:** Why is one perturbed coherent call weighted by the square root of its null probability of being used?
- **Understanding target:** Reconstruct the common-isometry telescoping comparison, including the operator norm of one operation change, the active part of the null vector, and the sum of its amplitudes through a finite horizon.
- **Dependencies and story role:** M11, M22. Establishes the coherent control-independent disturbance inequality.
- **Conceptual connection:** The actual quantum amplitude on the active branch, not the bare number of available rounds, governs the per-round norm contribution.
- **Sources:** Watrous §§1.1.1, 1.1.3, 2.2.2; [stopping converses](../science/stopping-lower.md).

### M24 — Necessary coherent truncated mean

- **Central question:** How does a near-null alternative at the inverse-horizon angle constrain exact coherent stopping costs?
- **Understanding target:** Explain the use of monotone survival, the required success amplitude of the alternative and Cauchy–Schwarz to bound a truncated mean; distinguish the divergent power regime from the easy positive lower bound when the optimal mean is finite.
- **Dependencies and story role:** M09–M10, M22–M23. Extracts resource scaling from the coherent hybrid.
- **Conceptual connection:** A factory must distinguish sufficiently many active amplitudes to produce its required nonzero success probability while never accepting at the null.
- **Sources:** [stopping converses](../science/stopping-lower.md).

### M25 — Necessary coherent critical moment

- **Central question:** Why must critical-order stopping moments diverge logarithmically, including the marginal mean case?
- **Understanding target:** Understand how applying the amplitude bound over many horizons, exchanging weighted sums and using weighted Cauchy–Schwarz constrains the critical truncated moment.
- **Dependencies and story role:** M09, M23–M24. Strengthens a single-horizon mean constraint into a full moment-threshold result.
- **Conceptual connection:** A collection of finite-prefix constraints is stronger than a single fixed-horizon probability requirement and closes the critical harmonic case.
- **Sources:** [stopping converses](../science/stopping-lower.md), [coherent construction](../science/coherent.md).

### M26 — Overlap recurrence for independent specimens

- **Central question:** Why is fresh-state access more tightly constrained than the coherent-call hybrid alone would show?
- **Understanding target:** Follow the effect of appending a new specimen to active branches on the histories' inner product; explain the quadratic small-angle factor and why conditional active amplitudes and existing state distance must both be bounded.
- **Dependencies and story role:** M04, M06, M11, M22. Builds a different converse mechanism that permits arbitrary joint processing.
- **Conceptual connection:** The new overlap recurrence charges independent copies without assuming individual measurements or treating a specimen as an unknown executable gate.
- **Sources:** Watrous §§1.1.1, 3.2.1–3.2.2; [stopping converses](../science/stopping-lower.md).

### M27 — Necessary specimen mean and moment threshold

- **Central question:** What alternative angle scale converts the specimen overlap recurrence into its stronger stopping law?
- **Understanding target:** Explain why the inverse-square-root-horizon scale controls the distance, how it forces a specimen truncated mean, and how weighted summation forces a logarithmically divergent critical moment.
- **Dependencies and story role:** M09–M10, M22, M26. Completes the second access-specific converse and matches the inherited upper bound.
- **Conceptual connection:** The quadratic one-specimen perturbation halves the critical tail exponent relative to the coherent construction.
- **Sources:** [stopping converses](../science/stopping-lower.md), [fresh-specimen construction](../science/specimens.md).

### M28 — Uniform accuracy and finite expected cost

- **Central question:** What happens when one may approximate the output bias uniformly rather than implement it exactly?
- **Understanding target:** Explain the bounded-horizon zero-output fallback, the error controlled by unfinished mass, and how the converse includes false acceptance at the null. Identify the small-angle and stopping scales that yield the optimal expected null cost for each access model.
- **Dependencies and story role:** M21, M23–M27. Converts the exact critical behavior into an experimentally meaningful finite-error resource statement.
- **Conceptual connection:** Accuracy is an output-distribution criterion; the resulting optimal expected resource cost at one operating point does not automatically imply an optimal deterministic cap.
- **Sources:** [uniform approximation](../science/accuracy.md), [model](../science/model.md), [stopping converses](../science/stopping-lower.md).

### M29 — What the separation does and does not compare

- **Central question:** Which operational conclusions remain valid when the physical input interface or accounting convention changes?
- **Understanding target:** Distinguish clean forward rotation, reversible preparation access with its charged adjoint, and independent specimens; identify the roles of free known controls, classical randomness, the actual query count, measured output and the null-specific cost criterion.
- **Dependencies and story role:** M12, M18, M21, M27–M28. Tests the completed result against tempting but unjustified stronger interpretations.
- **Conceptual connection:** The theorem is an access-separation statement, not a claim about an unprovided inverse, every possible deadline metric, wall-clock time or hardware speedup.
- **Sources:** [model](../science/model.md), [uniform approximation](../science/accuracy.md), [interpretation](../science/interpretation.md).

### M30 — Global synthesis: the physical source of the stopping-cost law

- **Central question:** Why do the same nonlinear output probability and same raw one-shot coin admit different optimal stopping-moment and approximation-cost laws?
- **Understanding target:** Connect the positive coherent mixture, its sequential hazard, the inherited specimen first-hit construction, the different adaptive lower-bound mechanisms and their exact near-null scales; interpret the finite-mean, logarithmic and power-law regimes with the assumptions intact.
- **Dependencies and story role:** M13–M29, grounded in M01–M12. Synthesizes the complete scientific contribution, not another independent lemma.
- **Conceptual connection:** The physical action supplied to an apparatus determines how nearby inputs can diverge while it remains active. Matching constructions and converses turn that distinction into a necessary and sufficient resource law for this stochastic task.
- **Sources:** [model](../science/model.md), [coherent construction](../science/coherent.md), [fresh-specimen construction](../science/specimens.md), [stopping converses](../science/stopping-lower.md), [uniform approximation](../science/accuracy.md), [interpretation](../science/interpretation.md).
