# Connections and limits of the comparison

The [storage law](../science/model.md#the-storage-law) combines a worst-case delay, a finite register and a bound on total coupling. Several of its ingredients have close precedents. The comparisons below identify which conclusions need a separate argument in this model. A [BibTeX file](references.bib) gives the sources.

## From pulse matching to a fixed deadline

[Zhang and Dong](https://arxiv.org/abs/2205.04080v2) give the passive input–output equations and a tutorial on single-photon response. [Yamamoto and James](https://arxiv.org/abs/1403.1698) characterize pulse shapes for perfect writing through zero dynamics. A matched mode has a particular time origin. Here one design has to cover a continuum of displacements of the same code. A guarantee for a single matched pulse does not answer this question.

[You and colleagues](https://doi.org/10.1088/1674-1056/abfbd3) explicitly address photons of unknown timing and shape. Their scheme uses cavity electromagnetically induced transparency and state-selected spontaneous emission. Our receiver is restricted to passive coherent writing with no such emission resource. The output criterion asks what remains entangled with a reference.

[Nurdin](https://arxiv.org/abs/1003.3667) studies cascade synthesis. [Moiseev and colleagues](https://arxiv.org/abs/1708.05814) use a multiresonator memory interface and demonstrate echo storage. Equally spaced resonances and echoes are established tools. The [finite-array proof](../science/cascade.md) controls the residual phase of truncated grids, the sum of linewidths and the error of the entire echo train uniformly over arrival time.

[Churilov](https://arxiv.org/abs/2607.10704v3), Theorem 1 and Proposition 2, separates transfer to controlled channels from actual writing to a finite register. An unrestricted band contains infinitely many orthogonal input modes and defeats every fixed finite-rank write map. Here the admitted family consists of translations of fixed waveforms. The number of modes grows with the window. Our one-port network has unit-modulus scattering if left on forever. Its stored probability is the energy that would leave **after** the deadline.

## Spectral allocation has a classical counterpart

[Kipnis, Eldar and Goldsmith](https://arxiv.org/abs/1601.06421v5), Definition 1 and equations (25)–(26), characterize analog-to-digital distortion for sampled stationary Gaussian sources. For a compatible unit-variance real spectrum, take zero observation noise and set the spectral density in ordinary frequency to $`S_X(f)=g(2\pi f)`$. Their sampling rate is $`c`$. At a coding rate of $`\Gamma/(2\ln2)`$ bits per time unit their preserved variance $`1-D^\star`$ is exactly our scalar $`W`$. The conversion uses a base-two coding logarithm and the natural logarithm for the write budget. The same allocation expression works here for asymmetric complex spectra.

This identity concerns the objective. The Gaussian sampler uses coding and a mean-square criterion. The [write-map determinant](../science/converse.md) supplies the logarithmic cost for physical modes, and a stationary cavity cascade attains the bound even for the least favorable shift. No classical bitrate is assumed available to the receiver.

[Goel's preprint](https://hexagonmath.org/2612.01883v1), Theorems 4.1 and 5.1, gives a related unknown-arrival absorption problem with a frequency-weighted constraint and a logarithmic singular-value inequality for finite-time transmission into an RC load. The finite register here has a rank budget as well as a coupling cap. Its determinant identity follows directly from the passive propagator. The proof does not rely on the preprint.

## What a missing time reference erases

[Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0610030), Section II, explain how averaging over a missing reference frame can preserve information in multiplicity spaces. An aligned path label plays this role at a common frequency. On one port the frequency sector has only one dimension.

Time translations on the real line have no normalized uniform prior. Our [finite-circle comparison](../science/converse.md#a-second-bound-for-a-temporal-qudit) uses compact pulses and bounds the extra interval explicitly. The full proof uses Plancherel, the write resources and a [decoder](../science/decoding.md) that attains the worst-case bound. The [four-duration example](../science/example.md) instead solves a finite adjacent-slot problem and then restores every fractional shift.

## Differential delay and the path basis

[Brodsky, George, Antonelli and Shtaif](https://arxiv.org/abs/1011.5928) relate polarization concurrence to the temporal overlap of an entangled photon pair subject to differential group delay in one fiber. They also measure how the pump and channel bandwidths affect tolerance to that delay. [Antonelli, Shtaif and Brodsky](https://arxiv.org/abs/1101.5417) analyze two paths through dispersive fibers, including how the principal states of polarization affect the survival of entanglement. Their first-order model of splitting into orthogonal components with different delays motivates the fixed-axis transfer considered here.

Our [differential-delay model](../science/skew.md) stores one photon entangled with a reference. The decoder can use frequency in the retained memory. A single unknown vector of group delays acts across that frequency range, and carrier phases are calibrated. The minimax law optimizes the unconditional overlap over passive receivers with a deadline, a total linewidth and a mode count. The [unknown-axes extension](../science/skew.md#unknown-principal-axes) allows a fixed conjugation of the group delays. The [square-pulse calculation](../science/skew-example.md) compares allocations for capture and recovery and gives the leading advantage over a measure-and-prepare receiver at large skew in the known basis.

These comparisons delimit the claimed result. They do not establish exhaustive priority or performance for noisy implementations.
