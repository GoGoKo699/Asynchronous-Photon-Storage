# Why a time-dependent receiver cannot do better

There are two costs to capturing a light field. A receiver needs a place to store each independent mode. It also needs enough coupling to write that mode before the switch. A third restriction enters when the photon carries quantum information. An unknown translation acts as a frequency-dependent phase, and on one port a single frequency resolves just one complex amplitude.

We prove the upper half of the [storage law](model.md). All spectra below use $`d\mu=d\omega/(2\pi)`$.

## The finite write budget

First suppose all incident envelopes vanish outside $`[-B,0]`$ before translation. Put $`S=T+B`$ and restrict the write map $`M`$ to $`[-S,0]`$. Let $`U(t,s)`$ propagate the undriven equation. Variation of constants gives

```math
Mb=-\int_{-S}^0 U(0,t)C(t)^\dagger b(t)\,dt .
```

Differentiate $`U(0,t)U(0,t)^\dagger`$ in its **second** time argument. Since $`\partial_t U(0,t)=-U(0,t)A(t)`$, the derivative is the integrand of $`MM^\dagger`$. Hence

```math
I-MM^\dagger=U(0,-S)U(0,-S)^\dagger .
```

The propagator on this finite interval is invertible. Write $`p_i`$ for the nonzero eigenvalues of $`MM^\dagger`$, all strictly below one. The determinant of the propagator is the exponential of the integrated trace of $`A`$. Taking a real logarithm of the positive determinant above yields

```math
\begin{aligned}
\sum_i -\ln(1-p_i)
&=\int_{-S}^0\mathrm{Tr}(C^\dagger C)\,dt\\
&\le\Gamma S,\qquad \#\{i\}\le n .
\end{aligned}
```

No commutation of successive couplings is needed. Using the sum of the $`p_i`$ alone would miss the increasing cost of nearly perfect capture.

## Average a shift to bound the worst shift

Let $`m=1`$ for the temporal encoding and $`m=d`$ for paths. Choose orthonormal right singular functions $`u_i`$ of $`M`$ for the nonzero singular values. They are $`m`$-component functions on the window, extended by zero. Set

```math
b_i(\omega)=\frac{\|\widehat u_i(\omega)\|^2}{mS}.
```

These weights integrate to $`1/(mS)`$ each. At any frequency their sum is at most one. Apply Bessel's inequality separately to the $`m`$ windowed tones $`e_r e^{i\omega t}`$, each with squared norm $`S`$, and add.

Bound the minimum capture by its uniform average. Extend the integral of the nonnegative squared correlations to all real shifts. This uses zero extension of the **write kernels** and does not require a receiver that handles pulses outside the allowed window. Plancherel in the shift gives

```math
\frac1T\int_0^T P(\tau)\,d\tau
\le \frac ST\int g\sum_i p_i b_i\,d\mu .
```

Indeed for the temporal code the sum of the spectral column powers divided by $`d`$ is $`g`$. For paths the same scalar spectrum multiplies all $`d`$ port components, averaging their powers over $`d`$. This explains the normalization by $`m`$. For compactly supported inputs all the correlations used here are square integrable.

## A second bound for a temporal qudit

For a single port put $`v=(F_1,\ldots,F_d)^T`$ and let $`e_\omega(t)=e^{i\omega t}`$ on the write window. The $`\ell`$th amplitude in the trace formula for entanglement fidelity has shift spectrum $`v^T D_\ell M e_\omega`$. This follows by Fourier inversion of each incident column and taking the trace, or by Plancherel for its correlation with the corresponding row of $`D_\ell M`$. Extending the shift integral as before,

```math
\begin{aligned}
\frac1T\int_0^T F_e(\tau)\,d\tau
&\le\frac{1}{Td^2}\int\sum_\ell
|v^T D_\ell M e_\omega|^2\,d\mu\\
&\le\frac{1}{Td^2}\int
\|v\|^2\|M e_\omega\|^2\,d\mu\\
&=\frac{S}{Td}\int g\sum_i p_i b_i\,d\mu .
\end{aligned}
```

The middle line uses Cauchy–Schwarz and the decoder contraction. In the last line $`\|v\|^2=dg`$ and $`\|M e_\omega\|^2=S\sum_i p_i b_i`$. The extra factor $`1/d`$ comes from the single input direction at each frequency. The corresponding path problem has $`d`$ directions at that frequency, and the capture bound suffices.

**A direct check without a memory restriction.** Put the compact pulses on a circle of length $`S`$. For the actual allowed shifts they do not wrap. Average all circular translations, including the extra interval of length $`B`$. The average kills every cross term between distinct Fourier indices. On a single port the surviving sectors have dimension one. Measuring this index and forgetting the result implements the average channel, which therefore breaks entanglement. Any subsequent decoder gives overlap at most $`1/d`$ because that is the largest overlap of a product state with $`|\Phi\rangle`$, and mixing cannot increase it. The omitted interval had nonnegative score. Thus even a decoder acting on the full incident field satisfies

```math
\inf_{0\le\tau\le T}F_e(\tau)
\le\frac{T+B}{dT}.
```

This finite argument avoids assigning a uniform probability distribution to the real line.

## Solve the spectral allocation

Write $`q_i=-\ln(1-p_i)`$. For a positive price $`\eta`$ define

```math
\begin{aligned}
\Psi_\eta(s)&=\sup_{r\ge0}\{s(1-e^{-r})-\eta r\}\\
&=\begin{cases}
0 & s\le\eta,\\
s-\eta-\eta\ln(s/\eta) & s\gt\eta .
\end{cases}
\end{aligned}
```

This nondecreasing function is 1-Lipschitz. Introduce a second price $`\theta\ge0`$ for the spectral measure occupied. Since $`s p_i\le\eta q_i+\theta+[\Psi_\eta(s)-\theta]_+`$, the previous weights give

```math
\begin{aligned}
\int g\sum_i p_i b_i\,d\mu
&\le \eta\frac{\Gamma}{m}+\theta\frac n{mS}\\
&\quad+\int[\Psi_\eta(g)-\theta]_+\,d\mu .
\end{aligned}
```

The inequality uses the logarithmic budget for the first term, the count for the second and Bessel's inequality for the last. In particular a fractional mixture of many singular functions cannot evade the support constraint.

For general positive budgets $`a,b`$, the same expression with $`n/(mS)`$ replaced by $`a`$ and $`\Gamma/m`$ by $`b`$ bounds $`W(g;a,b)`$. Apply the pointwise bound only on the support of the candidate allocation. Here is how to make this bound exact.

1. Choose $`E`$ of measure $`a`$ containing the largest values of $`g`$. More precisely, take $`\{g\gt t\}\subset E\subset\{g\ge t\}`$ for a threshold $`t\ge0`$, splitting ties or adding zeros by nonatomicity.
2. Choose $`\eta\gt0`$ so that the allocation below integrates to $`b`$. Set it to zero where $`g=0`$.

```math
q=\mathbf 1_E [\ln(g/\eta)]_+ .
```

For nonzero $`g`$ the integral is continuous and strictly decreasing while positive, from infinity to zero. This follows by domination on compact positive price intervals by $`g/\eta_{\min}`$, and by restricting to a positive-measure superlevel set at small price. For $`g=0`$ the objective is zero.

3. Put $`\theta=\Psi_\eta(t)`$. Pointwise optimization on $`E`$ and the cutoff for $`\Psi_\eta(g)`$ make the integrated bound exact, including when the support constraint is slack and $`\theta=0`$. Consequently

```math
W(g;a,b)=\int_E(g-\eta)_+\,d\mu .
```

This is the familiar [spectral allocation from analog compression](../references/RELATED_WORK.md). Here the two prices apply to physical write resources.

## Remove the truncation

For fixed $`B`$, take the upper limit along $`n/T\to c`$ in the bound for **each** choice of prices. The factor $`S/T`$ tends to one. The optimal prices for $`a=c/m`$ and $`b=\Gamma/m`$ now give the claimed upper limits.

For general fixed waveforms, truncate every column before $`-B`$, without renormalizing. The contraction and trace inequalities apply to these columns even if their exact orthogonality is lost. For the reference input the omitted vector norm is the root mean square of the column tail norms. Denote it by $`\epsilon_B`$. Translation preserves this norm, and taking the difference of two squared norms after any branch contraction changes the score by at most $`2\epsilon_B`$. One may stack the decoder's Kraus amplitudes into one contraction. The truncated density differs in $`L^1(d\mu)`$ by at most $`2\epsilon_B`$ by Plancherel and Cauchy–Schwarz. The same bound applies to $`W`$ because all weights lie in $`[0,1]`$. Send $`B\to\infty`$ last.

The remaining question is whether these prices can be realized uniformly in arrival time. The [finite cascade](cascade.md) does this without adapting to the pulse.
