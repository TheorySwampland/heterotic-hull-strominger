# /// script
# dependencies = ["numpy"]
# ///
"""Exact fourth-order coefficient for the three-coordinate Hessian obstruction.

Run with `uv run intrinsic-gap-quartic.py`.
See intrinsic-gap.md for the expansion and its geometric interpretation.
All contractions use integer arrays. Fractions are introduced only at the end.
"""

import itertools
from fractions import Fraction

import numpy as np


WAVEVECTOR = [(1, 0, 0), (0, 1, 0), (1, 0, 1), (0, 1, 1)]


def coefficient(sign):
    modes = []
    for vector, amplitude in zip(WAVEVECTOR, [1, 1, 1, sign]):
        vector = np.array(vector, dtype=np.int64)
        # S_k = A / 2 and C_k = i B / 2 for S = Hess(phi), C = D^3(phi).
        matrix = -amplitude * np.einsum("i,j->ij", vector, vector)
        for orientation in [-1, 1]:
            cubic = -orientation * amplitude * np.einsum(
                "i,j,k->ijk", vector, vector, vector
            )
            modes.append((orientation * vector, matrix, cubic))

    sums = [0, 0, 0]
    count = 0
    for first, second, third, fourth in itertools.product(modes, repeat=4):
        if np.any(first[0] + second[0] + third[0] + fourth[0]):
            continue
        count += 1
        a, b, c, d = first[1], second[1], third[2], fourth[2]
        c_trace = np.einsum("ijj->i", c)
        d_trace = np.einsum("ijj->i", d)
        ac = np.einsum("jk,ijk->i", a, c)
        bd = np.einsum("jk,ijk->i", b, d)
        ab = a @ b

        # E4 - F4, with the Fourier factors 1/2 and i removed.
        fourth_order = (
            3 * np.einsum("ia,ijk,ajk", ab, c, d)
            + 3 * np.einsum("ia,jb,ijk,abk", a, b, c, d)
            - ac @ bd
            - 2 * c_trace @ np.einsum("jk,ijk->i", ab, d)
            - 2 * np.einsum("ij,i,j", a, c_trace, bd)
            - c_trace @ ab @ d_trace
        )
        third_order = (
            -3 * np.einsum("ia,ijk,ajk", b, c, d)
            + 2 * c_trace @ bd
            + c_trace @ b @ d_trace
        )
        second_order = np.sum(c * d) - c_trace @ d_trace

        # Common denominator 128 accounts for Fourier amplitudes and the
        # half-density expansion. The minus sign comes from i^2 = -1.
        sums[0] += -8 * int(fourth_order)
        sums[1] += -4 * int(np.trace(a) * third_order)
        sums[2] += -int(
            (np.trace(a) * np.trace(b) - 2 * np.trace(ab)) * second_order
        )

    return count, [Fraction(value, 128) for value in sums]


if __name__ == "__main__":
    for sign in [-1, 1]:
        count, terms = coefficient(sign)
        expected = [Fraction(0), Fraction(sign, 4), Fraction(-3 * sign, 16)]
        assert terms == expected
        print(
            f"sign={sign:+d}; zero-frequency quartets={count}; "
            f"contributions={tuple(map(str, terms))}; total={sum(terms)}"
        )
