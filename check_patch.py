"""Verify the staggered-field upper certificate using integers and fractions."""
import json
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path


SIZE = 1 << 16
C = Q(8313, 20000)
B = Q(668778532, 10**9)


def check(test):
    if not test:
        raise ValueError("invalid patch certificate")


def orbit_tables():
    """The eight symmetries act both on sign words and on monomial masks."""
    tables = []
    for swap in range(2):
        for flip_x in range(2):
            for flip_y in range(2):
                mapping = []
                for i in range(16):
                    x, y = divmod(i, 4)
                    if swap:
                        x, y = y, x
                    mapping.append(1 << (4 * (3-x if flip_x else x)
                                         + (3-y if flip_y else y)))
                a = [0]
                for bit in mapping:
                    a.extend([v | bit for v in a])
                tables.append(a)
    return tables


def shape(mask, sym):
    def normalized(m):
        sites = [divmod(i, 4) for i in range(16) if m >> i & 1]
        x = min(i for i, j in sites)
        y = min(j for i, j in sites)
        return tuple((i-x, j-y) for i, j in sites)
    return min(normalized(a[mask]) for a in sym)


def numbers(obj):
    check(all(str(int(k)) == k and 0 <= int(k) < SIZE and type(v) is int
              for k, v in obj.items()))
    return {int(k): v for k, v in obj.items()}


def main():
    data = json.loads(Path(__file__).with_name("patch.json").read_text())
    den = data["denominator"]
    check(type(den) is int and den > 0)
    d, flips, p = (numbers(data[key]) for key in ("diagonal", "flips", "vector"))
    sym = orbit_tables()
    point, bond = ((0, 0),), ((0, 0), (0, 1))
    totals = defaultdict(int)
    for mask, value in d.items():
        if mask:
            totals[shape(mask, sym)] += value
    for edge, weight in flips.items():
        check(edge and shape(edge, sym) == bond and weight > 0)
    k = Q(sum(flips.values()), den)
    check(k == Q(24199330161, 10**10) and d[0] == -den*k*B)
    check(totals.pop(point) == Q(den, 2))
    check(totals.pop(bond) == den*k/2)
    check(all(v == 0 for v in totals.values()))
    print("Averaged operator checked. k =", k, "B =", B)
    print("Diagonal monomials:", len(d), "flip pairs:", len(flips))

    diag = [d.get(i, 0) for i in range(SIZE)]
    for bit in range(16):
        step = 1 << bit
        for start in range(0, SIZE, 2 * step):
            for i in range(start, start + step):
                a, b = diag[i], diag[i + step]
                diag[i], diag[i + step] = a + b, a - b

    reps = [min(orbit) for orbit in zip(*sym)]
    check(set(reps) == set(p) and min(p.values()) > 0)
    v = [p[r] for r in reps]
    slack = min(
        (C.numerator * den - C.denominator * diag[i]) * v[i]
        - C.denominator * sum(w * v[i ^ e] for e, w in flips.items()
                              if i & e in (0, e))
        for i in range(SIZE)
    )
    check(slack > 0)
    print("Positive vector entries:", len(p), "rows checked:", SIZE)
    print("Minimum integer slack:", slack)
    check(C**2/3 == Q("0.0575883075"))
    print("With strip_pressure:", C**2/3)
    alt = C + k*(B-Q("0.668047"))
    check(alt > 0 and alt**2/3 < Q("0.05808"))
    print("Using only the earlier energy ceiling:", alt**2/3)


if __name__ == "__main__":
    main()
