# Lower bounds for arbitrary recorded stopping

The crucial point in this converse is that the charge distribution is controlled at a single fixed input. Merely bounding worst-case stopping tails by truncating at each deadline would not identify the same hardest parameter at all cutoffs.

## Prefix instruments and dilation

Use the clean one-qubit family in the [model](model.md), including a neighborhood of its known null $`\theta=0`$. For each integer $`t`$, compare two executions at angles zero and $`\theta`$. Run the instrument through up to $`t`$ charged uses and then through the fixed local actions that decide whether to request another use or emit the output. Preserve stopped histories by padding them with identity operations and fixed fresh work. This is an analytical alignment of prefixes, not extra charged invocations.

Classical random choices can be purified with the same initial state; angle-independent instruments and discarded work can be realized as common isometries with their environments retained for the comparison. The classical history and the absorbing stop/output flag have orthogonal record states. If necessary, a direct sum over histories gives a common dilation; the argument uses only norms of normalized vectors and so applies equally to such a purification. The instrument model has a well-defined next-use-or-stop decision and eventual almost-sure termination. Padding stopped histories in the mathematical dilation preserves their classical outcomes. No coherent control between histories is granted for free on the actual device.

Denote the prefix purifications by $`|\Psi_0^t\rangle`$ and $`|\Psi_\theta^t\rangle`$, and set

```math
D_t=\big\||\Psi_\theta^t\rangle-|\Psi_0^t\rangle\big\|_2,
\qquad
q_t=\Pr_0(T\ge t),\qquad q_t^{(\theta)}=\Pr_\theta(T\ge t).
```

Before the first charged use, include every local operation that decides whether it is requested. This uses no input-dependent operation and the initial purifications agree, so $`D_0=0`$. Immediately before use $`t`$, the active flag projector on the aligned prefix with $`t-1`$ used calls has squared norm $`q_t`$ at the null and $`q_t^{(\theta)}`$ at the other angle. It records the request for the next counted call, including a controlled invocation if used. The flag's norm difference is at most $`D_{t-1}`$.

At cutoff $`N`$, let $`E_N`$ be the projector on the event “stopped with output one, or still active.” Since the algorithm eventually returns a bit with probability one, the eventual output-one probability $`g(\theta)`$ is at most the probability of this larger prefix event. At the null, the event has probability at most $`g(0)+q_{N+1}`$. The triangle inequality after projection gives

Equation (1):

```math
\sqrt{g(\theta)}\le
\|E_N|\Psi_\theta^N\rangle\|
\le\sqrt{g(0)+q_{N+1}}+D_N.
```

This bound is valid for any adaptive receiver in the two declared access models. It remains valid for a uniformly approximate factory: then $`g(0)\le\varepsilon`$ and $`g(\theta)\ge f_\alpha(\theta)-\varepsilon`$, where $`f_\alpha(\theta)=c_\alpha\sin^\alpha\theta`$ near zero. For an exact factory take $`\varepsilon=0`$.

Because the tail probabilities $`q_t`$ are nonincreasing, with

```math
A_N=\sum_{t=1}^N q_t,\qquad
B_N=\sum_{t=1}^N\sqrt{q_t},
```

one always has

Equation (2):

```math
\sqrt{q_{N+1}}\le\frac{B_N}{N},
\qquad q_{N+1}\le\frac{A_N}{N},
\qquad B_N^2\le N A_N.
```

The following two estimates for $`D_N`$ distinguish the access models.

## Coherent query lower bound

At zero the rotation and its inverse are the identity. On any active branch the corresponding $`\theta`$-dependent query differs in operator norm from the null by at most $`|\theta|`$, since $`\|U_\theta-I\|=2|\sin(\theta/2)|\le|\theta|`$. The same estimate holds for all allowed controlled variants. It also holds for a direct sum of choices of query target and inverse direction made from classical history. This comparison grants arbitrary angle-independent local controls and ancillas. It is a norm bound, not a promise about measured output state overlap.

For use $`t`$, write the aligned query as $`Q_{\theta,t}`$, which acts trivially on stopped histories, and the subsequent common isometry as $`V_t`$. Then

```math
\begin{aligned}
D_t&=\|V_tQ_{\theta,t}|\Psi_\theta^{t-1}\rangle
       -V_tQ_{0,t}|\Psi_0^{t-1}\rangle\|\\
&\le D_{t-1}
 +\|(Q_{\theta,t}-Q_{0,t})|\Psi_0^{t-1}\rangle\|\\
&\le D_{t-1}+|\theta|\sqrt{q_t}.
\end{aligned}
```

Inducting from zero proves

Equation (3):

```math
D_N\le|\theta|B_N.
```

For all large enough $`N`$, set $`\theta=1/N`$ inside the promised neighborhood. Since $`\sin x\ge x/2`$ for $`0\le x\le1`$, the target at this alternative has order $`N^{-\alpha}`$. For exact output, (1)–(3) give

Equation (4):

```math
c N^{-\alpha/2}\le\sqrt{f_\alpha(1/N)}
\le\frac{2B_N}{N},
\qquad B_N\ge c' N^{1-\alpha/2}.
```

Constants in the proof may depend on the fixed exponent and fixed parameter interval; none depend on the algorithm or on the cutoff in its large-$`N`$ regime.

With $`0\lt \alpha\lt 1`$, (2) and (4) give

```math
A_N\ge B_N^2/N\ge c'' N^{1-\alpha}.
```

For $`1\lt \alpha\lt 2`$, the same inequality gives a strictly positive bound at one fixed sufficiently large cutoff; monotonicity of $`A_N`$ gives a constant lower bound thereafter. At the critical exponent the single-scale result only yields a constant; the following multiscale argument establishes the missing logarithm.

### Critical coherent moment

Multiply (4) by $`N^{-2+\alpha/2}`$ and sum from the fixed promise-dependent threshold to $`M`$. The result is at least order $`\log M`$. Since all terms are nonnegative, exchange the finite summations and bound the inner upper sum by its infinite counterpart:

```math
\begin{aligned}
c\log M
&\le\sum_{N=N_0}^M N^{-2+\alpha/2}B_N\\
&\le C\sum_{t=1}^M t^{-1+\alpha/2}\sqrt{q_t}\\
&\le C\left(\sum_{t=1}^M\frac{1}{t}\right)^{1/2}
       \left(\sum_{t=1}^M t^{\alpha-1}q_t\right)^{1/2}.
\end{aligned}
```

The second line uses the integrable tail of $`N^{-2+\alpha/2}`$, because $`\alpha\lt 2`$. The last is Cauchy–Schwarz. The harmonic sum is of logarithmic order, so

```math
\sum_{t=1}^M t^{\alpha-1}q_t\ge c'\log M.
```

For each fixed $`\alpha>0`$, $`t^\alpha-(t-1)^\alpha`$ is comparable to $`t^{\alpha-1}`$ uniformly in positive integers $`t`$. The tail-sum moment identity therefore proves

```math
\boxed{\mathbb E_0[\min(T,M)^\alpha]\ge c''\log M.}
```

For $`\alpha=1`$ this is the logarithmic truncated-mean lower bound. For the other exponents it identifies the critical moment separately from the truncated mean. The divergence follows by monotone convergence. The [explicit coherent factory](coherent.md) matches each of these orders.

No assumption of finite mean was used to derive (3) or the truncated bounds. The proof constrains a cumulative tail quantity at the null, not a pointwise inequality $`q_t\ge c t^{-\alpha}`$ for every arbitrary exact factory.

## Fresh specimen lower bound

A fresh specimen is the output of a source, not an executable rotation. This gives a stronger overlap relation even if the receiver retains all acquired quantum systems and acts jointly on them.

Use the same prefix flag and dilations. On an active branch a charge appends $`|\psi_\theta\rangle`$ (or $`|\psi_0\rangle`$ in the comparison). On a stopped branch it appends the same fixed dummy vector in both purifications, which is merely the padding of the common dilation. Angle-independent joint processing after the append is implemented by a common isometry. Let $`P_t`$ denote the active projector just before the append, so that

Equation (5):

```math
I_t:=\langle\Psi_0^t|\Psi_\theta^t\rangle
=I_{t-1}+ (\cos\theta-1)
\langle\Psi_0^{t-1}|P_t|\Psi_\theta^{t-1}\rangle .
```

Indeed, the overlap factor on the active histories is the scalar $`\langle\psi_0|\psi_\theta\rangle=\cos\theta`$, while the overlap factor on the stopped histories is one. Active and stopped histories are orthogonal. This argument does not measure or erase stored specimens.

Put $`D_* =\max_{0\le t\le N} D_t`$. Taking real parts in the overlap iteration and using normalization gives, for $`j\le N`$,

```math
\begin{aligned}
D_j^2&=2(1-\mathrm{Re} I_j)\\
&\le 2(1-\cos\theta)
\sum_{t=1}^j\sqrt{q_t q_t^{(\theta)}} .
\end{aligned}
```

The difference of norms of the two projected active vectors is bounded by $`D_{t-1}`$. Thus $`\sqrt{q_t^{(\theta)}}\le\sqrt{q_t}+D_*`$. Taking the maximum and using $`2(1-\cos\theta)\le\theta^2`$ yields

```math
D_*^2\le\theta^2(A_N+D_*B_N).
```

Solving this scalar quadratic inequality gives $`D_*\le |\theta|\sqrt{A_N}+\theta^2 B_N`$. From (2) one obtains

Equation (6):

```math
D_N\le D_*\le2|\theta|\sqrt{A_N}
\qquad\text{whenever }\theta^2N\le1.
```

The argument is one-sided in the actual null charge distribution: it does not assume a known mean under the alternative, nor that the two stopping distributions coincide.

Choose $`\theta=N^{-1/2}`$ at sufficiently large cutoffs. Its target one-probability is of order $`N^{-\alpha/2}`$. Combining (1), (2) and (6) for an exact factory gives

Equation (7):

```math
c N^{-\alpha/4}\le\sqrt{f_\alpha(N^{-1/2})}
\le3\sqrt{A_N/N},
\qquad
\boxed{A_N\ge c' N^{1-\alpha/2}.}
```

This is a lower bound on arbitrary collective adaptive processing of the native quantum states, not just on receivers that first perform computational-basis measurements.

### Critical specimen moment

For $`\beta=\alpha/2\in(0,1)`$, sum by parts:

```math
\begin{aligned}
\sum_{t=1}^M t^{\beta-1}q_t
&=M^{\beta-1}A_M+
\sum_{t=1}^{M-1}
(t^{\beta-1}-(t+1)^{\beta-1})A_t.
\end{aligned}
```

All terms are nonnegative. For large $`t`$, the weight difference has order $`t^{\beta-2}`$; multiplying by the lower order $`t^{1-\beta}`$ from (7) gives a harmonic sum. The same tail-sum moment comparison used above proves

```math
\boxed{\mathbb E_0[\min(T,M)^\beta]\ge c''\log M.}
```

The [fractional-power specimen construction](specimens.md) attains both the critical logarithm and the polynomial truncated-mean order. In particular fresh specimens have no finite null mean at the fixed exponents in the model.

## Transfer to the general preparation interface

Both lower arguments use a clean qubit subfamily and a known success projector $`|1\rangle\langle1|`$. A factory asserted to work uniformly for arbitrary supplied preparations and the known projector must work on this subfamily; the coherent proof already allows inverse or controlled invocations and arbitrary ancillas. Consequently the lower orders apply to the broader uniform access comparison. This use of a hard subfamily does not assert a separate instancewise lower bound for every preparation oracle with $`p=0`$.

For approximate bias, the same prefix proof begins with the allowed error at both angles. Its consequences are derived in [the accuracy account](accuracy.md).
