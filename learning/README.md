# From one cavity to a memory without a timestamp

A photon may arrive at any time within a known window. At the end of the window, a switch isolates the memory. A photon counter could reveal whether the excitation is still there. To tell whether a qubit survived, we have to ask what happened to its phase relative to a reference.

Start with the [30 milestones](MILESTONES.md) for the full route or work through the one-cavity calculation below. The [two-bin example](../science/example.md) gives a finite comparison before any large-window limit.

## Read the input and output equations

The starting point is Guofeng Zhang and Zhiyuan Dong, [*Linear quantum systems: a tutorial*](https://arxiv.org/abs/2205.04080v2), arXiv:2205.04080v2, 25 May 2022. The same passive equations describe both leakage from a cavity and the phase of a transmitted pulse. That connection lets us compute how much of the photon is inside at a chosen instant.

| Tutorial passage | Connection to this project |
| --- | --- |
| §7.1, p. 28 | Normalize a continuous-mode photon. A temporal envelope is a probability amplitude. |
| §2, Eqs. (32)–(33), pp. 8–9 | Set the additional drive to zero and the scattering matrix to the identity. Read the coupling and damping together. |
| §3, Definition 3.1 | Check that the active cascade decays freely. This makes its future release an isometric description of the memory. |
| §2, Eqs. (34)–(35), and §7.2, Theorem 7.1, Eq. (169) | Use one stable vacuum-initialized channel to follow a pulse through a fixed array. |

In the tutorial's equations take $`H=\Omega_-`$ and $`C=C_-`$. The input coefficient then becomes $`-C^\dagger`$. In the [one-excitation model](../science/model.md#receiver-and-resources), $`a`$ and $`b`$ denote transition amplitudes. For example a field annihilation operator between the one-photon ket and vacuum bra gives the envelope. Its mean in a one-photon state would be zero.

Equation (169) relates the incident and eventual outgoing pulses when the system stays coupled. Our calculation stops at zero. To connect the two, imagine leaving the array coupled after zero with no further input. Its future emitted norm squared equals the excitation probability at the switch. This identity follows from energy balance and stability in the [release argument](../science/cascade.md#one-port-and-one-scheduled-switch).

For the path code, solve a single channel for each basis input and superpose those amplitudes. There is one photon shared across paths. The product input of Eq. (168) with one photon in every channel would describe a different experiment.

## Worked exercise · The cost of arriving early

Take one resonant cavity with energy linewidth $`\kappa\gt0`$. Choose a rising pulse that ends at zero,

```math
f(t)=\sqrt{\kappa}\,e^{\kappa t/2}
\mathbf 1_{t\le0}.
```

How much is left at zero if the pulse ends $`\tau`$ earlier and the receiver keeps the same switch time?

**First check the units.** The integral of $`\kappa e^{\kappa t}`$ up to zero is one. The passive equation has amplitude decay rate $`\kappa/2`$. Starting from vacuum gives

```math
a(0)=-\sqrt{\kappa}\int_{-\infty}^{0}
e^{\kappa t/2} f(t+\tau)\,dt .
```

**Locate the end of the drive.** The integrand vanishes after $`-\tau`$. Substituting the pulse gives

```math
\begin{aligned}
a(0)&=-\kappa e^{\kappa\tau/2}
\int_{-\infty}^{-\tau}e^{\kappa t}\,dt\\
&=-e^{-\kappa\tau/2}.
\end{aligned}
```

**Read the probability.** Capture is $`e^{-\kappa\tau}`$. It is perfect at zero shift and falls to one half when the photon arrives $`(\ln 2)/\kappa`$ early. The remaining probability escaped through the same port before the switch.

The array uses many frequencies to move energy into delayed echoes. A growing delay margin keeps the first echo beyond the switch even for the earliest input. The [finite error estimate](../science/cascade.md#a-finite-error-bound-uniform-in-the-arrival) also accounts for the latest pulse, which can leave prompt energy inside.

## From energy to quantum information

Suppose a receiver catches every photon but measures the logical label and prepares the answer again. Applied to half of a Bell pair, this procedure leaves an equal mixture of the two matching basis states. Each has squared overlap one half with the Bell pair, so the mixture scores one half despite unit capture.

The project asks how close **any** receiver comes to the target, with every loss counted. The [upper bound](../science/converse.md) derives the joint mode and coupling cost, then tracks the single input direction at each frequency. The [construction](../science/cascade.md) realizes the resulting spectral allocation. The [decoder analysis](../science/decoding.md) explains why aligned paths can protect a full qudit and why a frequency measurement can attain the lower temporal score. These steps extend beyond the tutorial's steady-state response.

The [finite comparison](../science/example.md) uses a window only four pulse durations long and counts the modes on both paths together.

## One delay across two frequencies

Apply the tutorial's Eq. (169) separately to the path amplitudes. A displacement by $`s_j`$ contributes $`e^{i\omega s_j}`$ before the common response. Once the common factor is removed, two paths have relative phase $`e^{i\omega\delta}`$ with $`\delta=s_2-s_1`$. An unknown delay can give an unknown phase at one frequency. What changes if the same delay has to explain two frequencies?

Try this small game. Let $`-1\le\delta\le1`$. Choose either $`\omega=\pi/2`$ or $`\omega=\pi`$, possibly at random, and a qubit recovery channel for each choice. The adversary knows the strategy and picks one delay before the choice is realized. Take capture to be certain. This isolates the phase correction problem. The two frequencies in the game are mathematical probes, separate from the continuous, normalizable optical waveforms.

**Start with a decoder.** Use the lower frequency with probability $`2/3`$ and leave the qubit alone. Otherwise use the higher frequency and change the sign of its second path. Write $`x=\cos(\pi\delta/2)`$. The Bell overlaps of the two actions are $`(1+x)/2`$ and $`1-x^2`$. The result is

```math
\frac23+\frac{x(1-x)}3,\qquad 0\le x\le1.
```

At $`x=1/2`$ the score is $`3/4`$. Both endpoints lower it to $`2/3`$. A good intermediate delay can hide the worst case.

**Test any decoder.** Give equal probability to delays $`-1,0,1`$. The mean phase is $`1/3`$ at the lower frequency and $`-1/3`$ at the higher one. Each channel is a mixture of identity and a sign flip with weights $`2/3`$ and $`1/3`$ in some order. No recovery can score above $`2/3`$ on average. Indeed the two Bell inputs are orthogonal and their projectors sum to at most identity. For a trace-preserving qubit recovery $`\mathcal R`$ their recovered overlaps sum to at most

```math
\langle\Phi| I\otimes\mathcal R(I)|\Phi\rangle
=\mathrm{Tr}(\mathcal R(I))/2=1 .
```

Giving the adversary a different distribution at each frequency would let it choose equal signs of unit delay for the lower frequency and equal signs of half a unit for the higher one. Both mean phases would vanish and the prediction would be only $`1/2`$.

The [continuous theorem](../science/skew.md#one-array-for-the-entire-cube) uses the same idea. It also has to pay for opening each band and for writing the photon into the register. Follow the [half-pulse calculation](../science/skew-example.md) and run the [checks](../verification/README.md#differential-delay) to compare the design for capture with the design for entanglement.

## A pulse whose two halves cancel

Integrate the two halves of the proposed envelope before squaring. Why can the optimizer stop spending coupling near the carrier? Compare with adding the two powers after a measurement that identifies the half.

[Work through the argument](../science/zero-area.md) · [Check a finite case](../verification/check_zero_area.py)

<a name="cusp"></a>

## A power law at the coupling price

The intensity rises linearly from the price at the origin. If the skew bound doubles, what changes in the active frequency interval and in the integrated advantage?

**Solution.** The interval width and the typical excess intensity both shrink by a factor of four at the level of scaling. The local objective is quadratic in excess intensity. The integrated advantage therefore has sixth-power decay in skew.

[Full argument](../science/cusp.md) · [Check the calculation](../verification/check_cusp.py)
