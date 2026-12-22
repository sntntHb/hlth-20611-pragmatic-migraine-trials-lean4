import random
from fractions import Fraction
rng = random.Random(20611)
for _ in range(5000):
    v = Fraction(rng.randint(20, 500), 1); n1 = Fraction(rng.randint(10, 80), 1); n2 = n1 + Fraction(rng.randint(10, 400), 1)
    assert v / n1 - v / n2 == (v * (n2 - n1)) / (n1 * n2) > 0
    P = Fraction(rng.randint(100, 5000), 1); d1 = Fraction(rng.randint(1, 10), 1); d0 = d1 + Fraction(rng.randint(1, 15), 1)
    assert P * d0 - P * d1 == P * (d0 - d1) > 0
assert Fraction(400, 20) - Fraction(400, 80) == 15
print("HLTH-20611 VERIFY_ALL_PASS (5000 trials)")
