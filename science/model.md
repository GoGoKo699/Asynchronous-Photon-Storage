# What counts as a stored qudit?

A receiver must be ready for a photon that might already have passed. It knows a time window and the code, but has no pilot pulse, herald or arrival record. At time zero it must work with its internal state alone. We ask two questions. How often is the photon there? How well can a decoder preserve its entanglement with a remote reference?

## The two encodings

Fix a logical dimension $`d`$ and use complex baseband envelopes in $`L^2(\mathbb R)`$, each zero for positive times. In a basis state $`j`$ the photon has one of the following mode functions. Extend the encoding linearly to superpositions.

| Encoding | Input in basis state $`j`$ | Supplied structure |
| --- | --- | --- |
| Temporal | $`f_j(t+\tau)`$ on one port | Fixed orthonormal envelopes |
| Path | $`e_j f(t+\tau)`$ on $`d`$ ports | A unit envelope and aligned path basis |

Here $`e_j`$ is the $`j`$th coordinate vector. The **same** shift $`0\le\tau\le T`$ acts on all components. The waveforms, including relative phases, are known. A larger $`\tau`$ means an earlier pulse. The logical basis, waveforms and number of ports stay fixed as the window grows. In particular, bin spacings cannot grow with the uncertainty. Write $`V_\tau`$ for the resulting isometry from the logical space to the incident one-photon space.

## Receiver and resources

The memory has at most $`n`$ oscillator modes in total, initially in vacuum. In the single-excitation sector a passive, lossless Markov receiver evolves by

```math
\begin{aligned}
\dot a &= A(t)a-C(t)^\dagger b,\\
A(t)&=-iH(t)-C(t)^\dagger C(t)/2,\\
b_{\rm out}&=b+C(t)a .
\end{aligned}
```

The column $`a`$ holds memory amplitudes, $`b`$ holds the incident port amplitudes, $`H=H^\dagger`$ and $`C`$ has one row per port. A known instantaneous unitary mixer on the ports can be absorbed into the choice of coupling and output basis. Controls are predetermined, locally integrable for the Hamiltonian and measurable for the coupling. At almost every writing time the **total energy linewidth** obeys

```math
\mathrm{Tr}(C^\dagger C)\le\Gamma .
```

A single cavity with linewidth $`\kappa`$ has field amplitude decay rate $`\kappa/2`$. The cap applies across all modes and ports, including simultaneous couplings. There is no independent Hamiltonian norm budget. Internal mixing may be fast. No additional delay line, bath record, feedback measurement, gain, preloaded excitation or side channel is available. The ideal model charges neither the switch nor operations on the frozen state.

At zero the receiver isolates the entire register. Its write map $`M:b\mapsto a(0)`$ is a contraction, since

```math
\frac{d}{dt}\|a\|^2
=\|b\|^2-\|b_{\rm out}\|^2 .
```

For pulses extending indefinitely into the past start with truncated inputs and take the norm limit. The contraction makes this prescription unique. Outgoing fields before zero are lost. On a one-photon input the joint final state is the superposition of a stored excitation with field vacuum and an escaped photon with memory vacuum. Tracing out the field therefore separates these alternatives.

## Two scores

Begin with $`|\Phi\rangle=d^{-1/2}\sum_j|j\rangle_R|j\rangle`$. The reference never enters the receiver. The capture probability for this input is

```math
P(\tau)=\frac1d\mathrm{Tr}
\left(V_\tau^\dagger M^\dagger M V_\tau\right).
```

The decoder may implement any fixed quantum channel on the stored one-excitation space. Memory vacuum must give a distinguishable erasure orthogonal to the target. This excludes credit for guessing after a loss. Let $`D_\ell`$ denote the decoder Kraus operators projected onto the logical output, so $`\sum_\ell D_\ell^\dagger D_\ell\le I`$. The score is the overlap of the unconditional decoded state with $`|\Phi\rangle`$.

```math
F_e(\tau)=\frac1{d^2}
\sum_\ell\left|\mathrm{Tr}(D_\ell M V_\tau)\right|^2.
```

This follows by contracting the two maximally entangled vectors in each branch. In particular $`F_e(\tau)\le P(\tau)`$. There is no division by survival probability. Each optimum below takes the supremum over allowed designs of the infimum over the entire shift interval. Capture and fidelity are optimized separately. The receiver and decoder never receive $`\tau`$.

## The storage law

Use $`F(\omega)=\int f(t)e^{-i\omega t}\,dt`$ in the Plancherel sense, with $`d\mu=d\omega/(2\pi)`$. Define the normalized energy density $`g`$ by

```math
g_{\rm time}=\frac1d\sum_j|F_j|^2,
\qquad g_{\rm path}=|F|^2 .
```

For a nonnegative integrable density $`g`$ define

```math
\begin{aligned}
W(g;c,\Gamma)&=\sup_{q\ge0}\int g(1-e^{-q})\,d\mu,\\
\mu\{q\gt0\}&\le c,\qquad \int q\,d\mu\le\Gamma .
\end{aligned}
```

The first constraint limits how much spectrum can be served. The second limits how strongly it can be coupled. Frequencies and rates use the same time unit. The allocation $`q`$ is dimensionless.

**Theorem.** Take $`T\to\infty`$ with $`n/T\to c\gt0`$ and fixed $`0\lt\Gamma\lt\infty`$. The limits of the optimal worst-case scores are as follows.

| Code | Capture | Entanglement fidelity |
| --- | --- | --- |
| Temporal | $`W(g_{\rm time};c,\Gamma)`$ | $`W(g_{\rm time};c,\Gamma)/d`$ |
| Path | $`W(g_{\rm path};c/d,\Gamma/d)`$ | Same as capture |

Both values can be approached with fixed cavity arrays followed by one scheduled switch. With $`d=1`$ the two tasks reduce to storing a known pulse of unknown timing. Unobserved random choices of design cannot beat the bounds because the same arrival average bounds every design.

The [upper bound](converse.md) covers predetermined time-dependent controls. The [cascade](cascade.md) and [decoder](decoding.md) prove attainability. The [example](example.md) gives a finite comparison. No hardware loss, detuning tolerance, circuit cost for decoding, or fidelity for a growing family of waveforms is included.

## Relaxing the common shift on paths

For a fixed $`D\ge0`$, replace $`e_j f(t+\tau)`$ by $`e_j f(t+\tau+s_j)`$ with $`s\in[0,D]^d`$ unknown. Keep relative carrier phases calibrated. The worst case now ranges over both $`\tau`$ and $`s`$, with the same vector $`s`$ at every frequency. The [differential-delay theorem](skew.md) derives the optimal score for known paths and a second formula for unknown principal axes. The two rows above describe the original common-shift problem. The [half-pulse example](skew-example.md) shows why capture alone can overstate the recoverable entanglement even for distinct paths.
