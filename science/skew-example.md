# How much timing mismatch can the paths tolerate?

Use one rectangular photon of unit duration spread across paths. The common arrival is unknown and each path may advance by an additional amount between zero and $`D`$. Carrier phases are calibrated. In the [differential-delay model](skew.md), the long-window optimum remains above the separable overlap ceiling of one half for two paths with up to half a pulse of relative delay.

The numbers below use a **growing** window and different budgets from the [40-cavity comparison](example.md). All scores count losses.

## Two paths and half a pulse

Take $`d=2`$, $`n/T\to2`$, $`\Gamma=6`$ and $`f=\mathbf 1_{[-1,0]}`$. For $`0\le D\le1/2`$, write

```math
\begin{aligned}
g(\omega)&=\mathrm{sinc}^2(\omega/2),\\
h(\omega)&=g(\omega)\cos^2(\omega D/2),\\
\langle u\rangle&=\frac1\pi\int_0^\pi u(\omega)\,d\omega ,
\end{aligned}
```

where $`\mathrm{sinc}(x)=\sin(x)/x`$ with the continuous value at zero. The exact optimal limiting fidelity in both the known-basis and unknown-principal-axes models is

```math
V(D)=\langle h\rangle-\exp(\langle\ln h\rangle-3).
```

| Maximum skew in pulse durations | Worst-case entanglement fidelity |
| ---: | ---: |
| 0 | 0.73642103 |
| 1/4 | 0.70791679 |
| 1/2 | 0.63182488 |

Values are rounded. Each row uses its own optimal design. For known paths the maximum capture in every row is about 0.73642103. The best measure-and-prepare score is about 0.36821051.

### Identify the useful band

For an upper bound let the adversary give equal weight to $`(D,0)`$ and $`(0,D)`$ in the known basis. This remains a permitted choice when the axes are unknown. By the [spectral bound](skew.md#exact-limiting-fidelity), the effective weight is

```math
h_*(\omega)=g(\omega)\frac{1+|\cos(\omega D)|}{2}.
```

The absolute value matters outside the central band. On $`[0,\pi]`$ this weight equals $`h`$ and decreases. Its value at $`\pi`$ is at least $`2/\pi^2`$. We check that no outer band has a larger weight than this boundary value.

- On $`[\pi,2\pi]`$ while the cosine remains nonnegative, the weight keeps decreasing.
- Where the cosine becomes negative on that interval, $`h_*=g\sin^2(\omega D/2)\le g\sin^2(\omega/4)`$. The envelope at $`\pi`$ is $`2/\pi^2`$. It decreases thereafter up to $`2\pi`$. Indeed its logarithmic derivative is

```math
\cot(\omega/2)-2/\omega+\tfrac12\cot(\omega/4).
```

This derivative is negative at $`\pi`$ and strictly decreasing. The first two terms decrease together since $`\sin(\omega/2)\lt\omega/2`$, and the last term decreases separately.

- Above $`2\pi`$ we have $`h_*\le4/\omega^2\le1/\pi^2`$.

By evenness the largest values occupy $`[-\pi,\pi]`$ up to null sets at the allowed measure one. The coupling price

```math
\eta=\exp(\langle\ln h\rangle-3)
\le e^{-3}\lt h(\pi)
```

gives strength $`q=\ln(h/\eta)`$ throughout that band and zero elsewhere. Its integral against $`d\mu=d\omega/(2\pi)`$ is three, the linewidth per path. This proves the stated upper bound by the [allocation rule](converse.md#solve-the-spectral-allocation).

### Attain the bound with no phase correction

Use this profile in the [two identical arrays](skew.md#two-possible-path-corrections), taking the usual slack approximation first. On the selected band every possible difference $`\delta=s_1-s_2`$ satisfies $`|\omega\delta|\le\pi/2`$. Leaving the path qubit unchanged after the frequency measurement gives the factor

```math
\cos^2(\omega\delta/2)\ge\cos^2(\omega D/2).
```

Equality holds at either extreme delay. Taking the trace is invariant under conjugation by a fixed change of principal axes, so this receiver also handles the unknown axes. Integrating gives the matching score.

The advantage over one half does not rely on numerical quadrature. On this band, $`\sin x\ge x-x^3/6`$ for $`0\le x\le\pi/2`$ and $`\sin x\le x`$ give

```math
h\ge (1-\omega^2/12)(1-\omega^2/16).
```

Both factors are positive. Thus

```math
V(D)\ge1-\frac{7\pi^2}{144}+\frac{\pi^4}{960}-e^{-3}
\gt\frac12 .
```

**Why recalculate the linewidths?** At $`D=1/2`$, using the zero-skew allocation with the same identity correction gives about 0.63123476. The skew-aware profile does strictly better. The two profiles differ because $`h/g`$ varies within the band and the objective is strictly concave in strength there. The optimal bandwidth is unchanged in this example.

## The large-skew limit

Now take any fixed $`d\ge2`$ with known path basis, the same unit box, $`n/T\to d`$ and $`\Gamma=3d`$. The optimization is still over the full continuum of offsets. First take the long-window limit for each $`D`$, then send $`D\to\infty`$.

The limiting advantage above measuring and preparing has the expansion

```math
V(D)-\frac{W(g)}d=\frac{C_d}{D}+o(D^{-1}),
\qquad 0\lt C_d\lt\infty.
```

Here $`W`$ uses per-path resources $`(1,3)`$. The following variational formula identifies the coefficient. Its minimization is independent of $`D`$.

Put $`B=g/d`$. The baseline optimal profile $`q_0`$ is $`\ln(B/\eta_0)`$ on $`[-\pi,\pi]`$ and zero elsewhere. Its price is

```math
\eta_0=\exp(\langle\ln B\rangle-3)
=\frac{e^{-1}}{\pi^2 d}.
```

For the last equality, $`\langle\ln g\rangle=2-2\ln\pi`$. One obtains this by integrating $`\ln(\omega/2)`$ directly and using $`\int_0^{\pi/2}\ln\sin x\,dx=-(\pi/2)\ln2`$. The latter follows by adding the equal integral of $`\ln\cos x`$ and applying the double-angle identity.

Take exchangeable laws $`\nu`$ on the **unit** cube and write

```math
x_\nu(t)=\kappa(\mathbb E_\nu\cos(t(s_1-s_2))).
```

Scaling the offsets by $`D`$ gives the effective weight $`B(\omega)(1+x_\nu(D\omega))`$. With the same $`\kappa`$ as in the [theorem](skew.md#exact-limiting-fidelity),

```math
\begin{aligned}
J(x)&=x/d-\eta_0\ln(1+x),\\
C_d&=\min_\nu \int_{\mathbb R}
J(x_\nu(t))\,\frac{dt}{2\pi}.
\end{aligned}
```

The cost is at least $`(1/d-\eta_0)x`$ for $`x\ge0`$. On $`|t|\le1`$ every allowed law has correlation at least $`\cos(1)\gt0`$, giving a uniform positive lower bound. Independent uniform coordinates yield $`x_\nu(t)=(d-1)\mathrm{sinc}^2(t/2)`$, which is integrable. Compactness and Fatou's lemma give a minimizer.

### Upper bound from the baseline prices

Use the [dual price function](converse.md#solve-the-spectral-allocation) $`\Psi_{\eta_0}`$ and set

```math
\theta=\Psi_{\eta_0}(B(\pi)),\qquad
L(y)=[\Psi_{\eta_0}(y)-\theta]_+ .
```

For the baseline these two prices give equality. Use them again for the perturbed weight with a minimizing law for $`C_d`$. Subtract the baseline, multiply by $`D`$ and change variables to $`t=D\omega`$. The result is bounded above by the integral against $`dt/(2\pi)`$ of

```math
L(B(t/D)(1+x_\nu(t)))-L(B(t/D)).
```

At fixed $`t`$ the baseline tends to $`1/d`$, strictly above the cutoff $`B(\pi)`$. The difference tends to $`J(x_\nu(t))`$. It is dominated by $`x_\nu(t)/d`$ since $`L`$ is 1-Lipschitz and $`B\le 1/d`$. This is integrable for a minimizing law by the lower bound on $`J`$. Dominated convergence gives the upper coefficient.

### Lower bound with both costs paid

Along a sequence realizing the lower limit, choose minimizing rescaled laws $`\nu_D`$ for $`V(D)`$. Pass to a subsequence converging weakly to $`\nu`$. Write $`x=x_{\nu_D}(D\omega)`$. For fixed $`A\gt0`$ add $`\ln(1+x)`$ to $`q_0`$ on $`|\omega|\le A/D`$. The extra integrated strength is

```math
I=\int_{|\omega|\le A/D}\ln(1+x)\,d\mu
=O(A/D).
```

Take back this amount by subtracting $`I/\mu(E)`$ from $`q_0`$ on a fixed interval $`E`$ strictly inside $`(0,\pi)`$. For large $`D`$ the two intervals are disjoint and the original strength is bounded away from zero on $`E`$. The modified profile has exactly the original costs.

In the narrow window the gain over the original baseline integrand is exactly $`Bx`$, since increasing $`q`$ cancels the factor $`1+x`$ in the exponential loss. Elsewhere the new weight is at least $`B`$. The only possible deficit is bounded by

```math
\eta_0\mu(E)(e^{I/\mu(E)}-1)
=\eta_0 I+O(I^2),
```

using $`B e^{-q_0}=\eta_0`$ on $`E`$. Multiply the net gain by $`D`$. Weak convergence gives pointwise convergence of $`x_{\nu_D}(t)`$, bounded by $`d-1`$. Bounded convergence on $`[-A,A]`$ therefore gives a lower coefficient of at least

```math
\int_{-A}^A J(x_\nu(t))\,\frac{dt}{2\pi}.
```

Let $`A\to\infty`$ by monotone convergence and use the minimum defining $`C_d`$. This matches the upper bound.

The narrow central band is where even large unknown delays preserve some coherence. Its width shrinks inversely with the uncertainty. The price term in $`J`$ accounts for the linewidth moved there from other frequencies. The result leaves simultaneous growth of the arrival window and the relative delay unresolved.

[General theorem](skew.md) · [Numerical checks](../verification/README.md#differential-delay) · [Proof guide](README.md)
