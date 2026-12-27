# What the stored photon can tell a decoder

A common time shift changes the phase at every frequency. On a single port, each frequency carries only one complex amplitude. On aligned paths, each frequency can carry a full vector of path amplitudes. This distinction determines the recovery fidelity even when the probability of catching the photon is high.

Use the [model's](model.md) all-trial overlap with the maximally entangled state. In both constructions, vacuum leads to an orthogonal erasure. Every other outcome contributes to the unconditional output. No measurement uses a timestamp for the arriving pulse.

## Decode a temporal code on one port

The code has fixed orthonormal envelopes $`f_1,\ldots,f_d`$. Let

```math
v(\omega)=(F_1(\omega),\ldots,F_d(\omega))^T,
\qquad g=\|v\|^2/d.
```

A logical vector $`x`$ produces the incident spectrum $`e^{i\omega\tau}v(\omega)^T x`$. Choose a [fixed cascade](cascade.md) using this $`g`$. Its frequency response and cavity settings are common to every codeword.

### A measurement on the frozen register

Let $`U_T`$ identify the occupied part of the memory with its hypothetical future free release. The [finite guard bound](cascade.md#a-finite-error-bound-uniform-in-the-arrival) uses $`s=(L-T)/2`$. The decoder applies the following measurement to the stored excitation.

Restrict the release to times later than $`s`$. On the retained part measure frequency with measure $`d\mu=d\omega/(2\pi)`$.
For outcome $`\omega`$, return the pure logical state with coefficient vector

```math
u(\omega)=\frac{\overline{v(\omega)}}{\|v(\omega)\|}.
```

On the complementary part, or when $`v(\omega)=0`$, return any fixed logical state.

This is a well-defined measurement on the finite register. Let $`K=\mathcal F P_{\gt s}U_T`$, where $`\mathcal F`$ denotes the unitary Fourier transform with the specified measures. The effect of a frequency set $`B`$ is $`K^\dagger\mathbf 1_B K`$. Its complement for the whole frequency axis is $`I-K^\dagger K\ge0`$. These effects and the preparations define a quantum channel on the excitation space. The release is a representation of its matrix elements. No part of the field lost before zero returns to the decoder.

### Control the fidelity uniformly

On $`J_j`$ define $`A_T=R_{j,T}(b_j-r_j)`$ using the cascade notation, and set $`A_T=0`$ outside the active bands. The echo component for codeword $`i`$ has spectrum

```math
e^{i\omega\tau} A_T(\omega) F_i(\omega).
```

Let $`w_i`$ be the actual gated spectrum produced from that codeword, including all losses in the write and the gate. Collect them in the column $`w=(w_i)_i`$. The finite guard estimate gives

```math
\begin{aligned}
\|w-e^{i\omega\tau}A_Tv\|_{L^2(d\mu)}
 &\le \sqrt d\,\varepsilon_T,\\
\varepsilon_T^2&=\frac1d\sum_i\delta_T(F_i)^2 .
\end{aligned}
```

Here the vector norm under the integral is Euclidean. The bound holds even at $`\tau=0`$ and $`\tau=T`$, and $`\varepsilon_T\to0`$ since the code is fixed.

For a maximally entangled input, the reference vector following a gated outcome is $`w(\omega)/\sqrt d`$, unnormalized relative to $`d\mu`$. Pairing it with the prepared state gives this contribution to the entanglement fidelity.

```math
F_{\mathrm{gate}}=\frac{1}{d^2}\int |u^T w|^2\,d\mu.
```

The transpose is essential. The target bra pairs equal basis indices, so the best preparation for a vector proportional to $`v`$ is its **complex conjugate**, normalized. Replacing $`w`$ by the ideal echo spectrum in this expression gives exactly

```math
\frac{1}{d^2}\int |A_T|^2\|v\|^2\,d\mu
=\frac{P_T(g)}{d}.
```

The triangle inequality for the scalar amplitude in $`L^2(d\mu)`$ bounds the change in square root by $`\varepsilon_T/\sqrt d`$. Dropping only nonnegative contributions from the remaining outcomes thus gives the finite guarantee

```math
F_e(\tau)\ge
\frac{1}{d}\left[\sqrt{P_T(g)}-\varepsilon_T\right]_+^2 .
```

The same norm estimate before the frequency measurement bounds capture for a maximally mixed logical input from below by the bracket squared, without the factor $`1/d`$. Take the long-window limit for each fixed profile and then approach the optimal profile. The [upper bound](converse.md) now gives the exact limiting optimum $`W(g;c,\Gamma)/d`$.

This decoder measures and prepares. Its output is separable from the reference. Saturating the limiting score in this way explains why a large capture probability alone gives no assurance that an arbitrary temporal qudit has survived. The argument concerns the worst arrival and a fixed code under growing timing uncertainty. It does not say that each fixed arrival induces an entanglement-breaking channel.

## Decode a common pulse on aligned paths

For $`d`$ distinguishable, mutually phase-aligned paths, each carries the same temporal envelope $`f`$. Use $`d`$ identical, independent copies of the cascade, each with at most $`\lfloor n/d\rfloor`$ modes and coupling budget $`\Gamma/d`$. This respects both global resource limits at every time.

Write $`a_\tau`$ for the single-array amplitude stored when a unit pulse arrives. A qudit with path coefficients $`x`$ maps in the one-excitation sector to

```math
\sum_i x_i |i\rangle_{\mathrm{path}}\otimes a_\tau .
```

The temporal factor is common even when the input is entangled with a reference. Tracing out the internal mode index returns the logical state exactly on capture. The resulting channel is an erasure channel with survival probability $`\|a_\tau\|^2`$ independent of $`x`$. Consequently its unconditional entanglement fidelity equals that probability. For the per-path array the finite guarantee is

```math
F_e(\tau)\ge
\left[\sqrt{P_T(|F|^2)}-\delta_T(F)\right]_+^2 .
```

On passage to the limit the [converse](converse.md) gives the matching value $`W(|F|^2;c/d,\Gamma/d)`$. Common arrival, matched arrays and a stable relative path phase are all used in this factorization. The [two-bin example](example.md) compares the two encodings with identical total budgets.

## When the paths do not share a waveform at the switch

With distinct offsets $`s_j`$ the internal factor becomes $`a_{\tau+s_j}`$ and can reveal the path. The [differential-delay decoder](skew.md#two-possible-path-corrections) resolves the frequency of the gated release jointly across the paths. It retains the path system and chooses a phase correction using this one outcome. No arrival record or access to the escaped field is required.
