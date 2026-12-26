"""Exact check of solution.json: python3 verify.py  (standard library only, integer arithmetic)."""
import json, os
from fractions import Fraction

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "solution.json")
v = json.load(open(path))["values"]
n = len(v)
assert all(type(x) is int and x >= 0 for x in v) and sum(v) > 0

# Exact autoconvolution: pack the heights into one big integer and square it.
B = 16
assert n * max(v) ** 2 < 256**B
a = int.from_bytes(b"".join(x.to_bytes(B, "little") for x in v), "little")
c = (a * a).to_bytes(2 * n * B, "little")
peak = max(int.from_bytes(c[i * B:(i + 1) * B], "little") for i in range(2 * n - 1))

score = Fraction(2 * n * peak, sum(v) ** 2)
up = -(-score.numerator * 10**15 // score.denominator)
print("cells ", n)
print("exact ", f"{score.numerator}/{score.denominator}")
print("value ", f"{up // 10**15}.{up % 10**15:015d} (rounded up)")
