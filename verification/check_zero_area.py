"""Check the spectral zero, the inactive interval and a concrete offset law."""

from cmath import exp
from math import log, sin


def price(power, eta=0.1):
    return power - eta - eta * log(power / eta) if power > eta else 0.0


def spectra(w):
    box = (1 - exp(-1j * w)) / (1j * w) if w else 1
    signed = box * (exp(-1j * w) - 1) / 2**0.5
    return abs(box)**2, abs(signed)**2


for i in range(-400, 401):
    box, signed = spectra(i / 1000)
    assert price(signed) == price(signed / 2) == 0
    assert price(box) > price(box / 2)
assert spectra(0) == (1, 0)


def increment(m):
    total = 0.0
    for i in range(1, 8001):
        w = i / 1000
        rho = (sin(w / 2) / (w / 2))**(2*m)
        baseline = spectra(w)[1] / 2
        total += price(baseline * (1 + rho)) - price(baseline)
    return total / 1000


values = [increment(m) for m in (8, 16, 32)]
assert 0 < values[2] < values[1] < values[0]
print("Positive-frequency price increments on (0, 8]", values, "OK")
