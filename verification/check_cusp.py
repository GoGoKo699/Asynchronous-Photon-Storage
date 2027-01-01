"""The test integrates the exact water-price surplus on a linear cusp with uniform jitter and checks the sixth-power law against the incorrect width-only prediction."""
from math import sin, log1p

def score(D):
    w = D**(-2)
    total = 0.
    for j in range(8000):
        x = (j+.5)*32*w/8000
        t = D*x/2
        gain = (1+x)*(1+(sin(t)/t)**2)/2-1
        if gain > 0:
            total += gain-log1p(gain)
    return total*32*w/8000

a, b = score(128), score(256)
print(a/b)
assert 62 < a/b < 66
print("OK")
