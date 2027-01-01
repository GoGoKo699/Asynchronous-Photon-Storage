# A power law at the coupling price

Use the [spectral threshold](spectral-threshold.md) with slack mode budget, fixed positive coupling and d ≥ 2 paths. Keep the long-window limit first. Let the unattenuated intensity touch the baseline coupling price η at zero, and suppose in a punctured neighborhood

```math
c|\omega|^\alpha\le g(\omega)-\eta\le C|\omega|^\alpha,\qquad 0<\alpha<2 .
```

Then the optimal excess over W(g/d) has order

```math
D^{-2(2\alpha+1)/(2-\alpha)}
```

as the allowed skew D grows. Thus equality at the price can produce either [exponential suppression](spectral-threshold.md) or algebraic decay. The difference is set by how the intensity leaves the price.

## A frequency band no delay law can erase

Write w = D to power −2/(2−α). Then D²w² = w to power α. For every allowed exchangeable law of offsets the cosine average ρ in the [known-path formula](skew.md) is at least 1−D²ω²/2. Hence the effective weight A is at least g−C₁D²ω². On the interval from aw to 2aw, choose a sufficiently small fixed a positive. The lower cusp inequality implies A−η is bounded below by c₁ times w raised to α. Here the baseline weight g/d is strictly below η and receives zero allocation.

Add allocation h equal to a small fixed multiple of w raised to α on that interval. The improvement after subtracting ηh per unit frequency is bounded below by a positive multiple of h², using 1−exp(−h) ≥ h−h²/2. Pay for this by decreasing the original allocation uniformly on a fixed finite-measure set where it is bounded away from zero. The baseline marginal cost there is η and the extra integrated penalty is O((wh)²) by Taylor expansion. Using only the baseline weight outside the added interval is conservative since A ≥ g/d. The added support fits the slack. Thus the lower bound is of order wh², including the same fixed frequency normalization in both costs.

## Suppress the exterior and charge the surplus

Independently on each path use a uniform shift of width D/2 plus floor(D/2) independent uniforms of width one, as in the [price argument](spectral-threshold.md). Away from a fixed neighborhood of zero the integrated gain is exponentially small. Inside it, ρ is nonnegative and 1−ρ ≥ c₂ min(D²ω²,1) by the squared sinc factor. Thus

```math
A-\eta\le C|\omega|^\alpha-c_3\min(D^2\omega^2,1).
```

Shrink the fixed neighborhood so the term with constant penalty makes the right side negative. Positive surplus can occur only for |ω| ≤ C₄w. There the positive intensity increment is O(w to power α). At price η the optimized pointwise value above zero equals A−η−η ln(A/η) for A > η and zero otherwise. It is at most a constant times the squared positive increment. The baseline attains its own price bound, so integrating gives the matching upper order. Counting the width alone misses both the small excess intensity and the cost of reallocating coupling.

## Check the example

Run `python3 verification/check_cusp.py` from the repository root using Python 3.10 or later. The test integrates the exact water-price surplus on a linear cusp with uniform jitter and checks the sixth-power law against the incorrect width-only prediction. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.

[Overview](../README.md) · [Worked example](../learning/README.md#cusp) · [Code](../verification/check_cusp.py)
