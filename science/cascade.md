# A fixed receiver for the full arrival window

An array of equally spaced resonances produces delayed copies of band-filtered pulses. Choose the first delay slightly longer than the uncertainty window. Then even for the earliest pulse, the first echo emerges mostly after the deadline. The useful quantity is the energy in **all** the echoes, since the receiver keeps the complete internal state.

This page proves the scalar capture bound in the [model](model.md). The [decoder](decoding.md) uses the same construction on a qudit. The proof keeps the phase of the finite array, including its behavior near the ends of the selected frequency bands.

## Choose the frequencies and linewidths

Use the transform with kernel $`e^{-i\omega t}`$ and measure $`d\mu=d\omega/(2\pi)`$. For a unit pulse $`f`$ supported at nonpositive times, write $`F=\widehat f`$ and $`g=|F|^2`$. The input $`f(t+\tau)`$ ends by $`-\tau`$, with $`0\le\tau\le T`$. The receiver decouples at zero for every trial.

First choose a fixed allocation $`q`$ equal to $`q_j\gt0`$ on finitely many disjoint bounded open intervals $`J_j`$ and zero elsewhere. Leave strict slack in both resources.

```math
\sum_j\mu(J_j)\lt c,
\qquad
\sum_j q_j\mu(J_j)\lt\Gamma.
```

In fixed time units choose $`L=T+\sqrt T`$. The proof only needs $`L/T\to1`$ and $`L-T\to\infty`$. For a fixed offset $`0\le\beta\lt1`$ place a cavity at each grid point in an active interval, with **energy** linewidth $`\kappa_k`$.

```math
\omega_k=\frac{2\pi(k+\beta)}{L}\in J_j,
\qquad \kappa_k=\frac{q_j}{L}.
```

The number in band $`j`$ is $`L\mu(J_j)+O(1)`$. Since $`n/T\to c`$, this array uses at most $`n`$ modes and total linewidth at most $`\Gamma`$ for all sufficiently large $`T`$. Unused modes stay in vacuum.

## One port and one scheduled switch

Cascade the cavities with zero propagation time. The output $`b_{k+1}`$ of each cavity drives the next one, where successive indices here refer to the chosen order.

```math
\begin{aligned}
\dot a_k&=(i\omega_k-\kappa_k/2)a_k
   -\sqrt{\kappa_k}\,b_k,\\
b_{k+1}&=b_k+\sqrt{\kappa_k}\,a_k .
\end{aligned}
```

Eliminating the intermediate fields gives the coupling row $`C_k=\sqrt{\kappa_k}`$. The generator $`A`$ has the displayed diagonal and entries $`-\sqrt{\kappa_k\kappa_l}`$ for $`l\lt k`$, zero above the diagonal. Hence

```math
A+A^\dagger=-C^\dagger C,
\qquad
\mathrm{Tr}(C^\dagger C)=\sum_k\kappa_k.
```

The Hamiltonian is the Hermitian matrix $`i(A-A^\dagger)/2`$. All active eigenvalues have strictly negative real part. No delay line or auxiliary storage is hidden in this description. The [background](../references/RELATED_WORK.md) places the cascade and the use of echoes in context.

For analysis, continue the array after zero with vacuum input and the same coupling. The free release of an active state $`a`$ at zero is

```math
(U_T a)(t)=\mathbf{1}_{t\gt0}Ce^{At}a.
```

This is an isometry. Integrate the derivative of $`\|e^{At}a\|^2`$, which equals $`-\|Ce^{At}a\|^2`$, and use stability. Therefore the energy of the continued output after zero equals the probability stored at zero. Only this **future** part represents the frozen memory. The escaped field is unavailable.

## Factor out the rapidly varying phase

With the array left coupled, the full output spectrum is $`e^{i\omega\tau} B_T(\omega)F(\omega)`$. Solving the single-cavity equation and multiplying gives the unit-modulus response

```math
B_T(\omega)=\prod_{k\,\mathrm{active}}
\frac{\omega-\omega_k+i\kappa_k/2}
     {\omega-\omega_k-i\kappa_k/2}.
```

For each $`j`$ compare with an infinite grid of identical linewidth $`q_j/L`$. This grid is an identity for evaluating the phase. Only the finite product is built. Put

```math
r_j=e^{-q_j/2},
\qquad z=e^{-i\omega L+2\pi i\beta}.
```

The symmetrically paired product over all integers equals

```math
\begin{aligned}
b_j(\omega)
&=\frac{\sin(x+i q_j/4)}{\sin(x-i q_j/4)}
=\frac{r_j-z}{1-r_jz},\\
x&=\omega L/2-\pi\beta.
\end{aligned}
```

Indeed, pairing indices $`k`$ and $`-k`$ gives the ratio of the factors in Euler's product for the two sines, including the ratio of their linear terms from $`k=0`$. On $`J_j`$ define $`R_{j,T}=B_T/b_j`$. On the exterior $`J_0`$ of the closed bands set $`R_{0,T}=B_T`$. Endpoints have measure zero.

**Why the residual phase is harmless.** Each $`R_{j,T}`$ has modulus one and uniformly bounded derivative on every compact subset of its region. In fact a factor of linewidth $`\kappa`$ centered at $`u`$ has logarithmic derivative

```math
\frac{-i\kappa}{(\omega-u)^2+\kappa^2/4}.
```

On a compact subset of $`J_j`$ at distance $`h\gt0`$ from the complement, the matching factors cancel exactly. The other active bands contribute at most $`\Gamma/h^2`$. The removed infinite-grid factors contribute at most

```math
\frac{2q_j}{L}
\sum_{m=0}^\infty\frac{1}{(h+2\pi m/L)^2}
\le \frac{2q_j}{Lh^2}+\frac{q_j}{\pi h}.
```

This absolutely convergent bound also justifies differentiating the paired tail. On the exterior only the active-band estimate is needed.

Define $`h_{j,T}`$ by its spectrum $`\mathbf{1}_{J_j}R_{j,T}F`$, including $`j=0`$. The preceding derivative bound implies uniform control of the tails in time.

```math
\lim_{s\to\infty}\sup_{T\ge T_0}
\|\mathbf{1}_{|t|\ge s}h_{j,T}\|_2=0.
```

Here $`T_0`$ is large enough for the resource bounds. To see this, approximate the restricted spectrum in $`L^2(d\mu)`$ by a smooth function supported on a compact subset of its region. The multiplier preserves the approximation error. For the approximant the derivative of the product is uniformly square integrable, so Plancherel bounds the time-weighted norm $`\|t h_{j,T}\|_2`$ of that approximant uniformly. Its tail norm is at most this bound divided by $`s`$. Now send the approximation error to zero. This argument permits spectral weight arbitrarily near a band edge.

## Keep all delayed copies

Set $`r_0=1`$. The direct term $`D_T=\sum_{j\ge0}r_j h_{j,T}`$ has energy $`\int g e^{-q}d\mu`$. Expanding the geometric series in $`b_j`$ gives the echo coefficients and the unshifted echo waveform

```math
\begin{aligned}
a_{jm}&=-(1-r_j^2)r_j^{m-1}e^{2\pi i m\beta},\\
E_T(t)&=\sum_{j\ge1}\sum_{m\ge1}
a_{jm} h_{j,T}(t-mL).
\end{aligned}
```

The sum of the absolute coefficients in band $`j`$ is $`1+r_j`$, so this series converges absolutely in $`L^2`$. The full continued output for arrival $`\tau`$ is exactly

```math
y_{T,\tau}(t)=D_T(t+\tau)+E_T(t+\tau).
```

The total echo energy has the following finite expression.

```math
\begin{aligned}
P_T(g)&=\|E_T\|_2^2\\
&=\sum_{j\ge1}\int_{J_j}|b_j-r_j|^2g\,d\mu .
\end{aligned}
```

Its limit is $`\int g(1-e^{-q})d\mu`$. Indeed, distinct bands are orthogonal. In one band the diagonal terms sum to $`\sum_m |a_{jm}|^2=1-r_j^2`$. Every off-diagonal term integrates $`g\mathbf{1}_{J_j}`$ against a nonzero harmonic of $`L\omega`$ and vanishes by the Riemann–Lebesgue lemma. Absolute summability permits passage to the limit. At finite $`T`$ the echoes can interfere. Their separate energy need not equal the physical capture probability.

## A finite error bound uniform in the arrival

Let $`s=(L-T)/2`$. Write $`P_{\gt s}`$ for restriction to $`t\gt s`$ with zero extension, and similarly for other time cuts. Define

```math
\begin{aligned}
\delta_T(F)={}&\|P_{\gt s}D_T\|_2\\
&+\sum_{j\ge1}(1+r_j)
\|P_{\le -s}h_{j,T}\|_2.
\end{aligned}
```

The uniform tail estimate gives $`\delta_T(F)\to0`$. For every $`0\le\tau\le T`$,

```math
\|P_{\gt s}y_{T,\tau}-E_T(\cdot+\tau)\|_2
\le \delta_T(F).
```

The direct tail starts at $`s+\tau\ge s`$. The omitted part of each echo ends in its own time coordinates at $`s+\tau-mL\le -s`$. This explains why a guard that grows in time matters even when its fractional cost tends to zero.

Since $`s\gt0`$, the gated release belongs entirely to the stored state. The probability of capture at every arrival is at least

```math
\left[\sqrt{P_T(g)}-\delta_T(F)\right]_+^2 .
```

For the earliest arrival $`\tau=T`$ the same norm estimate holds with the gate moved to zero for $`T\ge s`$. The direct tail then begins at $`T`$ and the first omitted echo ends at $`-2s`$. Thus the worst capture tends to the stated integral for this allocation. Equivalently, the earliest arrival minimizes capture because after the pulse ends a passive array can only lose energy.

## Approach the optimal allocation

The [spectral bound](converse.md) allows measurable allocations. Fixed step profiles with slack suffice to approach the same supremum. To see this, truncate the active set to a bounded interval and cap $`q`$ at a finite height. Dominated convergence controls the lost score. If necessary trim a set of arbitrarily small positive measure from the support to leave mode slack, then scale $`q`$ down slightly to leave coupling slack. Absolute continuity of the integral of $`g`$ controls the trimming cost.

Round the remaining bounded values down on a fine grid. Approximate each positive level set in measure by a finite union of intervals. Subdivide at their endpoints and resolve overlaps in a fixed order. All changes occur in the union of the symmetric differences, up to endpoints. This keeps both costs within the slack and changes the score arbitrarily little. The zero allocation needs no cavities.

First take $`T\to\infty`$ for any one such profile, then let its gap to the optimum vanish. This proves attainment of $`W(g;c,\Gamma)`$ in the limit, with no smoothness or bandwidth assumption on the fixed pulse. The same energy and tail estimates hold for each member of a fixed finite list, as used in [decoding the stored photon](decoding.md).
