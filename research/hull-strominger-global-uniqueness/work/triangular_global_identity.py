"""Exact covariance diagnostic on an already excluded balanced Gram family.

This is not a seed search. It tests a proposed global sign inequality.
Run with: UV_CACHE_DIR=/tmp/hull-strominger-uv-cache uv run --with sympy python <this-file>
"""

from collections import defaultdict
from itertools import permutations
import sympy as s


ZERO = (0, 0, 0)
a, b = s.symbols("a b", real=True)


def clean(p):
    return {k: v for k, x in p.items() if (v := s.expand(x)) != 0}


def add(*ps):
    out = defaultdict(lambda: s.S.Zero)
    for p in ps:
        for k, value in p.items():
            out[k] += value
    return clean(out)


def scale(c, p):
    return clean({k: c * v for k, v in p.items()})


def mul(p, q):
    out = defaultdict(lambda: s.S.Zero)
    for k, value in p.items():
        for ell, other in q.items():
            out[tuple(x + y for x, y in zip(k, ell))] += value * other
    return clean(out)


def conj(p):
    return {tuple(-x for x in k): s.conjugate(v) for k, v in p.items()}


def derivative(p, j):
    # x-only functions: both partial_j and barpartial_j have this symbol.
    return clean({k: s.I * s.Rational(1, 2) * k[j] * v for k, v in p.items()})


def monomial(k, c=1):
    return {tuple(k): s.sympify(c)}


def mean(p):
    return s.expand(p.get(ZERO, s.S.Zero))


one, zero = monomial(ZERO), {}
chi = monomial((1, 0, 0))
u = add(monomial((0, 0, 1), a), monomial((0, 0, -1), a))
v = add(monomial((0, 1, 0), b), monomial((0, -1, 0), b))
w = add(monomial((0, 0, 1), -a), monomial((0, 0, -1), a))
f = mul(chi, add(w, scale(-1, mul(v, conj(u)))))
g = v
h = mul(conj(chi), u)

L = [[one, f, g], [zero, one, h], [zero, zero, one]]
inverse = [
    [one, scale(-1, f), add(mul(f, h), scale(-1, g))],
    [zero, one, scale(-1, h)],
    [zero, zero, one],
]
H = [[add(*(mul(L[i][k], conj(L[j][k])) for k in range(3)))
      for j in range(3)] for i in range(3)]
G = [[add(*(mul(conj(inverse[k][i]), inverse[k][j]) for k in range(3)))
      for j in range(3)] for i in range(3)]

balance = [add(*(derivative(H[i][j], j) for j in range(3))) for i in range(3)]
assert all(not p for p in balance), "The diagnostic family must be exactly balanced."

alpha = [
    [derivative(f, j) for j in range(3)],
    [derivative(h, j) for j in range(3)],
    [add(derivative(g, j), scale(-1, mul(f, derivative(h, j))))
     for j in range(3)],
]
K = [[add(*(mul(alpha[k][i], conj(alpha[k][j])) for k in range(3)))
      for j in range(3)] for i in range(3)]

mean_H = s.Matrix([[mean(p) for p in row] for row in H])
mean_G = s.Matrix([[mean(p) for p in row] for row in G])
mean_K = s.Matrix([[mean(p) for p in row] for row in K])
weighted_energy = mean(add(*(mul(K[i][j], H[j][i])
                             for i in range(3) for j in range(3))))
covariance = s.factor(weighted_energy - s.trace(mean_K * mean_H))
metric_gap = s.factor(s.trace(mean_G * mean_H) - 3)


def permutation_sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))


# Relative to dV_0 = i dz_1 dz_2 dz_3 dbar_z_1 dbar_z_2 dbar_z_3.
# This is the exact integral of kappa wedge (i partial barpartial kappa).
kappa_energy = s.S.Zero
for r, i, j in permutations(range(3)):
    for t, k, ell in permutations(range(3)):
        sign = permutation_sign((r, i, j)) * permutation_sign((t, k, ell))
        kappa_energy += sign * mean(mul(
            K[r][t], derivative(derivative(K[j][ell], i), k)))
kappa_energy = s.factor(kappa_energy)

print("Exact balance: zero")
print("C = <Tr(KH)> - Tr(<K><H>) =", covariance)
print("S = Tr(<G><H>) - 3 =", metric_gap)
print("C at a=b=1 =", covariance.subs({a: 1, b: 1}))
print("S at a=b=1 =", metric_gap.subs({a: 1, b: 1}))
print("Integral kappa wedge Dkappa =", kappa_energy)
