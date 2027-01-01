# What survives an unknown delay?

Start with the [four-duration comparison](example.md) for a concrete distinction. At the same shift, two adjacent bins are perfectly distinguishable. Across shifts, the two logical alternatives can become identical. A receiver judged by photon counts can miss this ambiguity completely.

## When does the storage advantage decay exponentially?

With spare modes, the coupling price separates exponential decay of the path-storage advantage from inverse-skew decay, including a quadratic contact case.

[Read the argument](spectral-threshold.md) · [Check the example](../verification/check_spectral_threshold.py)

## Follow the proof

1. [Model and theorem](model.md) defines a deadline, a fixed code and a total coupling budget. The reference qudit makes coherence observable.
2. [Upper bounds](converse.md) uses the finite write map twice. Its singular values price capture, and the incident amplitude at each frequency limits the recovery of entanglement.
3. [An attaining cascade](cascade.md) places cavities on a frequency grid. Their collective phase produces a sequence of echoes. A growing guard interval keeps the first echo past the switch even for the earliest pulse.
4. [Decoding](decoding.md) turns the future free release into a mathematical representation of the stored excitation. The temporal decoder reads a frequency. The path decoder discards a common mode index.
5. [Finite and asymptotic examples](example.md) compare identical spectra. The [verification notes](../verification/README.md) give separate arithmetic checks for the field bound and the cavity design.
6. [Different path delays](skew.md) allow each path to arrive earlier by its own fixed, unknown offset. A common law over offsets and two path corrections determine the minimax score. A separate calculation handles unknown principal axes.
7. [A square pulse under skew](skew-example.md) gives a closed expression up to half a pulse of mismatch. At large skew it identifies the leading loss of the advantage over measuring and preparing.

## How to interpret the optimum

The upper bounds apply to every receiver in the [stated class](model.md#receiver-and-resources), including receivers whose settings vary throughout the window. The attaining arrays may depend on the window and the known code. Their parameters stay fixed during writing. This is an asymptotic design statement. The exact optimum for a specified finite mode count and coupling remains open in general.

The relevant resource for quantum information is the dimension that remains distinguishable **at a common frequency**. A single spatial port supplies one amplitude there. Aligned paths supply a vector. Unequal arrival times rotate the components by frequency-dependent phases. The receiver can still exploit the fact that each delay is shared across all frequencies. The reference-frame interpretation and the classical counterpart of the allocation are described in [related work](../references/RELATED_WORK.md).

[Project overview](../README.md) · [Learning guide](../learning/README.md)

## [A power law at the coupling price](cusp.md)

For spare modes at a price-level spectral cusp of order α between zero and two, the storage advantage decays as a power of the delay bound with exponent 2(2α+1)/(2−α).
