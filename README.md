# Asynchronous Photon Storage

**Can a receiver preserve a photon’s qubit without knowing when it arrived?**

A photon in an early time bin can look exactly like a later-bin photon sent sooner. A second aligned optical path changes the problem. Both path amplitudes experience the same delay, so their relative phase can survive even if the memory never identifies the arrival time.

**How closely must the paths be synchronized?** In the long-window limit for known paths with calibrated carrier phases, any fixed bound on the difference in arrival times leaves a strict advantage over measuring the photon and preparing a new state. For unit rectangular pulses we find how the advantage falls as timing uncertainty grows.

## When does the storage advantage decay exponentially?

With spare modes, the coupling price separates exponential decay of the path-storage advantage from inverse-skew decay, including a quadratic contact case.

[Read the argument](science/spectral-threshold.md) · [Check the example](verification/check_spectral_threshold.py)

Run `python3 verification/check_spectral_threshold.py` from the repository root.

## A four-duration test

Encode a single photon in two adjacent time bins or in two aligned paths. Each basis pulse is rectangular and lasts one unit of time. The shift can be anywhere from zero to four pulse durations. The score is the worst-case overlap with a maximally entangled reference. Losing the photon counts as an erasure.

| Encoding | Access | Entanglement fidelity |
| --- | --- | --- |
| Two time bins | Even the entire incident field | At most **57.208%** |
| Two aligned paths | 20 fixed cavities per path | Above **93.112%** |

The [finite result](science/example.md) compares an upper bound with a concrete receiver. Allow 40 memory modes and a total energy linewidth of 50 per pulse duration. The path receiver uses all 40 modes and a summed linewidth of 40. The temporal upper bound holds even if the receiver gets unlimited storage.

## The long-window law

Let $`T`$ be the arrival uncertainty, $`n/T\to c`$ the number of memory modes per unit time and $`\Gamma`$ the total energy linewidth available across all ports. The receiver starts in vacuum, writes passively and isolates its memory at time zero. It gets no timing reference for the incoming signal.

For a fixed code of dimension $`d`$ let $`g`$ be the average spectral energy density of its basis states. The [allocation rule](science/converse.md#solve-the-spectral-allocation) selects the highest-energy frequencies and spends more coupling where the signal is strongest. Denote the resulting capture score by $`W`$.

| Encoding | Optimal capture | Optimal entanglement fidelity |
| --- | --- | --- |
| Temporal modes on one port | $`W(g;c,\Gamma)`$ | $`W(g;c,\Gamma)/d`$ |
| Common pulse on aligned paths | $`W(g;c/d,\Gamma/d)`$ | Same as capture |

These are limiting worst-case values as $`T\to\infty`$. A [fixed cascade](science/cascade.md) of resonators attains them with a single scheduled switch. Predetermined time-varying controls cannot improve the limits. For temporal modes even a decoder that measures and prepares a fresh state can attain the limiting fidelity. With aligned paths, the [decoder](science/decoding.md) retains the qudit exactly on capture.

## Paths with different delays

Keep one common pulse and let each path arrive up to $`D`$ earlier than the unknown common schedule. Take the long-window limit first, holding $`D`$ fixed. [The optimal receiver](science/skew.md) uses identical arrays, resolves frequency on the frozen memory while preserving the path amplitudes, then chooses a path correction. It accounts for one delay per path across the whole spectrum.

For one photon in a unit rectangular pulse on two paths, set the total mode density to 2 and the total linewidth to 6 in pulse units. The [square-pulse calculation](science/skew-example.md) gives the following limiting worst-case scores, rounded to four decimals.

| Maximum path mismatch | Optimal capture | Optimal entanglement fidelity |
| --- | ---: | ---: |
| None | 0.7364 | 0.7364 |
| Quarter pulse | 0.7364 | 0.7079 |
| Half pulse | 0.7364 | **0.6318** |

At half a pulse the receiver still beats the separable ceiling of 0.5 even when the principal axes of the delay are unknown. With a known path basis the best measure-and-prepare score under these resources is 0.3682. For a unit box on $`d`$ known paths, mode density $`d`$ and linewidth $`3d`$, the [advantage over that strategy](science/skew-example.md#the-large-skew-limit) falls as $`C_d/D+o(1/D)`$ with a positive finite coefficient.

The model assumes ideal passive dynamics, fixed codewords, calibrated relative carrier phases and unrestricted decoding of the stored register. Arbitrary phase drift can erase the advantage. Internal loss and a delay bound growing together with the arrival window are outside the guarantees.

## A pulse whose two halves cancel

Changing the sign of half a rectangular pulse makes its time integral zero. At large differential delay the coherent advantage then falls exponentially fast, even with the best passive writer and joint decoder. The ordinary box loses that advantage only as the inverse delay. [Proof and example](science/zero-area.md)

## Read and reproduce

- [Scientific account](science/README.md) covers the model, proofs and scope.
- [Learning guide](learning/README.md) connects a quantum optics tutorial to the [30 milestones](learning/MILESTONES.md).
- [Related work](references/RELATED_WORK.md) compares pulse matching, spectral allocation and reference frames.
- [Verification](verification/README.md) explains the finite certificates, skew tests and optional numerical table.

Run the standard-library checks with Python 3.10 or later.

```sh
python3 verification/check.py
python3 verification/skew.py
```

## A power law at the coupling price

For spare modes at a price-level spectral cusp of order α between zero and two, the storage advantage decays as a power of the delay bound with exponent 2(2α+1)/(2−α).

[Derivation and scope](science/cusp.md) · [Worked example](learning/README.md#cusp) · [Finite check](verification/check_cusp.py)

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
