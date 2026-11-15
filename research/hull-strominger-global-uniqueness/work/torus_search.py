# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4", "scipy==1.18.1", "jax==0.12.0.1"]
# ///
"""Exploratory Galerkin search in real-symmetric balanced torus metrics.

The solver retains the full Chern curvature matrix and every anomaly component.
Its finite-mode roots are candidates only: an independent finer-grid residual is
reported, and no existence conclusion follows from this numerical program.
"""

import argparse
import itertools
import json
import os
import subprocess
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("XLA_FLAGS", "--xla_cpu_multi_thread_eigen=false")

import jax
import jax.numpy as jnp
import numpy as np
import scipy
from scipy.optimize import least_squares

jax.config.update("jax_enable_x64", True)


def modes_and_matrices(cutoff):
    modes = []
    matrices = []
    for k in itertools.product(range(-cutoff, cutoff + 1), repeat=3):
        if not any(k) or next(t for t in k if t) < 0:
            continue
        k = np.asarray(k, dtype=float)
        khat = k / np.linalg.norm(k)
        axis = np.eye(3)[np.argmin(np.abs(khat))]
        u = np.cross(khat, axis)
        u /= np.linalg.norm(u)
        v = np.cross(khat, u)
        for b in (np.outer(u, u), np.outer(v, v),
                  (np.outer(u, v) + np.outer(v, u)) / np.sqrt(2)):
            for parity in (0, 1):
                modes.append((k, parity))
                matrices.append(b)
    return modes, np.asarray(matrices)


def grid_basis(cutoff, grid):
    modes, matrices = modes_and_matrices(cutoff)
    points = np.asarray(list(itertools.product(
        np.arange(grid) * (2 * np.pi / grid), repeat=3)))
    b, db, ddb = [], [], []
    for (k, parity), matrix in zip(modes, matrices):
        phase = points @ k
        wave = np.cos(phase) if parity == 0 else np.sin(phase)
        dwave = -np.sin(phase) if parity == 0 else np.cos(phase)
        b.append(wave[:, None, None] * matrix)
        db.append(dwave[:, None, None, None] * k[None, :, None, None] * matrix)
        ddb.append(-wave[:, None, None, None, None]
                   * np.outer(k, k)[None, :, :, None, None] * matrix)
    return tuple(jnp.asarray(x) for x in (np.asarray(b), np.asarray(db), np.asarray(ddb)))


EPS = np.zeros((3, 3, 3))
for p in itertools.permutations(range(3)):
    EPS[p] = (-1) ** sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))
EPS = jnp.asarray(EPS)
IDENTITY = jnp.eye(3)


def cofpolar(x, y):
    tx = jnp.trace(x, axis1=-2, axis2=-1)
    ty = jnp.trace(y, axis1=-2, axis2=-1)
    xy = x @ y
    txy = jnp.trace(xy, axis1=-2, axis2=-1)
    return .5 * ((tx * ty - txy)[..., None, None] * IDENTITY
                 - tx[..., None, None] * y - ty[..., None, None] * x
                 + xy + y @ x)


def fields(coefficients, basis):
    b, db, ddb = basis
    h = IDENTITY + jnp.einsum("a,anij->nij", coefficients, b)
    dh = jnp.einsum("a,ankij->nkij", coefficients, db)
    ddh = jnp.einsum("a,anklij->nklij", coefficients, ddb)
    g = cofpolar(h, h)
    dg = 2 * cofpolar(h[:, None], dh)
    ddg = 2 * (cofpolar(dh[:, :, None], dh[:, None, :])
               + cofpolar(h[:, None, None], ddh))
    invg = jnp.linalg.inv(g)
    connection = invg[:, None] @ dg
    # F_ab is the coefficient of dz_a wedge dbar z_b in R.
    curvature = -.25 * (invg[:, None, None] @ ddg
                         - connection[:, None, :] @ connection[:, :, None])
    linear = .25 * jnp.einsum("pac,qbd,nabcd->npq", EPS, EPS, ddg)
    quadratic = jnp.einsum("pac,qbd,nabef,ncdfe->npq", EPS, EPS,
                           curvature, curvature)
    return h, g, curvature, linear, quadratic


def make_problem(cutoff, grid, amplitude, objective):
    basis = grid_basis(cutoff, grid)
    b = basis[0]

    def residual(z):
        h, _, _, linear, quadratic = fields(z[:-1], basis)
        alpha = jnp.exp(z[-1])
        anomaly = linear + alpha * quadratic
        if objective == "galerkin":
            equation = 2 * jnp.einsum("anij,nij->a", b, anomaly) / b.shape[1]
            amplitude_weight = 1.
        else:
            equation = anomaly.ravel() / jnp.sqrt(b.shape[1])
            amplitude_weight = 10.
        amplitude_residual = amplitude_weight * (jnp.sum(z[:-1] ** 2) - amplitude ** 2)
        minimum_eigenvalue = jnp.linalg.eigvalsh(h)[:, 0]
        positivity = 10 * jnp.minimum(minimum_eigenvalue - .05, 0)
        return jnp.concatenate((equation, jnp.asarray([amplitude_residual]), positivity))

    residual_jit = jax.jit(residual)
    jacobian_jit = jax.jit(jax.jacfwd(residual))
    return residual_jit, jacobian_jit, b.shape[0]


def diagnostics(coefficients, alpha, cutoff, grid):
    basis = grid_basis(cutoff, grid)
    h, g, curvature, linear, quadratic = [np.asarray(x) for x in fields(coefficients, basis)]
    anomaly = linear + alpha * quadratic
    b = np.asarray(basis[0])
    projected = 2 * np.einsum("anij,nij->a", b, anomaly) / b.shape[1]
    return {
        "grid": grid,
        "alpha": float(alpha),
        "coefficient_norm": float(np.linalg.norm(coefficients)),
        "minimum_h_eigenvalue": float(np.linalg.eigvalsh(h).min()),
        "maximum_h_eigenvalue": float(np.linalg.eigvalsh(h).max()),
        "mean_g": np.mean(g, axis=0).tolist(),
        "galerkin_rms": float(np.sqrt(np.mean(projected ** 2))),
        "full_anomaly_rms": float(np.sqrt(np.mean(anomaly ** 2))),
        "full_anomaly_max": float(np.max(np.abs(anomaly))),
        "linear_rms": float(np.sqrt(np.mean(linear ** 2))),
        "quadratic_rms": float(np.sqrt(np.mean((alpha * quadratic) ** 2))),
        "curvature_coefficient_max": float(np.max(np.abs(curvature))),
    }


def mode_keys(cutoff):
    modes, _ = modes_and_matrices(cutoff)
    return [(tuple(int(t) for t in k), (i // 2) % 3, parity)
            for i, (k, parity) in enumerate(modes)]


def self_check():
    basis = grid_basis(1, 7)
    count = basis[0].shape[0]
    zero = np.zeros(count)
    _, _, _, linear, quadratic = fields(zero, basis)
    assert np.max(np.abs(np.asarray(linear))) == 0
    assert np.max(np.abs(np.asarray(quadratic))) == 0
    keys = mode_keys(1)
    coefficients = zero.copy()
    coefficients[keys.index(((1, 0, 0), 0, 0))] = .2
    coefficients[keys.index(((1, 0, 0), 1, 0))] = -.1
    _, _, _, linear, quadratic = fields(coefficients, basis)
    assert np.max(np.abs(np.asarray(quadratic))) < 1e-14
    # In this basis the first transverse vector is e3 and the second is -e2.
    points = np.asarray(list(itertools.product(np.arange(7) * (2 * np.pi / 7), repeat=3)))
    expected = np.zeros_like(np.asarray(linear))
    expected[:, 2, 2] = -.2 * np.cos(points[:, 0]) / 4
    expected[:, 1, 1] = .1 * np.cos(points[:, 0]) / 4
    assert np.max(np.abs(np.asarray(linear) - expected)) < 1e-14
    print(json.dumps({"self_check": "flat and one-direction exact formulas passed"}), flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cutoff", type=int, default=1)
    parser.add_argument("--grid", type=int, default=7)
    parser.add_argument("--amplitude", type=float, default=.25)
    parser.add_argument("--trials", type=int, default=4)
    parser.add_argument("--max-nfev", type=int, default=100)
    parser.add_argument("--seed", type=int, default=99)
    parser.add_argument("--initial-json")
    parser.add_argument("--initial-trial", type=int, default=1)
    parser.add_argument("--objective", choices=("galerkin", "full"), default="galerkin")
    parser.add_argument("--duty-cycle", type=float, default=.4,
                        help="Average CPU duty fraction; .4 caps an 8-core host below four cores.")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    if not 0 < args.duty_cycle <= 1:
        parser.error("--duty-cycle must be in (0,1]")
    if args.duty_cycle < 1:
        # The helper exits when this process exits. It is deliberately not killed
        # from here, which avoids a race leaving the search stopped without a helper.
        monitor = """import os, signal, sys, time
parent = int(sys.argv[1]); duty = float(sys.argv[2])
try:
    while os.getppid() == parent:
        os.kill(parent, signal.SIGSTOP)
        time.sleep(.2 * (1-duty))
        os.kill(parent, signal.SIGCONT)
        time.sleep(.2 * duty)
except ProcessLookupError:
    pass
"""
        subprocess.Popen([sys.executable, "-c", monitor, str(os.getpid()), str(args.duty_cycle)])
    self_check()
    fun, jac, count = make_problem(args.cutoff, args.grid, args.amplitude, args.objective)
    rng = np.random.default_rng(args.seed)
    records = []
    for trial in range(args.trials):
        coefficients = rng.normal(size=count)
        coefficients *= args.amplitude / np.linalg.norm(coefficients)
        alpha0 = (1, 10, 100, 1000)[trial % 4]
        if args.initial_json and trial == 0:
            with open(args.initial_json, encoding="utf-8") as initial_file:
                initial = json.load(initial_file)
            record = initial["records"][args.initial_trial]
            old = dict(zip(mode_keys(initial["arguments"]["cutoff"]), record["coefficients"]))
            coefficients = np.asarray([old.get(key, 0.) for key in mode_keys(args.cutoff)])
            alpha0 = record["alpha"] if "alpha" in record else record["fine"]["alpha"]
        z0 = np.r_[coefficients, np.log(alpha0)]
        started = time.monotonic()
        progress = []

        def checkpoint(intermediate_result):
            if intermediate_result.nit % 10:
                return
            x = intermediate_result.x
            point = {"iteration": int(intermediate_result.nit),
                     "nfev": int(intermediate_result.nfev),
                     "cost": float(intermediate_result.cost),
                     "alpha": float(np.exp(x[-1])),
                     "coefficient_norm": float(np.linalg.norm(x[:-1]))}
            if args.objective == "full":
                equation = intermediate_result.fun[:9 * args.grid ** 3]
                point["full_anomaly_rms"] = float(np.sqrt(np.sum(equation ** 2) / 9))
            progress.append(point)
            interim = {"status": "running", "coefficients": x[:-1].tolist(),
                       "alpha": point["alpha"], "progress": progress}
            with open(args.output, "w", encoding="utf-8") as output:
                json.dump({"arguments": vars(args), "records": records + [interim]}, output, indent=2)
            print(json.dumps({"checkpoint": point}), flush=True)

        result = least_squares(fun, z0, jac=jac, max_nfev=args.max_nfev,
                               bounds=(np.r_[np.full(count, -2.), -9.],
                                       np.r_[np.full(count, 2.), 14.]),
                               ftol=1e-11, xtol=1e-11, gtol=1e-11,
                               x_scale="jac", callback=checkpoint)
        alpha = float(np.exp(result.x[-1]))
        record = {
            "trial": trial, "seed": args.seed, "initial_alpha": alpha0,
            "seconds": time.monotonic() - started, "status": int(result.status),
            "nfev": result.nfev, "cost": result.cost,
            "optimality": result.optimality, "coefficients": result.x[:-1].tolist(),
            "progress": progress,
            "coarse": diagnostics(result.x[:-1], alpha, args.cutoff, args.grid),
            "fine": diagnostics(result.x[:-1], alpha, args.cutoff, 2 * args.grid + 1),
        }
        records.append(record)
        print(json.dumps({k: v for k, v in record.items() if k != "coefficients"}), flush=True)
        with open(args.output, "w", encoding="utf-8") as output:
            json.dump({"arguments": vars(args),
                       "version": {"numpy": np.__version__, "scipy": scipy.__version__,
                                   "jax": jax.__version__, "python": sys.version},
                       "records": records}, output, indent=2)


if __name__ == "__main__":
    main()
