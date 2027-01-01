# Reproducing the storage checks

The [two-bin and two-path example](../science/example.md) admits a finite test at a window of four pulse durations. A cascade with 20 modes per path already beats the upper bound for **every** one-port receiver in the model.

Run [check.py](check.py) and [skew.py](skew.py) from the repository root with Python 3.10 or later.

```sh
python3 verification/check.py
python3 verification/skew.py
```

Both default runs use the standard library. The [differential-delay checks](#differential-delay) cover the skew law. The original script checks the coupling normalization and two finite fidelity intervals with exact arithmetic, then evaluates a finite Fourier decoder in floating point. For a larger numerical table, add NumPy and SciPy.

```sh
OPENBLAS_NUM_THREADS=1 python3 verification/check.py --table
```

The table was tested with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. The thread setting is optional.

## A finite witness with integer arithmetic

Use a unit box in either of two aligned paths. Both paths have the same receiver. Write $`j=0,\ldots,19`$ for the mode index within a path. The energy linewidth of each mode is one and the angular detuning is $`j-19/2`$. The total is 40 modes and a summed linewidth of 40, within the budgets 40 and 50 at $`T=4`$.

In cascade order, the field entering mode $`j`$ is the external field plus the amplitudes of all earlier modes. The generator $`A`$ has diagonal entries $`-1/2+i(j-19/2)`$, entries $`-1`$ strictly below the diagonal, and zeros above it. With $`u`$ the all-ones column, passivity gives

```math
A+A^\dagger=-uu^\dagger.
```

Once the input ends, the stored norm can only decrease. The earliest allowed pulse, on $`[-5,-4]`$, therefore gives the worst fidelity. On capture, the common internal state factors from the path qubit. Counting failures as erasures, the entanglement fidelity equals the stored probability

```math
F=\left\|\int_4^5 e^{tA}u\,dt\right\|^2.
```

The global sign of the driven amplitude drops out. The squared Frobenius norm of $`A`$ is 860. Since the semigroup is contractive, the integral remainder formula for the degree-500 exponential series bounds the vector error by

```math
\epsilon=\frac{5\cdot150^{501}}{501!}\lt10^{-44}.
```

Here $`\|u\|=\sqrt{20}\lt5`$, the integration interval has length one and $`t\|A\|\lt150`$. The exact vector has norm at most one by energy conservation, so the probability error is at most $`\epsilon(2+\epsilon)`$.

Set $`v_k=(2A)^k u`$ and $`s_{-1}=0`$. The integrated Taylor polynomial through degree $`k`$ has numerator

```math
s_k=2(k+1)s_{k-1}+(5^{k+1}-4^{k+1})v_k
```

and denominator $`2^k(k+1)!`$. The script keeps real and imaginary parts as integers. Rational comparisons including the error allowance certify

```math
0.93112\lt F\lt0.93113.
```

## How well could even an unrestricted one-port decoder do?

For this comparison give the decoder **the entire incoming field**. Its optimum for two adjacent unit bins bounds the fidelity of any receiver restricted to the frozen memory. For $`T=4`$, the [finite-window argument](../science/example.md) reduces the full-field problem to five adjacent pairs in six slots. The optimum is $`z^2/4`$, where

```math
\begin{aligned}
a&=1-(z-1)^2,\qquad b=1-z^2/4,\\
z&=\sqrt a+\sqrt b,\qquad 1\lt z\lt2.
\end{aligned}
```

The right-hand side decreases strictly. Test the two rational endpoints $`1.512716`$ and $`1.512717`$. At both points $`C=z^2-a-b\gt0`$, so the sign of $`z-\sqrt a-\sqrt b`$ equals the sign of $`C^2-4ab`$. Exact arithmetic gives a negative sign at the lower endpoint and a positive one at the upper endpoint. Hence

```math
0.57207\lt F_{\mathrm{full}}\lt0.57208.
```

For a second check use the lower endpoint to set $`x=a`$ and $`y=z^2/4`$. The five decoder operators take the two columns of their respective adjacent pair to different output basis states with squared amplitudes $`p_j`$ and $`1-p_{j+1}`$, where

```math
p=(1,x,y,1-y,1-x,0).
```

The script checks that every column has total squared norm one and that all five sums of amplitudes are at least the lower endpoint. Tracing out fractional time turns every intermediate shift into a mixture of its two neighboring integer cases. This certificate therefore covers the continuous window. Only the **upper** endpoint transfers to the receiver with a finite memory.

An independent upper check avoids the root equation. Set $`r=(20,39,51,51,39,20)`$ and $`w_j=4r_jr_{j+1}/(r_j+r_{j+1})`$. For any decoder, collect its Kraus amplitudes from slot $`j`$ to outputs zero and one in vectors $`u_j,v_j`$. Each slot obeys $`\|u_j\|^2+\|v_j\|^2\le1`$. Weighted Cauchy–Schwarz gives

```math
\begin{aligned}
w_j F_j
&=\tfrac{w_j}{4}\|u_j+v_{j+1}\|^2\\
&\le r_j\|u_j\|^2+r_{j+1}\|v_{j+1}\|^2 .
\end{aligned}
```

Summing over the five integer shifts bounds the worst fidelity by $`\sum r_j/\sum w_j=32450/56723\lt0.57208`$, as checked with exact fractions.

## Two independent checks of the model

**Coupling normalization.** Use two modes and successive coupling rows $`(1,0)`$ and $`(1,1)`$ for durations $`\ln4`$ and $`\ln2`$, with zero Hamiltonian. Each segment halves the amplitude along its coupled direction. For that direction's projector $`P`$, the transition is $`U=I-P/2`$. Integration of the squared decaying kernel adds $`3P/4`$ to the propagated write Gramian. Starting with zero and iterating $`G\mapsto UGU^\dagger+3P/4`$ gives

```math
G=MM^\dagger=\frac{1}{64}
\begin{pmatrix}51&15\\15&27\end{pmatrix}.
```

Thus $`\det(I-G)=1/16`$, precisely the exponential of minus the integrated energy linewidth $`\ln4+2\ln2`$. These coupled directions have noncommuting projectors, so propagating the first write matters.

**Fourier decoder.** Encode one half of a maximally entangled state in the first $`d`$ slots of an 11-slot circle. For each displacement, measure the photon in the Fourier basis. A Fourier row restricted to the nominal slots gives the conditional reference amplitudes up to normalization and a common phase. Preparing the normalized complex conjugate on output gives total overlap $`1/d`$. The script sums all outcomes and checks every displacement for $`d=2,3,5`$ to absolute tolerance $`10^{-12}`$. This finite circle isolates the phase convention. The [continuous decoder](../science/decoding.md) also has to separate the delayed output from prompt leakage.

## A sequence of larger arrays

The optional table uses a **different** grid from the integer certificate. Per path set $`N=5T`$, $`L=T+\sqrt T`$ and take energy linewidth $`5/L`$ at each of the detunings

```math
\omega_j=\frac{2\pi}{L}
\left(j-\frac{N-1}{2}\right),
\qquad 0\le j\lt N.
```

An augmented matrix exponential integrates the constant drive over the unit pulse. A second exponential propagates the state for the full delay. These entries are floating-point values, rounded to six decimal places. The last column uses the [general translation bound](../science/converse.md) $`(T+2)/(2T)`$ at every window length. At $`T=4`$ the sharper bound above applies as well.

| Window | Total modes | Summed linewidth | Two-path fidelity | Translation bound |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 40 | 33.333333 | 0.932511 | 0.750000 |
| 10 | 100 | 37.987346 | 0.943035 | 0.600000 |
| 20 | 200 | 40.862800 | 0.943529 | 0.550000 |
| 40 | 400 | 43.173647 | 0.943914 | 0.525000 |
| 80 | 800 | 44.971980 | 0.945151 | 0.512500 |

The script also integrates the constant spectral allocation over $`[-5\pi,5\pi]`$ and obtains about 0.952695. The analytic tail estimate gives the more conservative 0.912751. The [cascade proof](../science/cascade.md) explains the long-window limit. A finite table alone cannot establish it.

## Differential delay

[skew.py](skew.py) checks several parts of the [minimax law](../science/skew.md) separately. Run it from the repository root.

```sh
python3 verification/skew.py
```

**Common delay.** The script forms the two Bell amplitudes in the [two-frequency exercise](../learning/README.md#one-delay-across-two-frequencies). The mixture has minimum $`2/3`$ at the endpoints in the cosine variable and reaches $`3/4`$ at its interior maximum. It checks the common three-point prior and shows why separate priors would incorrectly reduce the guarantee to $`1/2`$.

**Path operations.** For dimensions two through six, the script averages squared traces over all permutations of four sets of phases. It checks each clock correction, including a negative-correlation case where identity loses. In the unknown-axes model it explicitly constructs a reflection with a uniform negative eigenvector and sums the Weyl corrections. At dimension three and a single frequency, one negative eigenvalue and two positive ones give identity score $`1/9`$. The mixture over nonidentity Weyl matrices also gives $`1/9`$. In the known eigenbasis the mixture over nonidentity clock powers gives $`4/9`$. These are tests of the two correction rules at a given spectrum of phases.

**Unit rectangle.** For the [half-pulse benchmark](../science/skew-example.md#two-paths-and-half-a-pulse), the script evaluates the complex Fourier integral of the pulse and both signs of the path correction over $`[0,5\pi]`$. It sorts the active set without specifying the cutoff, checks the linewidth, and refines the grid from 4,096 to 16,384 midpoints per $`\pi`$. The positive-frequency calculation uses evenness. The expected results on the fine grid are

| Skew | Optimal profile | Profile designed for capture |
| ---: | ---: | ---: |
| 0 | 0.736421030 | 0.736421030 |
| 0.25 | 0.707916790 | 0.707878057 |
| 0.50 | 0.631824877 | 0.631234762 |

These are floating-point regression tests. The proof identifies the entire band, including the continuous tail beyond the grid, and certifies the strict advantage over one half analytically.

**Large skew.** Use independent uniform offsets in dimension two. With this law fixed, compute the value of the spectral allocation and subtract the measure-and-prepare baseline. Multiplying the difference by $`D`$ gives approximately 0.47434, 0.48269 and 0.48478 at $`D=16,64,256`$. The script sorts through $`3\pi`$ using 32,768 points per $`\pi`$. Independently, midpoint integration of the [coefficient functional](../science/skew-example.md#the-large-skew-limit) through $`512\pi`$ gives about 0.48528 for this law. The omitted tail of that integral is at most $`2/(512\pi^2)`$ by the squared-sinc bound. The quadrature error is separate. This comparison checks the scaling and the coupling price for one feasible prior. The coefficient $`C_2`$ is a minimum over laws and can be smaller.

## A power law at the coupling price

[Proof](../science/cusp.md)

Run `python3 verification/check_cusp.py` from the repository root using Python 3.10 or later. The test integrates the exact water-price surplus on a linear cusp with uniform jitter and checks the sixth-power law against the incorrect width-only prediction. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.
