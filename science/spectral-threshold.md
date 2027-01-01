# When does the storage advantage decay exponentially?

Use the [known-path model](skew.md) with d at least two, continuous bounded integrable spectral intensity g, and the long-window limit taken first. Let B = g/d. Assume the [coupling-only water level](converse.md) η for B gives an allocation q = [log(B/η)]₊ whose support measure is strictly below the mode budget. Take q zero where B vanishes. For large skew D the excess over W(B) = W(g)/d satisfies

* If g(0) > η, the excess is of order 1/D.
* If g(0) < η, it is exponentially small with upper and lower exponential bounds.
* The exponential bounds also hold at equality if g(ω) ≤ η + Cω² near zero.

The price belongs to the attenuated baseline B. The comparison uses the unattenuated g at the origin. These statements leave a binding mode constraint and rougher contact open.

### Bounds for every offset law

The [exact score](skew.md) minimizes W(A) over exchangeable delays, where ρ is the expected cosine of frequency times a pair difference and

```math
A=B(1+\max\{(d-1)\rho,-\rho\}).
```

In particular B ≤ A ≤ g. The [exponential lower bound](zero-area.md) only uses a fixed positive-measure bounded set carrying positive baseline allocation, the support bound D on delay differences and ρ(0) = 1. It applies in every case above.

If g(0) > η, take a sufficiently small constant c. Throughout |ω| ≤ c/D the cosine is at least cos c. The marginal gain A exp(−q) is then above η by a fixed margin, since at zero it equals min(g(0), dη) and B is continuous. Increase q by a small fixed amount on that interval. Remove equal total coupling by decreasing q uniformly on a fixed bounded set away from zero where q is bounded below by a positive number. Such a set exists by positive coupling. For large D the extra support fits the slack. Evaluate the change relative to the **baseline** objective. In the gain interval use A and count only the increment. Elsewhere use B, so the marginal cost of removal is at most η + O(1/D). The margin survives the small increase, giving a lower bound proportional to 1/D. Independent delays uniform on [0,D] give ρ = sinc²(Dω/2), with sinc x = sin(x)/x. Its integral is of order 1/D, giving the matching upper bound by boundedness of B.

### Suppressing the frequencies that have a price

On each path independently add one uniform delay of width D/2 and floor(D/2) independent uniforms of width one, all starting at zero. Then

```math
\rho=\mathrm{sinc}^2(D\omega/4)\mathrm{sinc}^{2\lfloor D/2\rfloor}(\omega/2).
```

Outside any fixed neighborhood of zero the second factor is exponentially small uniformly. The integral of A − B there is exponentially small. Inside a small fixed neighborhood A ≤ η if g(0) < η. At equality, B is bounded below there, and the first factor gives 1 − ρ ≥ c′ min(D²ω²,1) by Taylor expansion and strict decay away from the origin. Thus A = g − (d−1)B(1−ρ) ≤ η in a sufficiently small neighborhood for large D. The price bound on the allocation objective, obtained by maximizing A(1−exp(−q)) − ηq pointwise over nonnegative q, vanishes there. The baseline attains its own price bound because of the slack. Only the exponentially small outside contribution remains.

[Run the finite check](../verification/check_spectral_threshold.py) · [Project home](../README.md)
