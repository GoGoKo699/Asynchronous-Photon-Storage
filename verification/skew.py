"""Deterministic finite checks for differential delays. Python 3.10+, standard library."""

from cmath import exp as phase
from fractions import Fraction
from itertools import permutations
from math import cos, exp, fsum, log, log1p, pi, sin


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def close(actual, target, message, tol=1e-12):
    require(abs(actual-target) < tol, f"{message}: {actual} versus {target}")


def shared_delay():
    """A normalized two-frequency game with one adversarial delay."""
    def overlap(w, delay, correction):
        return abs(1 + correction * phase(1j*w*delay))**2 / 4

    def mixture(delta):
        return (2*overlap(pi/2, delta, 1) + overlap(pi, delta, -1))/3

    scores = [mixture(j/2000) for j in range(-2000, 2001)]
    close(min(scores), 2/3, "worst coupled delay")
    close(mixture(2/3), 3/4, "interior maximum")
    for w in [pi/2, pi]:
        # One common prior gives a sharp converse on both frequencies.
        coherence = sum(phase(1j*w*t) for t in (-1, 0, 1))/3
        close((1+abs(coherence))/2, 2/3, "common prior")
        # Allowing a separate prior for every frequency would be stronger.
        delay = pi/(2*w)
        close(cos(w*delay), 0, "decorrelation with separate priors")
    for j in range(101):
        x = Fraction(j, 100)
        value = Fraction(1, 2) + (1 + 2*x - 2*x*x)/6
        require(value - Fraction(2, 3) == x*(1-x)/3, "quadratic certificate")
    print("Shared delay  min = 2/3, interior maximum = 3/4")


def phase_corrections():
    """Use all permutations and the traces of actual path corrections."""
    for d in range(2, 7):
        for angle in (0, 0.31, 1.8, pi):
            angles = [0]*(d//2) + [angle]*(d-d//2)
            cases = list(permutations(angles))
            rho = fsum(cos(a[0]-a[1]) for a in cases)/len(cases)
            overlaps = []
            for power in range(d):
                def trace(a):
                    return sum(phase(1j*(a[j]+2*pi*power*j/d)) for j in range(d))

                overlaps.append(fsum(abs(trace(a))**2 for a in cases)/(len(cases)*d*d))
            close(overlaps[0], (1+(d-1)*rho)/d, "identity")
            for score in overlaps[1:]:
                close(score, (1-rho)/d, "nontrivial diagonal correction")
            if angle == pi:
                require(max(overlaps[1:]) > overlaps[0]+0.05, "negative correlation")
    print("Known axes    clock corrections for d = 2 through 6")


def unknown_axes():
    """Rotate one eigenvector of eigenvalue -1 to the uniform superposition."""
    for d in range(2, 7):
        matrix = [[int(i == j)-2/d for j in range(d)] for i in range(d)]
        scores = []
        for a in range(d):
            for b in range(d):
                trace = sum(phase(2j*pi*b*k/d)*matrix[k][(k+a) % d] for k in range(d))
                scores.append(abs(trace/d)**2)
        identity = ((d-2)/d)**2
        close(scores[0], identity, "invariant trace")
        close(fsum(scores[1:])/(d*d-1), (1-identity)/(d*d-1), "mixed Weyl channel")
        if d == 3:
            close(max(scores[0], fsum(scores[1:])/8), 1/9, "unknown axes")
            close((1-identity)/(d-1), 4/9, "known axes in eigenbasis")
    print("Unknown axes  conjugated reflections for d = 2 through 6")


def intensity(w):
    """Fourier integral of the unit box at a nonzero angular frequency."""
    return abs((phase(1j*w)-1)/(1j*w))**2


def active_set(weights, count):
    """Highest weights with total measure one and integrated strength three."""
    top = sorted(range(len(weights)), key=weights.__getitem__, reverse=True)[:count]
    price = exp(fsum(log(weights[j]) for j in top)/count - 3)
    require(min(weights[j] for j in top) > price, "inactive mode in proposed band")
    strengths = [log(weights[j]/price) for j in top]
    close(fsum(strengths)/count, 3, "per-path linewidth")
    return fsum(weights[j]*(1-exp(-q)) for j, q in zip(top, strengths))/count, top


def box(delay, count):
    """Sort the full positive-frequency grid through 5 pi with both corrections."""
    weights = []
    capture = []
    for j in range(5*count):
        w = (j+.5)*pi/count
        z = phase(1j*delay*w)
        power = intensity(w)
        capture.append(power)
        weights.append(power*max(abs(1+z)**2, abs(1-z)**2)/4)
    score, top = active_set(weights, count)
    require(max(top) == count-1, "selected band")
    old_price = exp(fsum(log(capture[j]) for j in top)/count - 3)
    old = fsum(weights[j]*(1-old_price/capture[j]) for j in top)/count
    return score, old


def square_pulse():
    for delay, expected in [(0, .73642102948564), (.25, .70791678985771), (.5, .63182487664845)]:
        coarse, _ = box(delay, 4096)
        fine, old = box(delay, 16384)
        close(fine, expected, "box benchmark", 4e-10)
        require(abs(fine-expected) < abs(coarse-expected), "grid refinement")
        if delay == .5:
            close(old, .63123476203520, "capture profile score", 4e-10)
            require(fine > old + .0005, "capture-only design")
        print(f"Box D={delay:<6g} optimum = {fine:.9f}, capture profile = {old:.9f}")


def large_skew():
    """Check the leading term for one fixed prior, without optimizing over laws."""
    # Independent uniform offsets of two paths give squared-sinc coherence.
    # Integrate the first-order coefficient on [0, 512*pi] against dt/pi.
    # The omitted positive tail is at most 2/(512*pi^2).
    eta = exp(-1)/(2*pi*pi)
    step = pi/128
    terms = []
    for j in range(512*128):
        t = (j+.5)*step
        x = (sin(t/2)/(t/2))**2
        terms.append(x/2 - eta*log1p(x))
    leading = fsum(terms)/128
    n = 32768
    grid = [(j+.5)*pi/n for j in range(3*n)]
    base = [intensity(w)/2 for w in grid]
    baseline, _ = active_set(base, n)
    errors = []
    for delay in (16, 64, 256):
        perturbed = [g*(1+intensity(w*delay)) for g, w in zip(base, grid)]
        value, _ = active_set(perturbed, n)
        scaled = delay*(value-baseline)
        errors.append(abs(scaled-leading))
        print(f"Uniform prior D={delay:3}  scaled gain = {scaled:.7f}")
    require(errors[0] > errors[1] > errors[2], "fixed-prior convergence")
    close(scaled, leading, "fixed-prior coefficient", .002)
    print(f"Uniform prior          truncated coefficient = {leading:.7f}")


def run():
    shared_delay()
    phase_corrections()
    unknown_axes()
    square_pulse()
    large_skew()


if __name__ == "__main__":
    run()
