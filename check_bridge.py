"""Exact reduction checks for bridge.md and pointwise.md (standard library).

The mathematical input is Misaki's theorem.  The optional source check matches
the proof interfaces and archived report.  It does not recompile the Lean proof.
"""

from fractions import Fraction as Q
import hashlib
import json
from math import isqrt
from pathlib import Path
import sys


PIN = "6aba3acc6e205d384d44f62d09d2c8766e296099"
EXTERNAL = {
    "Solution.lean": "2043b7a28b45761ac4183ac424f9ef9ba67309dd6c0f0b4b045d91976049014f",
    "XXZ/Results.lean": "72b3d3886c7d7b2e92b436fa5c31c8e1188299b5eda639ed225bcbe2f8dbdad6",
    "docs/verified.txt": "97079037ccf69bd782fbf161f40db9be7a03333f6c8ea70adf61ebf1cb2322fc",
}


def source_check(root):
    texts = {}
    for filename, digest in EXTERNAL.items():
        data = (root / filename).read_bytes()
        assert hashlib.sha256(data).hexdigest() == digest, filename
        texts[filename] = data.decode("utf-8")
    for name in ("periodic", "neel_sum_rule", "neel_lower", "neel_sphere"):
        assert "theorem " + name + " :" in texts["XXZ/Results.lean"]
        assert "XY.Square.Results." + name + "\n" in texts["Solution.lean"]
        report = ("'SquareXXZ." + name + "' depends on axioms: "
                  "[propext, Classical.choice, Quot.sound]")
        assert report in texts["docs/verified.txt"]
    assert "81/10000 ≤ M t (2*t) (4*t)^2/4" in texts["Solution.lean"]
    print("External interface files and recorded axiom reports match", PIN)


def mat(f):
    return tuple(tuple(Q(f(i, j)) for j in range(4)) for i in range(4))


def linear(*terms):
    return mat(lambda i, j: sum(a*M[i][j] for a, M in terms))


def mul(A, B):
    return mat(lambda i, j: sum(A[i][k]*B[k][j] for k in range(4)))


def comm(A, B):
    return linear((1, mul(A, B)), (-1, mul(B, A)))


def kron(A, B):
    return mat(lambda i, j: A[i//2][j//2]*B[i % 2][j % 2])


def check_bond():
    # Occupied state first.  R=i*S_y makes all matrices rational.
    h = Q(1, 2)
    I = ((1, 0), (0, 1))
    X, R, Z = ((0, h), (h, 0)), ((0, h), (-h, 0)), ((h, 0), (0, -h))
    up, down, n = ((0, 1), (0, 0)), ((0, 0), (1, 0)), ((1, 0), (0, 0))
    xx, yy, zz = kron(X, X), linear((-1, kron(R, R))), kron(Z, Z)
    H = linear((1, xx), (1, yy), (1, zz))
    # Opposite sublattice signs on a bond.  Split -2*n over four bonds.
    hop = linear((-h, kron(up, down)), (-h, kron(down, up)))
    assert hop == linear((-1, xx), (-1, yy))
    checker = linear((1, kron(n, n)), (-h, kron(n, I)), (-h, kron(I, n)),
                     (h*h, kron(I, I)))
    assert checker == zz
    assert linear((-1, hop), (1, checker), (-h*h, kron(I, I))) == \
        linear((1, H), (-Q(1, 4), kron(I, I)))
    # Homogeneous quadratic in the two real coefficients.  Three
    # evaluations check both square terms and the mixed coefficient.
    for a, b in ((1, 0), (0, 1), (1, 1)):
        T = linear((a, kron(X, I)), (b, kron(I, X)))
        assert comm(T, comm(H, T)) == linear((-(a-b)**2, yy), (-(a-b)**2, zz))
    print("Bond, gauge, checker correlation and double commutator verified")


def check_shells():
    # Clear J+1 in the shell sum. Coefficients in J, from degree 0 to 2,
    # for 8*(J*(J+1)-sum_{r=1}^J r) and 4*J*(J+1).
    assert tuple(8*(v-Q(v, 2)) for v in (0, 1, 1)) == (0, 4, 4)
    comparisons = 0
    for side in range(4, 66, 2):
        for size in range(1, side*side + 1):
            # J=floor(side/(2*sqrt(size))) by integer square root.
            J = isqrt(side*side // (4*size))
            assert 4*size*J*J <= side*side < 4*size*(J+1)**2
            error = Q(side, 4*size*(J+1)) + Q(J, side)
            assert size*error**2 <= 1
            comparisons += 1
        for r in range(1, side//2 + 1):
            width = (r+1)//2
            points = {(2*j) % side for j in range(width)}
            assert len(points) == width
            assert 2*width-1 <= r
            if r % 2 == 0:
                assert min(r+1, side-r-1) >= r-1
            assert 2*width*(side // width) >= side
    print("Window comparisons:", comparisons)


def check_lower():
    with Path(__file__).with_name("bridge_certificate.json").open(encoding="utf-8") as f:
        data = json.load(f)
    ext = data["external"]
    assert ext["repository"] == "https://github.com/takkyu2/square-xxz-lean"
    assert ext["commit"] == PIN and ext["sha256"] == EXTERNAL
    assert ext["periodic"] == "Solution.lean#L368-L370"
    assert ext["neel_sum_rule"] == "Solution.lean#L857-L859"
    assert ext["neel_lower"] == "Solution.lean#L1099-L1101"
    variables = ["b", "condensate", "bz", "M_squared", "r_squared", "constant"]
    assert data["variables"] == variables
    inputs = data["constraints"]
    assert [row["sign"] for row in inputs] == ["=", "=", "=", "=", ">="]
    assert inputs[2]["source"] == "neel_sum_rule"
    assert inputs[4]["source"] == "neel_lower"
    rows = [tuple(map(Q, entry["row"])) for entry in inputs]
    # Check each supplied premise against bridge.md and the external statements.
    assert rows == [
        (-2, 1, 0, 0, 0, 0),
        (-1, 0, 1, 0, 0, 0),
        (0, 1, 1, -Q(1, 4), 0, 0),
        (0, 0, 0, -Q(1, 4), 1, 0),
        (0, 0, 0, Q(1, 4), 0, -Q(81, 10000)),
    ]
    targets = [(3, 0, 0, -Q(1, 4), 0, 0), (-3, 0, 0, 0, 1, 0),
               (1, 0, 0, 0, 0, -Q(27, 10000))]
    assert len(data["identities"]) == len(targets)
    print("Residual order:", *variables)
    for k, (identity, expected) in enumerate(zip(data["identities"], targets)):
        coeffs = tuple(map(Q, identity["multipliers"]))
        goal = tuple(map(Q, identity["target"]))
        assert len(coeffs) == len(rows) and goal == expected
        # The only inequality premise is last.
        assert coeffs[-1] >= 0 and (k == 2 or coeffs[-1] == 0)
        residual = [sum(a*b for a, b in zip(coeffs, col)) - g
                    for col, g in zip(zip(*rows), goal)]
        print(identity["name"], "residuals", *residual)
        assert residual == [0] * len(variables)
    assert -goal[-1] >= Q(2, 1000)
    print("Given the cited Lean theorems, M for PC-90588 =", -goal[-1])


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) > 2:
        raise SystemExit("Run python3 -I -B check_bridge.py [square-xxz-lean directory]")
    if len(sys.argv) == 2:
        source_check(Path(sys.argv[1]))
    check_bond()
    check_shells()
    check_lower()
