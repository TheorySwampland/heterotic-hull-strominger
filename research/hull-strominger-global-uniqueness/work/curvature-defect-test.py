# /// script
# dependencies = ["sympy"]
# ///
"""Exact curvature cancellation for the local complex Pogorelov smoothing.

Run with `uv run curvature-defect-test.py`.
The parameter d is reduced to one by the homogeneity in the companion note.
"""

from itertools import product

import sympy as sp


z, zb, w, wb = sp.symbols("z zb w wb")
x, m = sp.symbols("x m", positive=True)
f, g = sp.Function("f"), sp.Function("g")
t = w * wb
a = sp.Rational(1, 4)
potential = z * zb * f(t) + g(t)
holomorphic, antiholomorphic = [z, w], [zb, wb]

metric = sp.Matrix(
    2, 2, lambda i, j: sp.diff(potential, holomorphic[i], antiholomorphic[j])
)
first = [metric.diff(coordinate) for coordinate in holomorphic]
second = [[entry.diff(coordinate) for coordinate in antiholomorphic] for entry in first]


def specialize(expression):
    """Substitute f=(t+1)^a, g=(t+1)^(1-a)/(1-a)^2 after differentiation."""
    for substitution in expression.atoms(sp.Subs):
        derivative = substitution.expr
        if isinstance(derivative, sp.Derivative):
            exponent = a if derivative.expr.func == f else 1 - a
            scale = 1 if derivative.expr.func == f else 1 / (1 - a) ** 2
            order = len(derivative.variables)
            value = scale * sp.prod(exponent - j for j in range(order)) * m ** (exponent - order)
            expression = expression.subs(substitution, value)
    expression = expression.subs({f(t): m**a, g(t): m ** (1 - a) / (1 - a) ** 2})
    return sp.factor(expression.subs({z: x, zb: x, w: sp.sqrt(m - 1), wb: sp.sqrt(m - 1)}))


metric = metric.applyfunc(specialize)
first = [entry.applyfunc(specialize) for entry in first]
second = [[entry.applyfunc(specialize) for entry in row] for row in second]
inverse = sp.simplify(metric.inv())
rho = sp.factor(metric.det())
curvature = {}
for i, j, k, ell in product(range(2), repeat=4):
    curvature[i, j, k, ell] = sp.factor(
        -second[i][j][k, ell]
        + sum(first[i][k, q] * inverse[p, q] * first[j][ell, p] for p, q in product(range(2), repeat=2))
    )

frame = sp.Matrix(
    [[m ** (-a / 2), -a * x * sp.sqrt(m - 1) * m ** (a / 2 - 1) / sp.sqrt(rho)],
     [0, m ** (a / 2) / sp.sqrt(rho)]]
)


def component(indices):
    aa, bb, cc, dd = indices
    return sp.factor(sum(
        value * frame[i, aa] * frame[j, bb] * frame[k, cc] * frame[ell, dd]
        for (i, j, k, ell), value in curvature.items()
    ))


for indices in [(0, 0, 0, 0), (0, 0, 0, 1), (0, 1, 0, 1)]:
    assert component(indices) == 0
b_curvature = component((0, 0, 1, 1))
d_curvature = component((0, 1, 1, 1))
c_curvature = component((1, 1, 1, 1))
defect = sp.factor(-8 * b_curvature**2 - 12 * b_curvature * c_curvature + 12 * d_curvature**2)
y, v = 1 / m, x**2 / m ** sp.Rational(3, 2)
claimed = (27 * v * (y + 3) + 26 * y**2 + 156 * y - 54) / (72 * m ** sp.Rational(7, 2) * rho**4)
assert sp.simplify(defect - claimed) == 0
print("Exact curvature contraction matches the signed density.")

y_symbol, v_symbol = sp.symbols("y v", positive=True)
rho_symbol = 1 + y_symbol / 3 + v_symbol / 4
numerator = 27 * v_symbol * (y_symbol + 3) + 26 * y_symbol**2 + 156 * y_symbol - 54
integrated_v = sp.integrate(numerator / (72 * rho_symbol**4), (v_symbol, 0, sp.oo))
expected_v = 2 * (11 * y_symbol**2 + 66 * y_symbol + 27) / (y_symbol + 3)**3
assert sp.simplify(integrated_v - expected_v) == 0
mass = sp.simplify(sp.integrate(expected_v, (y_symbol, 0, 1)))
assert sp.simplify(mass - (22 * sp.log(sp.Rational(4, 3)) - sp.Rational(7, 2))) == 0
print("Signed mass:", mass)
