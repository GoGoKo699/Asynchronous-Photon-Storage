# Thirty milestones for asynchronous photon storage

The first ten milestones connect a single pulse to the complete timing problem. The next twenty trace the upper bound, construct a receiver that meets it, test the difference between two physical encodings and derive the tolerance to differential delays. The second phase is longer because an energy calculation alone cannot establish the quantum claim.

The [reading guide](README.md) connects Zhang and Dong's [*Linear quantum systems: a tutorial*](https://arxiv.org/abs/2205.04080v2) to the project. Section references to the tutorial below use that version. The [scientific account](../science/model.md) supplies the statements and proofs.

## Phase 1 · Background and preliminaries

### M01 · What does one photon look like in time?

A pulse has a complex amplitude. Normalize its squared modulus over time and explain how two pulses with identical intensity can differ in phase. This identifies the object a receiver must preserve.

No prerequisites within this map. Read tutorial §7.1 and [the two encodings](../science/model.md#the-two-encodings).

### M02 · Which way does the pulse move?

Locate a unit box before and after replacing $`t`$ by $`t+\tau`$. Show why a larger shift gives the receiver more time to lose an excitation before the switch. This fixes the sign of the timing uncertainty.

Builds on M01. See the [two-bin example](../science/example.md).

### M03 · Where does the logical label live?

Compare orthogonal pulses on one port with one pulse on orthogonal paths. Write down both superpositions and count a single photon in each. This separates field channels from photon number.

Builds on M01 and M02. Read tutorial §7.1 and [the two encodings](../science/model.md#the-two-encodings).

### M04 · How does a cavity exchange an excitation with a field?

Identify the drive, leakage and detuning terms of a single passive mode. Explain why the amplitude decays at half the energy linewidth. This sets the physical units of the coupling budget.

Builds on M01. Read tutorial §2, Eqs. (32)–(33), and [the receiver model](../science/model.md#receiver-and-resources).

### M05 · What can be recovered at the switch?

Differentiate the squared internal norm and identify the incoming and outgoing fluxes. Integrating this balance makes the write map a contraction and locates the information lost before zero.

Builds on M02 and M04. See tutorial §2, Eq. (33), and [the receiver model](../science/model.md#receiver-and-resources).

### M06 · When does a free release reveal the complete stored state?

Use decay of every active mode to show that the future output carries the entire internal norm. This turns a question about a register into a question about a waveform.

Builds on M05. Read tutorial §3, Definition 3.1, and [the release isometry](../science/cascade.md#one-port-and-one-scheduled-switch).

### M07 · How can a lossless phase response delay a pulse?

Connect linear spectral phase to translation in time. Explain how a response of unit modulus can redistribute energy across the deadline while preserving the total.

Builds on M02 and M06. Read tutorial §2, Eqs. (34)–(35), and §7.2, Eq. (169) for one channel, alongside [the cascade response](../science/cascade.md#factor-out-the-rapidly-varying-phase).

### M08 · What does catching a photon fail to certify?

Compare preserving half of an entangled pair with measuring its basis label and preparing that label again. Both can return a photon every time. Only the first keeps the full coherence.

Builds on M03 and M05. See [the two scores](../science/model.md#two-scores).

### M09 · What do the mode count and coupling cap buy?

Count the oscillators across all paths and add their energy linewidths. Explain why many narrow resonances and a few broad ones can have the same summed linewidth but different mode costs.

Builds on M04 and M07. See [the array design](../science/cascade.md#choose-the-frequencies-and-linewidths).

### M10 · What exactly must an asynchronous receiver guarantee?

State the optimization in order. Fix the code, choose the receiver and decoder, then take their least favorable common shift. For path mismatch, choose the worst vector of extra delays at the same time. Explain which quantities scale with the window and why erasures remain in the fidelity. This joins the physical and information constraints.

Builds on M03, M05, M08 and M09. See [the storage law](../science/model.md#the-storage-law).

## Phase 2 · Narrative and innovation

### M11 · How does a finite write interval limit capture?

Integrate the driven evolution and differentiate the propagator in its starting time. Identify the missing part of the write Gramian with the surviving homogeneous motion. This converts passivity into a matrix identity.

Builds on M05 and M10. See [the finite write budget](../science/converse.md#the-finite-write-budget).

### M12 · Why is near-perfect capture expensive?

Take the determinant of the missing part and explain why a capture probability $`p`$ costs $`-\ln(1-p)`$. Test the normalization with two successive noncommuting couplings. The logarithm accounts for the increasing price of suppressing the last leakage.

Builds on M11. See [the budget proof](../science/converse.md#the-finite-write-budget) and [the two-mode check](../verification/README.md#two-independent-checks-of-the-model).

### M13 · How many modes can claim the same frequency?

Project a windowed tone onto the orthonormal input modes of the write map. Use Bessel's inequality to bound their summed spectral weights and explain the port normalization. This prevents double counting.

Builds on M03, M07 and M11. See [the spectral weights](../science/converse.md#average-a-shift-to-bound-the-worst-shift).

### M14 · Why can an average bound an adversarial arrival?

Replace the worst capture by an upper bound from the uniform average. Extend a nonnegative correlation integral and apply Plancherel in the shift. This connects frequency weights to the physical objective.

Builds on M10 and M13. See [the shift average](../science/converse.md#average-a-shift-to-bound-the-worst-shift).

### M15 · Where does the temporal fidelity lose a factor of dimension?

At a fixed frequency track the single complex input direction through the decoder trace. Recover the factor $`1/d`$ and explain independently how averaging translations on a finite circle destroys coherences between distinct frequencies.

Builds on M08 and M14. See [the temporal bound](../science/converse.md#a-second-bound-for-a-temporal-qudit).

### M16 · Which frequencies deserve coupling?

Derive the logarithmic allocation on a highest-density set and distinguish the price of opening bandwidth from the price of increasing its coupling. Explain how to handle equal spectral densities at the cutoff.

Builds on M09, M12 and M14. See [the spectral optimization](../science/converse.md#solve-the-spectral-allocation).

### M17 · Does the upper bound survive a pulse with a long tail?

Truncate the columns, control the omitted norm uniformly over shifts, and take the large-window limit first. This extends the converse to fixed square-integrable envelopes without requiring the truncated columns to remain orthogonal.

Builds on M15 and M16. See [removal of the truncation](../science/converse.md#remove-the-truncation).

### M18 · How can hardware implement an allocation?

Put one cavity at each selected grid frequency. Derive the linewidth from the allocated strength and verify the total mode and coupling costs, including slack for rounding.

Builds on M09 and M16. See [the frequency grid](../science/cascade.md#choose-the-frequencies-and-linewidths).

### M19 · Why can one port drive a stable array?

Eliminate the intermediate fields in cascade order. Check the triangular generator, its decay rates and the sum of the energy linewidths. This verifies that the proposed construction is an allowed receiver.

Builds on M04, M06 and M18. See tutorial §2, Eq. (33), and [the cascade equations](../science/cascade.md#one-port-and-one-scheduled-switch).

### M20 · Where do the repeated delays come from?

Pair opposite grid indices in the ideal lattice product and identify the exponential for one full delay. Distinguish this mathematical identity from the finite number of cavities actually built.

Builds on M07 and M19. See [the phase factorization](../science/cascade.md#factor-out-the-rapidly-varying-phase).

### M21 · What happens at the edges of a finite band?

Cancel matching factors in the phase ratio. Use its derivative bound away from the edges and smooth approximation inside each region to control time tails. This justifies using the ideal lattice to analyze a finite device.

Builds on M20. See [the residual phase estimate](../science/cascade.md#factor-out-the-rapidly-varying-phase).

### M22 · How much energy do all the echoes carry?

Sum the squared echo coefficients and account for the cross terms at finite delay. Explain why the integrated cross terms vanish as the delay grows. This produces the capture weight in the spectral optimization.

Builds on M16 and M20. See [the echo expansion](../science/cascade.md#keep-all-delayed-copies).

### M23 · How does one switch cover both endpoints?

Place a time cut halfway through the extra delay. Track the latest direct pulse and earliest first echo relative to that cut. Use the uniform tail error to turn the energy calculation into a worst-arrival guarantee.

Builds on M02, M21 and M22. See [the finite error bound](../science/cascade.md#a-finite-error-bound-uniform-in-the-arrival).

### M24 · Can a fixed cascade reach the general upper bound?

Approximate a measurable allocation by finitely many constant bands with budget slack. Explain why one first grows the window for each profile. This closes the scalar optimization against time-dependent receivers.

Builds on M17, M18 and M23. See [the allocation limit](../science/cascade.md#approach-the-optimal-allocation).

### M25 · What can the temporal decoder learn from a stored echo?

Pull a gated frequency measurement back through the release isometry. Determine which vector needs complex conjugation, then relate the gate error to the unconditioned reference overlap. This matches the one-port upper bound with a measure-and-prepare decoder.

Builds on M06, M15, M23 and M24. See [temporal decoding](../science/decoding.md#decode-a-temporal-code-on-one-port) and [the Fourier check](../verification/README.md#two-independent-checks-of-the-model).

### M26 · Why does a path qudit retain its phase?

Divide both resources across identical receivers. Factor the stored vector into its logical path and shared internal waveform. This identifies an erasure channel and shows precisely where alignment and a common shift enter.

Builds on M03, M08, M13 and M24. See [path decoding](../science/decoding.md#decode-a-common-pulse-on-aligned-paths).

### M27 · Can a finite path receiver beat an ideal two-bin decoder?

Give the two-bin decoder the whole photon. Reduce the five adjacent pairs in six slots using reflection symmetry and trace out fractional time to handle continuous shifts. For the path receiver locate the worst rectangular pulse and bound the integrated exponential with a series remainder. Compare the 40-mode result with the separate growing-window calculation.

Builds on M02, M15, M19, M25 and M26. See [the finite comparison](../science/example.md) and [the integer certificate](../verification/README.md#a-finite-witness-with-integer-arithmetic).

### M28 · How does differential delay change the phase correction?

For two paths, predict the worst overlap if one delay acts on both frequencies in the worked exercise. For more paths, diagonalize the phase Gram matrix of a permutation-invariant offset law. Use the two eigenspaces to derive the two correction scores and explain why negative correlation matters.

Builds on M07, M14, M25 and M26. See [the two-frequency game](README.md#one-delay-across-two-frequencies) and [the recovery bound](../science/skew.md#why-arbitrary-joint-decoding-obeys-the-bound).

### M29 · Can one array work against every delay vector?

Show how separating the attainable mean scores from the region where every design falls short yields a mixture of designs. Show why averaging strengths can overuse bandwidth, then subdivide frequency bands to preserve both budgets. Repeat the decoder comparison when the path axes are unknown and fixed across frequency.

Builds on M16, M24 and M28. See [one array for the entire cube](../science/skew.md#one-array-for-the-entire-cube) and [unknown principal axes](../science/skew.md#unknown-principal-axes).

### M30 · How much alignment does the quantum advantage require?

Reconstruct the storage law for common shifts, then prove the half-pulse benchmark with the new linewidth allocation. Bound the measure-and-prepare score for known paths. At large skew, rescale the central band and identify the coupling cost that enters the leading coefficient. Explain why arbitrary carrier phases and delays growing with the window require separate treatment.

Builds on M10, M17, M26–M29. Compare [the original theorem](../science/model.md#the-storage-law), [the square pulse under skew](../science/skew-example.md), [the checks](../verification/README.md#differential-delay) and [related work](../references/RELATED_WORK.md).
