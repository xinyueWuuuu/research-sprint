"""Check the scope of post-truncation duplicate correction. Standard library only."""

from collections import Counter
from math import exp, isclose, log


def unique(rows):
    seen = set()
    for row in rows:
        if row[0] not in seen:
            seen.add(row[0])
            yield row


def fuse(rows, correct=False):
    counts = Counter(key for key, _, _ in rows)
    terms = [(exp(score - (log(counts[key]) if correct else 0)), value)
             for key, score, value in rows]
    return sum(w*v for w, v in terms) / sum(w for w, _ in terms)


def check(k, m):
    rows = [("A", 1.0, 0)] * m + [("B", 0.8, 1)]
    retained = rows[:k]
    original = fuse(retained)
    after = fuse(retained, correct=True)
    before = fuse(list(unique(rows))[:k])
    if not isclose(after, fuse(list(unique(retained)))):
        raise ArithmeticError("correction differs from deduplication")
    if m < k:
        if not isclose(after, before):
            raise ArithmeticError("correction failed with B present")
    else:
        other = rows[:-1] + [("B", 0.8, 0)]
        if other[:k] != retained or isclose(before, fuse(list(unique(other))[:k])):
            raise ArithmeticError("counterexample failed")
    return original, after, before


if __name__ == "__main__":
    print("k,copies,original,after,before")
    for k in (2, 4):
        for m in range(1, 5):
            print(k, m, *(format(x, ".4f") for x in check(k, m)), sep=",")
