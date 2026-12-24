"""CPU-only check of a minimum-energy schedule and its sensitivity to error."""
from math import acos, degrees, isclose, sqrt


def terminal(a, u):
    if len(a) != len(u):
        raise ValueError("one input per time step required")
    x = 0.0
    for gain, control in zip(a, u):
        x = gain * x + control
    return x


def sensitivity(a):
    return [terminal(a, [float(i == j) for i in range(len(a))])
            for j in range(len(a))]


def energy(u):
    return sum(x*x for x in u)


def scale(v, k):
    return [x*k for x in v]


def unit(v):
    e = energy(v)
    if e == 0:
        raise ValueError("zero direction")
    return scale(v, 1.0 / sqrt(e))


def solve(h, d):
    if energy(h) == 0:
        if d == 0:
            return [0.0] * len(h)
        raise ValueError("unreachable target")
    return scale(h, d / energy(h))


def main():
    a = [1, 4, 1]
    h = sensitivity(a)
    uniform = [1, 1, 1]
    opt = solve(h, 6)
    for u in [uniform, opt]:
        if not isclose(terminal(a, u), 6):
            raise ArithmeticError("missed target")
        print("u =", u, "terminal =", terminal(a, u), "energy =", energy(u))
    if not isclose(energy(opt), 2):
        raise ArithmeticError("wrong energy")
    threshold = terminal(a, unit(uniform)) / sqrt(energy(h))
    print("cosine threshold =", threshold, "angle =", degrees(acos(threshold)))
    values = [terminal(a, unit(v)) for v in (h, uniform, h[::-1])]
    if not values[0] > values[1] > values[2]:
        raise ArithmeticError("unexpected ordering")
    print("unit norm (correct, uniform, reversed) =", values)


if __name__ == "__main__":
    main()
