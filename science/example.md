# Two bins or two paths?

Use a photon with a rectangular wave packet of unit duration and unit amplitude. Measure time in pulse durations. In the temporal code logical zero occupies $`[-1,0]`$ and logical one occupies $`[-2,-1]`$. In the path code both occupy $`[-1,0]`$, in separate aligned paths. Shift the entire code earlier by an unknown $`\tau\in[0,T]`$.

One difficulty is visible without any calculation. A photon in the earlier bin can be identical to a later-bin photon sent one unit earlier. Both the quantum state and the timing are unknown. The receiver cannot label a bin just by measuring an absolute arrival time.

## A finite separation

Take $`T=4`$, at most 40 modes and total energy linewidth at most 50 in inverse pulse durations. With the [all-trial score](model.md), the following intervals have [rational certificates](../verification/README.md).

| Task | Worst-case entanglement fidelity |
| --- | --- |
| Best temporal decoder given the entire field | Between 0.57207 and 0.57208 |
| Explicit two-path receiver using 40 modes | Between 0.93112 and 0.93113 |

The first row relaxes all limits on storage. It is an upper bound for any physical temporal receiver here. The second is an achieved performance, so no optimization of those 40 modes is needed for the comparison.

### Give the temporal decoder the whole photon

Use the age coordinate $`s=-t`$. For integer shifts $`j=0,\ldots,4`$, the code sends the logical basis to slots $`j,j+1`$ among six successive unit slots. Describe any decoder by an isometry with an environment. The image of slot $`j`$ has output-zero and output-one components with environment vectors $`u_j,v_j`$. Any remaining component is an erasure. Let $`p_j=\|u_j\|^2`$. The reference overlap is bounded by

```math
\begin{aligned}
4F_j&=\|u_j+v_{j+1}\|^2\\
&\le(\sqrt{p_j}+\sqrt{1-p_{j+1}})^2 .
\end{aligned}
```

Maximize the minimum of the five sums of square roots. We can raise $`p_0`$ to one and lower $`p_5`$ to zero. Reversal with complementation, $`p_j\mapsto 1-p_{5-j}`$, reverses the list of sums. Averaging a vector with this transformation cannot lower the minimum by concavity. Thus use

```math
p=(1,x,y,1-y,1-x,0).
```

The three distinct sums are

```math
1+\sqrt{1-x},\quad
\sqrt x+\sqrt{1-y},\quad 2\sqrt y.
```

To reach a common lower target $`1\le z\le2`$, the first and last require $`x\le1-(z-1)^2`$ and $`y\ge z^2/4`$. The middle sum is largest at these two equalities. Therefore the best target is the unique solution in this interval to

```math
z=\sqrt{1-(z-1)^2}+\sqrt{1-z^2/4}.
```

The two sides vary in opposite directions and cross. All the inequalities can be saturated simultaneously. Use the five Kraus operators

```math
K_j=\sqrt{p_j}|0\rangle\langle j|
+\sqrt{1-p_{j+1}}|1\rangle\langle j+1|.
```

Their squared columns add to one at every slot, and the two columns of each operator have orthogonal images. At shift $`j`$ the trace contribution from $`K_j`$ attains the desired bound.

For a continuous shift $`j+\delta`$, split the age coordinate isometrically into its integer slot and fractional position. On fractional positions in $`[\delta,1)`$, the code uses slots $`j,j+1`$. On $`[0,\delta)`$ it uses $`j+1,j+2`$. Each region has the same fractional wavefunction for both logical components. Tracing out the fractional position gives the two neighboring encodings with weights $`1-\delta`$ and $`\delta`$, preserving all logical coherences within each encoding. For the endpoint four use its integer encoding alone. The same decoder thus works throughout the continuous window, proving

```math
F_{\rm full}=z^2/4\simeq0.57207749 .
```

### Build the path receiver

Put 20 cavities on each path, in the [cascade](cascade.md) with energy linewidth one and angular detunings $`k-19/2`$, $`k=0,\ldots,19`$. The total linewidth is 40. On one path the matrix $`A`$ has diagonal $`-1/2+i(k-19/2)`$, entries $`-1`$ below it and zeros above. Let $`u`$ be the column of ones. For the earliest pulse the stored probability is

```math
\left\|\int_4^5 e^{tA}u\,dt\right\|^2 .
```

This is the minimum because the free evolution after the pulse is contractive. The two path amplitudes multiply exactly the same internal state, so [discarding its mode index](decoding.md) preserves the logical qubit whenever the photon remains. The [verification](../verification/README.md) bounds the exponential using integer arithmetic and a rigorous remainder.

## As the window grows

Now take $`n/T\to10`$ and keep $`\Gamma=50`$. Both codes have the same normalized spectral density

```math
g(\omega)=\left(\frac{\sin(\omega/2)}{\omega/2}\right)^2
```

with its continuous value one at zero. A temporal displacement does not change its magnitude. The [storage law](model.md) gives at most $`1/2`$ for the one-port fidelity and $`W(g;5,25)`$ for paths. Per path use a constant allocation $`q=5`$ on $`[-5\pi,5\pi]`$ and zero elsewhere. Its measure is five and its integrated cost is 25. The construction approaches this boundary from below.

The integral outside the band is bounded by integrating $`4/\omega^2`$. Hence

```math
W(g;5,25)\ge
(1-e^{-5})\left(1-\frac{4}{5\pi^2}\right)
\gt 0.91275 .
```

The one-port receiver could use this same allocation to catch the photon with high probability. Its best entanglement fidelity is nevertheless at most one half in the limit. What the extra aligned path preserves is a relative quantum amplitude that a common time shift cannot change.
