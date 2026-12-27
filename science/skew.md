# Storing a photon when the paths have different delays

If a photon arrives early on both paths, every frequency picks up a common phase. If one path arrives earlier than the other, the relative phase changes across the spectrum. The receiver can use this variation. It can resolve frequency **without measuring the path** and choose how to correct the path qudit.

The same physical delay acts at every frequency. Keeping that constraint gives a strict advantage over measuring and preparing even for a very large, fixed uncertainty in the delay. The [square-pulse calculation](skew-example.md) shows how fast the advantage disappears.

## One unknown delay per path

Keep the [receiver, scores and Fourier convention](model.md) and take $`d\ge2`$. A logical basis state on path $`j`$ has envelope

```math
e_j f(t+\tau+s_j),\qquad
0\le\tau\le T,\quad s\in[0,D]^d .
```

The unit-norm pulse $`f`$ vanishes at positive times. A path can arrive up to $`D`$ earlier than the common schedule. The carrier phases are calibrated separately. The unknown vector $`s`$ acts on the baseband envelopes. Initially assume the receiver knows the path basis. We also treat [unknown principal axes](#unknown-principal-axes).

The receiver knows the pulse and the bounds. It chooses a passive write process and a decoder. Then an adversary chooses the common arrival $`\tau`$ and the offsets $`s`$. Neither is disclosed. Loss counts as an erasure. Allow the same total linewidth $`\Gamma`$ across all paths. First send $`T\to\infty`$ with $`n/T\to c`$, keeping $`D,d,f,c,\Gamma`$ fixed and both budgets positive.

## Exact limiting fidelity

Write $`g=|\widehat f|^2`$ and $`d\mu=d\omega/(2\pi)`$. Abbreviate the [spectral allocation](converse.md#solve-the-spectral-allocation) with the per-path budgets by

```math
\begin{aligned}
W(h)&=W(h;c/d,\Gamma/d)\\
&=\sup_q\int h(1-e^{-q})\,d\mu,\\
q&\ge0,\qquad \mu\{q\gt0\}\le c/d,\\
&\qquad \int q\,d\mu\le\Gamma/d.
\end{aligned}
```

It applies to any nonnegative integrable weight, including one of mass less than one. Let $`\nu`$ range over probability laws on the offset cube that are unchanged by permuting paths. Define

```math
\begin{aligned}
\rho_\nu(\omega)
 &=\mathbb E_\nu \cos(\omega(s_1-s_2)),\\
\kappa(r)&=\max\{(d-1)r,-r\},\\
h_\nu&=\frac{g}{d}(1+\kappa(\rho_\nu)).
\end{aligned}
```

**Theorem.** The limiting optimal worst-case entanglement fidelity is

```math
V(D)=\min_\nu W(h_\nu).
```

One law describes the whole spectrum. It serves as an upper-bound witness. The receiving procedure below works against every individual offset vector and uses no supplied distribution.

Optimal capture is $`W(g)`$. A receiver forced to measure the stored photon and prepare an output from the classical result achieves at best $`W(g)/d`$, and can attain that value in the limit. At $`D=0`$ we recover the [aligned result](decoding.md#decode-a-common-pulse-on-aligned-paths). For any finite $`D\gt0`$,

```math
\frac{W(g)}{d}\lt V(D)\lt W(g),
\qquad
\lim_{D\to\infty}V(D)=\frac{W(g)}{d}.
```

These are unconditional scores. Beating the resource-constrained measure-and-prepare score certifies an advantage over those receivers. To certify entanglement for every delay from the overlap alone, it suffices to beat $`1/d`$.

## Why arbitrary joint decoding obeys the bound

Truncate the pulse to $`[-B,0]`$ and use a write interval of length $`S=T+B+D`$. For now let $`g`$ denote the truncated spectrum. At a frequency $`\omega`$ put $`z_j=e^{i\omega s_j}`$. Let $`X`$ have as its columns the images under the write map $`M`$ of the windowed tones $`e_j e^{i\omega t}`$.

Take the mean over uniform $`\tau`$ and independent $`s\sim\nu`$ to bound the minimum from above. Extend the nonnegative integral in the common shift to the whole line, using zero extension of the write kernels. As in the [shift average](converse.md#average-a-shift-to-bound-the-worst-shift), Plancherel bounds the mean by

```math
\frac{1}{Td^2}\int g\,
\mathbb E_\nu\sum_\ell
\left|\sum_j z_j(D_\ell X)_{jj}\right|^2 d\mu.
```

Here $`D_\ell`$ are the Kraus maps of the decoder into the logical output. They can mix all modes. The diagonal entries arise from the target trace in the fidelity formula.

Exchangeability makes the Gram matrix $`\mathbb E_\nu zz^\dagger`$ real with diagonal one and every off-diagonal entry $`\rho_\nu`$. Its eigenvalues on the uniform direction and its orthogonal complement are

```math
1+(d-1)\rho_\nu,\qquad 1-\rho_\nu .
```

The larger is $`1+\kappa(\rho_\nu)`$. After applying this eigenvalue bound, sum the squared diagonal entries using

```math
\sum_{\ell,j}|(D_\ell X)_{jj}|^2
\le \sum_\ell\|D_\ell X\|_F^2
\le \|X\|_F^2 .
```

With squared singular values $`p_i`$ of the write map and the [spectral weights](converse.md#average-a-shift-to-bound-the-worst-shift) $`b_i`$ for $`d`$ ports, $`\|X\|_F^2=dS\sum_i p_i b_i`$. Thus the mean is bounded by

```math
\frac{S}{T}\int h_\nu\sum_i p_i b_i\,d\mu .
```

The same two prices for bandwidth and coupling now apply to $`h_\nu`$ with budgets $`n/(dS)`$ and $`\Gamma/d`$. Hold the prices fixed while taking $`T\to\infty`$. Optimize them for the limiting budgets. Remove the truncation as in the [tail estimate](converse.md#remove-the-truncation), since $`0\le h_\nu\le g`$ with a multiplier independent of the truncation and each path shift preserves the omitted norm. This proves the upper bound for every $`\nu`$.

## Two possible path corrections

Build identical [cascades](cascade.md) for a step profile $`q`$ on finitely many bounded intervals with slack in both budgets. Use the longer design window $`T+D`$. Dividing the modes and linewidth equally still gives asymptotic resources $`c/d`$ and $`\Gamma/d`$. The guard and switch cover every $`\tau+s_j`$.

Represent each path's stored modes by their hypothetical future release. Apply the [time gate and frequency measurement](decoding.md#a-measurement-on-the-frozen-register) to this common mode factor, leaving the path qudit intact. The ideal matrix of gated spectral amplitudes is

```math
e^{i\omega\tau}A_T(\omega)\widehat f(\omega)
\,\mathrm{diag}(z_1,\ldots,z_d),
```

where $`A_T`$ denotes the common echo multiplier for the longer window. Each actual column differs in $`L^2`$ by $`o(1)`$ uniformly in all shifts by the [guard estimate](cascade.md#a-finite-error-bound-uniform-in-the-arrival). For the entangled input the squared error is the mean of the squared column errors. The subsequent channel and overlap test therefore change the gated score by $`o(1)`$. The complement can only add nonnegative score.

At each measured frequency either leave the path unchanged or apply a uniformly chosen nonidentity power of the diagonal clock matrix $`Z`$ with entries $`e^{2\pi i j/d}`$. Call these channels $`+`$ and $`-`$. Their entanglement overlaps on the phase-rotated qudit are

```math
\begin{aligned}
b_+(\omega,s)&=\frac{|\sum_j z_j|^2}{d^2},\\
b_-(\omega,s)&=\frac{1-b_+(\omega,s)}{d-1}.
\end{aligned}
```

Indeed, summing the trace overlaps for all $`d`$ powers of $`Z`$ gives one by discrete Fourier orthogonality. The random phase correction defines a fixed quantum channel.

For a measurable choice $`u(\omega)\in\{+,-\}`$, the limiting gated score is

```math
P(q,u;s)=\int g(1-e^{-q})b_{u(\omega)}(\omega,s)\,d\mu .
```

To obtain this limit, insert the echo amplitude and integrate $`|A_T|^2`$ against $`g b_u`$. For each fixed $`s`$ the [echo expansion](cascade.md#keep-all-delayed-copies) removes all the cross terms in the limit. The weights form a compact family in $`L^1`$ by dominated convergence and compactness of the cube. The bound $`|A_T|\le2`$ and a finite net of weights make convergence uniform.

For a fixed exchangeable law the two mean overlaps are $`(1+(d-1)\rho_\nu)/d`$ and $`(1-\rho_\nu)/d`$. Selecting the larger and then optimizing $`q`$ gives exactly $`W(h_\nu)`$. We still need a single physical design against **all** offsets.

## One array for the entire cube

Each payoff $`P`$ is symmetric and continuous in $`s`$. Averages against all priors therefore reduce to averages against exchangeable priors. This set of priors is compact in the weak topology, as it is a closed set of probability measures on a compact cube. The minimum in the theorem exists because weak convergence gives pointwise convergence of $`\rho_\nu`$. Dominated convergence gives $`L^1`$ convergence of $`h_\nu`$, and $`W`$ is 1-Lipschitz in this norm.

**Find a finite mixture.** Fix a level strictly below $`\min_\nu W(h_\nu)`$. For each prior there is a design whose mean score beats this level. One can already restrict to step profiles with slack by [approximating the allocation](cascade.md#approach-the-optimal-allocation). Approximate the two correction regions by finite interval unions on the active bands in $`g\,d\mu`$ measure. Since all overlaps lie in $`[0,1]`$, the error is uniformly small.

Each such design beats the level on an open set of priors. Choose a finite subcover. The vector of mean payoffs of this list, as the prior varies, ranges over a compact convex set disjoint from the closed region where all entries are at most the level. Strict separation gives a nonnegative normal because that region is unbounded below in every coordinate. Normalize its entries to sum to one. These weights give a mixture beating the level under every prior, including every symmetrized point mass. By symmetry it works for every $`s`$.

**Implement the mixture with fixed cavities.** Averaging the strengths $`q`$ directly could open too much bandwidth. Take a common interval partition on which every design has constant strength and correction. Subdivide each cell finely. Within each small interval use disjoint fractions of its length in the proportions of the mixture, assigning each fraction both the strength and the correction of that design. The occupied measure and integrated strength are now exactly the weighted averages of the two costs.

For a test function continuous on the closure of the bounded bands, the integral over one design's fractions tends to its mixing weight times the full integral by uniform continuity. Approximation extends this to integrable tests. For a fixed design, the functions $`g(1-e^{-q})b_u`$ indexed by $`s`$ form a compact family in $`L^1`$, so the approximation holds uniformly by a finite net. The resulting payoff approaches the mixture uniformly. The mixture has a positive margin by compactness, so a finite subdivision suffices.

Fix that subdivision **before** increasing $`T`$. The resulting profile has slack and can be realized by one stationary array per path with one common switch. Taking the level up to the minimum proves the theorem. The argument does not promise an efficient search for an optimal prior or a fixed finite number of bands for every accuracy.

## What finite skew costs

The upper bound for capture already follows by allowing the adversary to choose zero offsets. Identical arrays using the optimal scalar allocation for $`g`$ attain this score by the uniform column estimates. An entanglement-breaking recovery has separable unnormalized output on the logical system and reference. Its overlap is at most the trace of this output divided by $`d`$, hence at most capture divided by $`d`$. Measuring which path captured the photon and preparing that basis state attains the bound in the limit.

For any finite $`D`$ the correlation $`\rho_\nu`$ is real analytic by bounded support and has value one at zero. Its zeros have Lebesgue measure zero. Evaluate the minimizing law's weight on a $`W(g)`$-optimal allocation. The improvement over $`W(g)/d`$ is strictly positive on the captured mass, giving a strict inequality.

For the other direction choose independent uniform offsets. Then

```math
\rho_\nu(\omega)=\mathrm{sinc}^2(\omega D/2),
\qquad \mathrm{sinc}(x)=\sin(x)/x
```

with value one at zero. For $`D\gt0`$ this is strictly below one almost everywhere. Evaluating the modified weight at its own optimizer with positive captured mass gives strictly less than $`W(g)`$. As $`D\to\infty`$ this correlation tends to zero almost everywhere. Dominated convergence and the classical lower bound give the limit. The [unit box](skew-example.md#the-large-skew-limit) admits a leading coefficient.

If carrier phases on the known paths were also arbitrary and independent, averaging them uniformly would zero every off-diagonal Gram entry. The converse would already give $`W(g)/d`$. Measuring the path still attains it.

## Unknown principal axes

Suppose the transfer on the path factor, apart from the common shift, is

```math
U=R\,\mathrm{diag}(z_1,\ldots,z_d)R^\dagger
```

for an arbitrary unknown unitary $`R`$ fixed across the spectrum. The conjugation models uncertainty in which orthogonal combinations experience the delays. It gives identity at zero frequency. An independent output rotation, frequency-dependent axes and uncalibrated carrier phases are outside this model.

Write $`A=|\mathrm{Tr}\,U|^2/d^2=b_+`$ and $`\bar A=\mathbb E_\nu A`$. The limiting optimal fidelity under this additional worst case is

```math
\min_\nu W\left(g\max\left\{
\bar A,\frac{1-\bar A}{d^2-1}
\right\}\right).
```

**Converse.** Choose $`R`$ once with Haar measure, independent of the offsets. After Plancherel the amplitude for each decoder operator uses $`\mathrm{Tr}(D_\ell XU)`$. View $`U`$ as a vector in the matrix space with the Frobenius inner product. Its second moment commutes with unitary conjugations. It is scalar on the identity direction and on the traceless space. To see this, diagonal phases separate every off-diagonal matrix unit, and permutations equate their eigenvalues. The diagonal block commutes with all permutations, so acts by scalars on the constant and zero-sum vectors separately. A two-coordinate Hadamard takes a diagonal difference to an off-diagonal sum, equating the two traceless eigenvalues.

The identity component has mean squared norm $`d\bar A`$, and the total squared norm is $`d`$. Thus the two eigenvalues are $`d\bar A`$ and $`d(1-\bar A)/(d^2-1)`$. Apply the larger to the Frobenius vector $`(D_\ell X)^\dagger`$ and repeat the same resource bound. Only a single random choice of axes for the whole pulse was used.

**Construction.** The identical gated arrays act on the mode factor, so the column error in Frobenius norm is unchanged by conjugation. Keep the identity correction and replace the second by the uniform mixture of all nonidentity Weyl matrices $`X_0^a Z^b`$, where $`X_0`$ cyclically permutes paths and both powers range from zero to $`d-1`$. These matrices together with identity form an orthogonal matrix basis with squared norms $`d`$. Parseval gives

```math
\sum_{a,b}\frac{|\mathrm{Tr}(X_0^a Z^b U)|^2}{d^2}=1 .
```

The two scores are $`A`$ and $`(1-A)/(d^2-1)`$ for every $`R`$. Both depend only on the offsets, so the same finite mixture and band subdivision apply. We established the measure-and-prepare equality and the large-skew coefficient for known axes. The [two-path example](skew-example.md) attains the same optimum in both models.

[Proof guide](README.md) · [Checks](../verification/README.md#differential-delay)
