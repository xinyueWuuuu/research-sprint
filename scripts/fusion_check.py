"""Enumerate independent two-point errors and verify the fusion risk exactly."""

from fractions import Fraction as F
from itertools import product


def risk(s1, s2, w):
    errors = product((-s1, s1), (-s2, s2))
    return sum((w * x + (1 - w) * y) ** 2 for x, y in errors) / 4


def compare(s1, s2, weight):
    a, b = s1**2, s2**2
    baseline = risk(s1, s2, F(1, 2))
    changed = risk(s1, s2, weight)
    optimum = F(b, a + b)
    gap = F((a - b) ** 2, 4 * (a + b))
    if baseline - changed != gap - (a + b) * (weight - optimum) ** 2:
        raise ArithmeticError("enumerated risk disagrees with the derivation")
    return baseline, changed, baseline - changed


if __name__ == "__main__":
    print("case,weight,baseline_mse,variant_mse,gain")
    for name, s2, w in [
        ("equal", 1, F(1, 2)),
        ("unequal", 3, F(9, 10)),
        ("swapped", 3, F(1, 10)),
    ]:
        print(name, w, *compare(1, s2, w), sep=",")
