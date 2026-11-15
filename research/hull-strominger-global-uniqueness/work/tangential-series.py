"""Exact core coefficient of the new four-real-variable linear model.

Run with ``UV_CACHE_DIR=/tmp/hull-strominger-uv-cache uv run
work/tangential-series.py --order 5`` from this research unit. This is a
formal coefficient calculation, not a global PDE solver.

For tangential frequency k = 1, put zeta = u and eta = -v. The equation is

    (L0 - 4 epsilon d_u d_v - epsilon - u^2 - uv - v^2) p = 1,

where L0(u^a v^b) = lambda_ab u^a v^b and
lambda_ab = 4(a^2 - ab + b^2 + 2a + 2b + 3).

Write p = sum_n p_n, with p_n homogeneous of weighted degree 2n for
weight(u) = weight(v) = 1 and weight(epsilon) = 2. A coefficient indexed
by (a, b) in p_n implicitly multiplies epsilon^(n - (a + b)/2).
Descending normal degree makes the recurrence triangular. All its
summands and divisors are nonnegative, and every divisor is positive.
The displayed c_n is p_n(0, 0, 1), so p(0, epsilon) = sum c_n epsilon^n.
For frequency k, the coefficient is k^(2n) c_n.
"""

import argparse
from fractions import Fraction


def core_coefficient(order: int):
    """Yield exact c_n for n from zero through order."""
    previous = {(0, 0): Fraction(1, 12)}
    yield previous[0, 0]
    for n in range(1, order + 1):
        current = {}
        for degree in range(2 * n, -1, -2):
            for a in range(degree + 1):
                b = degree - a
                numerator = (
                    previous.get((a, b), 0)
                    + previous.get((a - 2, b), 0)
                    + previous.get((a - 1, b - 1), 0)
                    + previous.get((a, b - 2), 0)
                    + 4 * (a + 1) * (b + 1)
                    * current.get((a + 1, b + 1), 0)
                )
                if numerator:
                    eigenvalue = 4 * (
                        a * a - a * b + b * b + 2 * a + 2 * b + 3
                    )
                    current[a, b] = numerator / eigenvalue
        previous = current
        yield current[0, 0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--order", type=int, default=5)
    argument = parser.parse_args()
    if argument.order < 0:
        parser.error("--order must be nonnegative")
    for n, coefficient in enumerate(core_coefficient(argument.order)):
        print(f"c_{n} = {coefficient} ({float(coefficient):.16g})")


if __name__ == "__main__":
    main()
