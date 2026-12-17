# Coherent harmonic factory

The [model](model.md) fixes a fractional power and asks for a single random bit with exactly that bias. A positive harmonic mixture means that repeated coherent calls can implement it without estimating the angle.

## Positive harmonic weights

Use the real cosine coefficients

```math
C_k=\frac{1}{\pi}\int_0^\pi\sin^\alpha x\cos(2kx)\,dx,
\qquad k=0,1,\ldots
```

Their recurrence is

```math
(2k+\alpha)C_k=(2k-2-\alpha)C_{k-1},\qquad k\ge1.
```

To see this, subtract and add the adjacent cosine functions and multiply by the common factor. The trigonometric sum and difference identities give

```math
\begin{aligned}
C_{k-1}-C_k&=\frac{2}{\pi}\int_0^\pi
\sin^{\alpha+1}x\sin((2k-1)x)\,dx,\\
C_{k-1}+C_k&=\frac{2}{\pi}\int_0^\pi
\sin^\alpha x\cos x\cos((2k-1)x)\,dx.
\end{aligned}
```

Integrating the first integral by parts (the boundary term vanishes) yields

```math
(2k-1)(C_{k-1}-C_k)
=(\alpha+1)(C_{k-1}+C_k),
```

which rearranges to the claimed recurrence. Consequently $`C_1/C_0=-\alpha/(2+\alpha)`$ and all later coefficients are negative, since the multiplier for $`k\ge2`$ is positive when $`0\lt \alpha\lt 2`$.

Put $`\beta=\alpha/2`$ and define

```math
s_k=\frac{\Gamma(k-\beta)\Gamma(1+\beta)}
{\Gamma(k+\beta)\Gamma(1-\beta)},
\qquad w_k=s_k-s_{k+1},\quad k\ge1.
```

Here $`s_1=1`$, $`s_{k+1}/s_k=(k-\beta)/(k+\beta)`$, and the gamma ratio asymptotic gives $`s_k\asymp_\alpha k^{-\alpha}`$. The differences are positive:

```math
w_k=s_k\frac{2\beta}{k+\beta}
=-\frac{2C_k}{C_0}.
```

The second equality follows by checking the first coefficient and comparing the ratios for consecutive differences and consecutive nonconstant cosine coefficients. Telescoping proves $`\sum_{k=1}^\infty w_k=1`$. It also proves absolute summability of the cosine series. The even, periodic function $`|\sin\theta|^\alpha`$ is continuous. Its absolutely convergent Fourier series equals it (e.g., by uniqueness of Fourier coefficients on continuous periodic functions). Therefore

```math
\begin{aligned}
|\sin\theta|^\alpha
&=C_0+2\sum_{k=1}^\infty C_k\cos(2k\theta)\\
&=2C_0\sum_{k=1}^\infty w_k\sin^2(k\theta).
\end{aligned}
```

This is the needed positive mixture,

```math
\boxed{c_\alpha |\sin\theta|^\alpha
=\sum_{k=1}^\infty w_k\sin^2(k\theta)}.
```

No signed quasiprobability sampling or subtraction of measured frequencies is needed.

## Clean forward circuit

Choose an integer $`K\ge1`$ independently of the unknown angle, with $`\Pr(K=k)=w_k`$. Begin a carried qubit in $`|0\rangle`$, invoke the supplied forward rotation exactly $`K`$ times, then measure in the computational basis and emit the observed bit.

Conditional on the chosen length, the qubit is $`\cos(K\theta)|0\rangle+\sin(K\theta)|1\rangle`$, so the conditional output-one probability is $`\sin^2(K\theta)`$. Averaging over the independent length produces exactly the boxed target. It uses no inverse, controlled unknown rotation, or input-dependent classical information.

One need not draw the potentially large integer before the first call. Equivalently, after each successive forward query indexed $`k`$, stop with the known hazard

```math
\Pr(K=k\mid K\ge k)=\frac{\alpha}{k+\alpha/2}.
```

Until stopping, the qubit remains coherent and no input-dependent intermediate measurement is used. Known hazards can be realized with independent classical randomness. For rational exponents the probabilities are rational, and an exact biased coin can be simulated by comparing random bits against a rational threshold. More generally, for computable fixed exponents use certified increasingly precise threshold comparisons; the probability of an exact tie with the uniform random real is zero. The mathematical oracle model can simply allow the specified parameter-independent randomness.

The quantum data width is one qubit; the classical index counter has $`O(\log k)`$ bits on step $`k`$. Every rotation call is charged. Known random-number processing, control and measurement are separate physical resources.

## Exact stopping cost

The charge is $`T=K`$ regardless of the hidden angle. The survival law is

```math
\Pr_\theta(T\ge k)=s_k=\Theta_\alpha(k^{-\alpha}).
```

It tends to zero, proving almost-sure termination. The tail-sum identity gives, uniformly in the angle,

```math
\mathbb E_\theta[\min(T,N)]=\sum_{k=1}^N s_k
=\begin{cases}
\Theta_\alpha(N^{1-\alpha}),&0\lt \alpha\lt 1,\\
\Theta(\log N),&\alpha=1,\\
\Theta_\alpha(1),&1\lt \alpha\lt 2.
\end{cases}
```

For any fixed $`r>0`$, the exact moment identity is

```math
\mathbb E_\theta[\min(T,N)^r]
=\sum_{k=1}^N(k^r-(k-1)^r)s_k.
```

The weight difference is comparable to $`k^{r-1}`$ at fixed $`r`$. At $`r=\alpha`$ the sum is of logarithmic order, and for $`0\lt r\lt \alpha`$ the untruncated moment is finite.

At the square-root point, the exact survival law simplifies to

```math
s_k=\frac{1}{2k-1},\qquad
w_k=\frac{2}{4k^2-1},\qquad c_1=\frac{\pi}{4}.
```

For example, one call occurs with probability $`2/3`$, and the probability of at least two calls is $`1/3`$. The mean is nonetheless infinite because the long-tail contributions accumulate harmonically. This is a resource statement, not a failure of almost-sure stopping.

## Reversible sampler with arbitrary garbage

The same harmonic bias can be made without requiring the black box to equal a clean rotation on every input. Start with $`|\psi\rangle=A|0\rangle`$, and set

```math
R_\psi=2|\psi\rangle\langle\psi|-I,\qquad
S_\Pi=I-2\Pi,\qquad G=R_\psi S_\Pi.
```

For $`0\lt p\lt 1`$, form the orthonormal vectors

```math
|b\rangle=\frac{(I-\Pi)|\psi\rangle}{\sqrt{1-p}},
\qquad |g\rangle=\frac{\Pi|\psi\rangle}{\sqrt p},
\qquad |\psi\rangle=\cos\theta|b\rangle+\sin\theta|g\rangle.
```

On their span, in the displayed order, the reflection product is the real rotation

```math
G\big|_{\mathrm{span}\{|b\rangle,|g\rangle\}}
=\begin{pmatrix}
\cos 2\theta &-\sin 2\theta\\
\sin 2\theta &\cos 2\theta
\end{pmatrix}.
```

Hence $`\operatorname{Re}\langle\psi|G^k|\psi\rangle=\cos(2k\theta)`$. At $`p=0`$ or $`p=1`$ the prepared state is an eigenvector of $`G`$ with eigenvalue respectively $`1`$ or $`-1`$, so the formula remains valid at both endpoints.

Prepare one control in $`|+\rangle`$. Apply controlled $`G^k`$ to the prepared state and measure the control in the X basis. Emit one for the minus result. The Hadamard-test probability is

```math
\frac{1-\operatorname{Re}\langle\psi|G^k|\psi\rangle}{2}
=\sin^2(k\theta).
```

As in the clean algorithm, choose $`k`$ using the same independent harmonic weights. This evaluates every harmonic, including both even and odd powers; measuring the success flag after ordinary Grover amplification from the prepared state alone would not produce this same sequence.

The implementation of controlled $`R_\psi`$ is an unconditional $`A^\dagger`$, then controlled known $`2|0\rangle\langle0|-I`$, then unconditional $`A`$. The transformations on the inactive control branch cancel exactly. Controlled $`S_\Pi`$ uses the known success reflection. Thus the precise primitive call count for $`k`$ Grover steps is one initial preparation plus $`k`$ forward and $`k`$ inverse calls, or $`2k+1`$ total. Both the inverse and known controlled reflections are explicit resources, and any unknown garbage is contained in the preparation register, not silently discarded between Grover steps.

The charged stage lengths, uniform bias, almost-sure termination, and asymptotic moment orders are unchanged up to constant factors under the charged mapping $`T=2K+1`$. The broad-interface converse restricts to the clean family and a known rank-one success projector; it continues to apply to arbitrary adaptive controlled access and inverses. The result therefore covers worst-case arbitrary completions under the specified reversible interface. It does not implement an arbitrary forward-only preparation oracle using free inversion.

For truncated finite-accuracy procedures, see [accuracy](accuracy.md).
