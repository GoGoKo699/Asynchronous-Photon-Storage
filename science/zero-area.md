# A pulse whose two halves cancel

Use the [known-path model](skew.md) with fixed $`d\ge2`$, positive fixed per-path mode density and coupling budget. Take the long arrival-window limit before increasing the allowed skew $`D`$. Suppose the normalized pulse is integrable, its power spectrum $`g`$ is continuous, and $`g(0)=0`$. Its time support lies before the write deadline as in the original model. With $`W`$ the scalar allocation functional, there are positive constants depending on the pulse and budgets such that for large $`D`$

```math
c_1 e^{-C_1 D}\le V(D)-W(g)/d\le C_2 e^{-c_2 D}.
```

The statement controls exponential order. It leaves the optimal exponent open.

## Why a spectral zero matters

Write $`B=g/d`$. The [exact formula](skew.md) minimizes $`W(B(1+\kappa(\rho)))`$ over exchangeable offset laws, with $`\rho(\omega)=\mathbb E\cos(\omega(s_1-s_2))`$ and $`\kappa(r)=\max\{(d-1)r,-r\}`$. Thus $`|\rho|\le\kappa(\rho)\le d-1`$. The [allocation proof](converse.md) gives baseline prices $`\eta\gt0`$ for coupling and $`\theta\ge0`$ for spectral support. The price integrand is

```math
L(y)=\left[\sup_{u\ge0}\{y(1-e^{-u})-\eta u\}-\theta\right]_+ .
```

It is 1-Lipschitz and vanishes for $`y\le\eta`$. Evaluating the perturbed weight at the same dual prices bounds its increment by the integral of the difference of these integrands, with frequency measure $`d\omega/(2\pi)`$. There is an interval $`|\omega|\le b`$ on which even $`d B\le\eta`$. The contribution of this entire interval is zero. This step uses the finite coupling budget.

Choose each offset independently as a sum of $`m=\lfloor D\rfloor`$ independent uniforms on $`[0,1]`$, in a fixed time unit. All offsets are allowed, and $`\rho=\mathrm{sinc}^{2m}(\omega/2)`$. Outside that interval the absolute sinc has supremum strictly below one, by continuity, strict inequality away from zero and decay at infinity. The Lipschitz bound integrated against $`B`$ gives the exponential upper bound. A single offset law works across the whole spectrum.

## A limit to suppressing coherence

Choose any optimal baseline allocation $`q`$. There is a bounded measurable set $`A`$ of positive measure on which $`B(1-e^{-q})`$ is bounded below by a positive constant, since $`W(B)\gt0`$. Evaluating the perturbed objective at $`q`$ gives a lower bound proportional to $`\int_A|\rho(\omega)|\,d\omega`$.

By exchangeability the correlation is the characteristic function of a symmetric variable $`X=s_1-s_2`$ supported on $`[-D,D]`$. For complex $`z`$ in the upper half-plane put $`F(z)=\mathbb E e^{iz(D+X)}`$. Then $`|F|\le1`$ and $`F(i)\ge e^{-D}`$ by Jensen. The disk mean inequality for the logarithm of the modulus of an analytic function gives

```math
\int_{\mathbb R}\ln|\rho(\omega)|\,
\frac{d\omega}{\pi(1+\omega^2)}
\ge \ln|F(i)|\ge-D.
```

Indeed map the unit disk to the upper half-plane with center sent to $`i`$, apply the inequality on smaller circles and use Fatou on the nonnegative negative logarithm. The boundary exists at every finite real point by bounded support. Real zeros cause no problem. With $`m_A`$ the mass of $`A`$ under the displayed probability measure, discarding the nonpositive contribution outside $`A`$ and applying Jensen on $`A`$ yields

```math
\int_A|\rho(\omega)|\,d\omega\ge\pi m_A e^{-D/m_A}.
```

This estimate is uniform in the adversary's law and completes the converse.

## Example

Use the pulse $`(\mathbf1_{[-2,-1]}-\mathbf1_{[-1,0]})/\sqrt2`$. Its spectrum is $`|1-e^{i\omega}|^4/(2\omega^2)`$ with continuous value zero at the origin. The unit box in the [square-pulse calculation](skew-example.md) has a strictly positive inverse-delay coefficient at per-path budgets 1 and 3. The new pulse also obeys the theorem at those budgets. The [matched-pulse writing literature](https://arxiv.org/abs/1403.1698) supplies the passive-storage context. Here the device has no relative delay record. Both results count erasures and assume calibrated path phases.

## Reproduce the finite check

From the repository root use Python 3.10 or newer. Run the [standard-library calculation](../verification/check_zero_area.py) with `python3 verification/check_zero_area.py`. Its final line ends in `OK`. The grid illustrates a spectral zero and evaluates one trial price. The bounds over all delay laws require the analytic argument.

[Learning route](../learning/README.md) · [Project overview](../README.md)
