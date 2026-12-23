"""Reproduce the physical and reference-state checks for asynchronous storage."""

from argparse import ArgumentParser
from cmath import exp as cexp
from fractions import Fraction
from math import exp, factorial, pi, sqrt


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def two_writes():
    """Compose two noncommuting bright-mode writes, directly as rational matrices."""
    first = ((1, 0), (0, 0))
    second = ((Fraction(1, 2),) * 2,) * 2
    identity = ((1, 0), (0, 1))
    covariance = ((0, 0), (0, 0))
    # Each pulse fills 3/4 of the bright direction. Its state transition
    # reduces the amplitude of that direction by a factor of two.
    for projector in (first, second):
        u = [[identity[i][j] - Fraction(1, 2) * projector[i][j]
              for j in range(2)] for i in range(2)]
        covariance = [[sum(u[i][a] * covariance[a][b] * u[j][b]
                           for a in range(2) for b in range(2))
                       + Fraction(3, 4) * projector[i][j]
                       for j in range(2)] for i in range(2)]
    a, b = covariance[0]
    c, d = covariance[1]
    require((64*a, 64*b, 64*c, 64*d) == (51, 15, 15, 27), "write order")
    determinant = (1 - a) * (1 - d) - b * c
    require(determinant == Fraction(1, 16), "linewidth sum")
    print(f"Two writes    det(I - MM*) = {determinant}  (exact)")


def twice_generator(x, y):
    """Apply 2A to x+iy using integer arithmetic, with separate real and imag parts."""
    rx, ry = [], []
    sx = sy = 0
    for j, (a, b) in enumerate(zip(x, y)):
        detuning = 2*j - 19
        rx.append(-a - detuning*b - 2*sx)
        ry.append(-b + detuning*a - 2*sy)
        sx += a
        sy += b
    return rx, ry


def finite_witness():
    """Certify the two-path example by a Taylor polynomial with an exact norm."""
    n, delay, linewidth = 20, 4, 1
    require(2*n <= 10*delay and 2*n*linewidth <= 50, "joint budgets")
    frobenius_sq = sum(Fraction(1 + (2*j - 19)**2, 4) + j for j in range(n))
    require(frobenius_sq == 860 < 30**2, "generator norm")

    order = 500
    x, y = [1]*n, [0]*n
    sx, sy = [0]*n, [0]*n
    for k in range(order + 1):
        delta = (delay + 1)**(k + 1) - delay**(k + 1)
        sx = [2*(k + 1)*a + delta*b for a, b in zip(sx, x)]
        sy = [2*(k + 1)*a + delta*b for a, b in zip(sy, y)]
        x, y = twice_generator(x, y)
    denominator = 2**order * factorial(order + 1)
    squared = sum(a*a + b*b for a, b in zip(sx, sy))
    estimate = Fraction(squared, denominator**2)
    # Contractivity bounds the state-vector Taylor remainder.
    tail = Fraction(5 * 150**(order + 1), factorial(order + 1))
    require(tail < Fraction(1, 10**44), "Taylor remainder")
    error = tail * (2 + tail)
    require(Fraction(93112, 100000) < estimate - error, "lower endpoint")
    require(estimate + error < Fraction(93113, 100000), "upper endpoint")
    print("T = 4         0.93112 < path fidelity < 0.93113  (certified)")


def two_bin_witness():
    """Bracket the T=4 optimum for a decoder given the entire one-port field."""
    lo = Fraction(1512716, 10**6)
    hi = Fraction(1512717, 10**6)

    def compare(a, b, z):
        # For nonnegative a,b,z and c>0 the sign is that of z-sqrt(a)-sqrt(b).
        c = z*z - a - b
        require(min(a, b, z) >= 0 and c > 0, "squaring preconditions")
        return c*c - 4*a*b

    def residual(z):
        return compare(1 - (z - 1)**2, 1 - z*z/4, z)

    require(1 < lo < hi < 2 and residual(lo) < 0 < residual(hi), "root bracket")
    require(Fraction(57207, 100000) < lo*lo/4 < hi*hi/4 < Fraction(57208, 100000),
            "temporal fidelity interval")

    # Use the lower endpoint to build five Kraus maps, each acting on a
    # neighboring pair. Their squared diagonal entries must fill each column.
    x, y = 1 - (lo - 1)**2, lo*lo/4
    p = (1, x, y, 1 - y, 1 - x, 0)
    column_norm_sq = [0] * 6
    for j in range(5):
        a, b = p[j], 1 - p[j + 1]
        column_norm_sq[j] += a
        column_norm_sq[j + 1] += b
        require(compare(a, b, lo) <= 0, "adjacent-bin overlap")
    require(column_norm_sq == [1]*6, "decoder normalization")

    # A weighted Cauchy bound for arbitrary channels, independent of the root.
    weights = (20, 39, 51, 51, 39, 20)
    mass = sum(Fraction(4*r*s, r + s) for r, s in zip(weights, weights[1:]))
    upper = sum(weights) / mass
    require(upper == Fraction(32450, 56723) < Fraction(57208, 100000),
            "direct Kraus upper bound")
    print("              0.57207 < full-field temporal optimum < 0.57208  (certified)")


def cyclic_choi(m, d):
    """Project the photon half of a maximally entangled state onto Fourier rows."""
    fourier = [[cexp(-2j*pi*k*j/m) / sqrt(m) for j in range(m)] for k in range(m)]
    values = []
    for shift in range(m):
        probability = 0.0
        fidelity = 0.0
        for row in fourier:
            # Unnormalized reference ket for this outcome and this shift.
            ref = [row[(j + shift) % m] / sqrt(d) for j in range(d)]
            probability += sum(abs(z)**2 for z in ref)
            # The output depends only on the outcome and the nominal code.
            norm = sqrt(sum(abs(z)**2 for z in row[:d]))
            output = [z.conjugate() / norm for z in row[:d]]
            # <Phi | ref tensor output>, with no outcome postselection.
            amplitude = sum(a*b for a, b in zip(ref, output)) / sqrt(d)
            fidelity += abs(amplitude)**2
        require(abs(probability - 1) < 1e-12, "Fourier normalization")
        require(abs(fidelity - 1/d) < 1e-12, "entanglement overlap")
        values.append(fidelity)
    print(f"Cycle d = {d}   min over {m} shifts = {min(values):.12f}")


def finite_table():
    """Optional floating-point comparison on the half-shifted frequency grid."""
    import numpy as np
    from scipy.integrate import quad
    from scipy.linalg import expm

    print("  T   modes   total linewidth   path fidelity   translation bound")
    for delay in (4, 10, 20, 40, 80):
        period = delay + sqrt(delay)
        n = 5 * delay
        w = 2*pi*(np.arange(n) - (n - 1)/2) / period
        kappa = 5 / period
        coupling = np.full(n, sqrt(kappa))
        require(2*n <= 10*delay and 2*n*kappa <= 50, "table budgets")
        a = np.diag(-kappa/2 + 1j*w) - kappa*np.tril(np.ones((n, n)), -1)
        np.testing.assert_allclose(a + a.conj().T, -np.outer(coupling, coupling),
                                   atol=1e-13, rtol=0)
        # Integrate the unit box with an augmented constant drive.
        drive = np.zeros((n + 1, n + 1), dtype=complex)
        drive[:n, :n] = a
        drive[:n, n] = -coupling
        start = expm(drive)[:n, n]
        earliest = expm(delay*a) @ start
        fidelity = np.linalg.norm(earliest)**2
        require(0 <= fidelity <= np.linalg.norm(start)**2 + 1e-11 <= 1 + 2e-11,
                "passive ringdown")
        print(f"{delay:3} {2*n:7} {2*n*kappa:17.7f} {fidelity:15.9f}"
              f" {0.5 + 1/delay:16.6f}")

    integral = quad(lambda w: np.sinc(w/(2*pi))**2/pi, 0, 5*pi,
                    epsabs=1e-12, epsrel=1e-12)[0]
    floor = (1 - exp(-5)) * (1 - 4/(5*pi*pi))
    uniform = integral * (1 - exp(-5))
    require(0.91 < floor < uniform < 1, "spectrum and tail")
    print(f"Constant profile integral = {uniform:.9f}   tail bound = {floor:.9f}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--table", action="store_true", help="also run NumPy/SciPy examples")
    args = parser.parse_args()
    two_writes()
    finite_witness()
    two_bin_witness()
    for dimension in (2, 3, 5):
        cyclic_choi(11, dimension)
    if args.table:
        finite_table()
