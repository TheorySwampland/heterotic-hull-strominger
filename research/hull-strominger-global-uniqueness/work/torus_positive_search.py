# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4", "scipy==1.18.1", "jax==0.12.0.1"]
# ///
"""Bounded search in globally positive rotating-projector torus metrics.

The complex Chern/star implementation is imported unchanged from the previously
checked complex search. Only the positive balanced parameterization is new.
No numerical root is a counterexample without full continuum error control.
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

from torus_complex_search import EPS, IDENTITY, cofpolar, curvature_from_metric

jax.config.update("jax_enable_x64", True)

DIRECTIONS = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1],
                       [1, 1, 0], [1, 0, 1], [0, 1, 1]], dtype=float)


def polarization():
    u, v = [], []
    normal = np.array([0., 0., 1.])
    for k in DIRECTIONS:
        khat = k / np.linalg.norm(k)
        a = np.cross(normal, khat)
        if np.linalg.norm(a) < 1e-12:
            a = np.array([1., 0., 0.])
        else:
            a /= np.linalg.norm(a)
        b = np.cross(khat, a)
        u.append((a + b) / np.sqrt(2))
        v.append((a - b) / np.sqrt(2))
    u, v = np.asarray(u), np.asarray(v)
    assert np.max(np.abs(np.sum(DIRECTIONS * u, axis=1))) < 1e-14
    assert np.max(np.abs(np.sum(DIRECTIONS * v, axis=1))) < 1e-14
    assert np.max(np.abs(np.sum(u * v, axis=1))) < 1e-14
    return u, v


U, V = polarization()
BASE = jnp.asarray(np.einsum("ai,aj->aij", U, U) + np.einsum("ai,aj->aij", V, V))
FORWARD = jnp.asarray(np.einsum("ai,aj->aij", V, U))
BACKWARD = jnp.asarray(np.einsum("ai,aj->aij", U, V))
WAVE = jnp.asarray(DIRECTIONS)


def grid_points(size):
    return jnp.asarray(list(itertools.product(np.arange(size) * 2 * np.pi / size, repeat=3)))


def parameters(z, delta):
    phases = jnp.concatenate((jnp.zeros(3), z[:3]))
    weights = 1.5 * (1 - delta) * jax.nn.softmax(jnp.concatenate((z[3:8], jnp.zeros(1))))
    return phases, weights, jnp.exp(z[8])


def metric_jets(z, points, delta):
    phases, weights, alpha = parameters(z, delta)
    angles = WAVE @ points.T + phases[:, None]
    exponential = jnp.exp(1j * angles)[..., None, None]
    positive = exponential * FORWARD[:, None]
    negative = jnp.conj(exponential) * BACKWARD[:, None]
    projectors = BASE[:, None] + positive + negative
    first = 1j * (positive - negative)
    second = -(positive + negative)
    h = delta * IDENTITY + jnp.einsum("a,anij->nij", weights, projectors)
    dh = jnp.einsum("a,ak,anij->nkij", weights, WAVE, first)
    ddh = jnp.einsum("a,ak,al,anij->nklij", weights, WAVE, WAVE, second)
    g = cofpolar(h, h)
    dg = 2 * cofpolar(h[:, None], dh)
    ddg = 2 * (cofpolar(dh[:, :, None], dh[:, None, :])
               + cofpolar(h[:, None, None], ddh))
    return h, g, dg, ddg, alpha


def fields(z, points, delta):
    h, g, dg, ddg, alpha = metric_jets(z, points, delta)
    curvature = curvature_from_metric(g, dg, ddg)
    linear = .25 * jnp.einsum("qac,pbd,nabcd->npq", EPS, EPS, ddg)
    quadratic = jnp.einsum("qac,pbd,nabef,ncdfe->npq", EPS, EPS, curvature, curvature)
    return h, g, linear, alpha * quadratic, curvature


def reference_metric(z, delta):
    _, weights, _ = parameters(jnp.asarray(z), delta)
    weights = np.asarray(weights)
    mean_h = delta * np.eye(3) + np.einsum("a,aij->ij", weights, np.asarray(BASE))
    mean_g = np.linalg.det(mean_h) * np.linalg.inv(mean_h)
    unit_wave = DIRECTIONS / np.linalg.norm(DIRECTIONS, axis=1)[:, None]
    mean_g -= np.einsum("a,ai,aj->ij", weights ** 2, unit_wave, unit_wave)
    return mean_h, mean_g


def diagnostics(z, delta, grid):
    h, g, linear, quadratic, curvature = [np.asarray(x) for x in fields(jnp.asarray(z), grid_points(grid), delta)]
    anomaly = linear + quadratic
    phases, weights, alpha = [np.asarray(x) for x in parameters(jnp.asarray(z), delta)]
    mean_h, g0 = reference_metric(z, delta)
    values, vectors = np.linalg.eigh(g0)
    inverse_root = (vectors * values ** -.5) @ vectors.conj().T
    relative = np.linalg.eigvalsh(inverse_root[None] @ g @ inverse_root[None])
    h_eigenvalues = np.linalg.eigvalsh(h)
    linear_rms = float(np.sqrt(np.mean(np.abs(linear) ** 2)))
    full_rms = float(np.sqrt(np.mean(np.abs(anomaly) ** 2)))
    reference_trace = float(np.trace(g0).real)
    physical_scale = 3 / reference_trace
    return {
        "grid": grid, "alpha": float(alpha), "phases": phases.tolist(), "weights": weights.tolist(),
        "analytic_h_lower_bound": delta, "analytic_g_lower_bound": delta ** 2,
        "minimum_h_eigenvalue": float(h_eigenvalues.min()),
        "maximum_h_condition": float(np.max(h_eigenvalues[:, -1] / h_eigenvalues[:, 0])),
        "maximum_reference_condition": float(np.max(relative[:, -1] / relative[:, 0])),
        "minimum_relative_eigenvalue": float(relative.min()),
        "maximum_relative_eigenvalue": float(relative.max()),
        "trace_h_error": float(np.max(np.abs(np.trace(h, axis1=-2, axis2=-1) - 3))),
        "mean_g_error": float(np.max(np.abs(np.mean(g, axis=0) - g0))),
        "reference_g_real": g0.real.tolist(), "reference_g_imaginary": g0.imag.tolist(),
        "reference_trace": reference_trace, "scale_to_reference_trace_three": physical_scale,
        "physical_normalized_alpha": float(alpha) * physical_scale,
        "physical_normalized_full_anomaly_rms": full_rms * physical_scale,
        "full_anomaly_rms": full_rms, "full_anomaly_max": float(np.max(np.abs(anomaly))),
        "linear_rms": linear_rms, "quadratic_rms": float(np.sqrt(np.mean(np.abs(quadratic) ** 2))),
        "relative_anomaly_rms": full_rms / max(linear_rms, 1e-300),
        "hermitian_anomaly_defect": float(np.max(np.abs(anomaly - anomaly.conj().swapaxes(-1, -2)))),
        "curvature_coefficient_max": float(np.max(np.abs(curvature))),
    }


def throttle(duty):
    if duty >= 1:
        return
    monitor = """import os, signal, sys, time
parent = int(sys.argv[1]); duty = float(sys.argv[2])
try:
    while os.getppid() == parent:
        os.kill(parent, signal.SIGSTOP)
        time.sleep(.2*(1-duty))
        os.kill(parent, signal.SIGCONT)
        time.sleep(.2*duty)
except ProcessLookupError:
    pass
"""
    subprocess.Popen([sys.executable, "-c", monitor, str(os.getpid()), str(duty)])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--delta", type=float, default=.01)
    parser.add_argument("--phase-bound", type=float, default=.1)
    parser.add_argument("--weight-bound", type=float, default=.5)
    parser.add_argument("--grid", type=int, default=21)
    parser.add_argument("--fine-grid", type=int, default=41)
    parser.add_argument("--max-nfev", type=int, default=40)
    parser.add_argument("--initial-alpha", type=float, nargs="+", default=[1e-4, 1e-2])
    parser.add_argument("--seed", type=int, default=399)
    parser.add_argument("--duty-cycle", type=float, default=.4)
    parser.add_argument("--plateau-rtol", type=float, default=1e-5)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    if not 0 < args.delta < 1 or not 0 < args.duty_cycle <= 1:
        parser.error("delta and duty cycle are outside their positive ranges")
    throttle(args.duty_cycle)
    print(json.dumps({"pid": os.getpid(), "family": "rotating_projector", "arguments": vars(args)}), flush=True)
    points = grid_points(args.grid)

    def residual(z):
        _, _, linear, quadratic, _ = fields(z, points, args.delta)
        anomaly = linear + quadratic
        return jnp.concatenate((jnp.real(anomaly).ravel(), jnp.imag(anomaly).ravel())) / jnp.sqrt(points.shape[0])

    fun = jax.jit(residual)
    jac = jax.jit(jax.jacfwd(residual))
    lower = np.r_[np.full(3, -args.phase_bound), np.full(5, -args.weight_bound), -18.]
    upper = np.r_[np.full(3, args.phase_bound), np.full(5, args.weight_bound), 8.]
    rng = np.random.default_rng(args.seed)
    records = []
    for trial, alpha0 in enumerate(args.initial_alpha):
        z0 = np.r_[np.zeros(8), np.log(alpha0)]
        if trial:
            z0[:3] = rng.uniform(-.5 * args.phase_bound, .5 * args.phase_bound, 3)
            z0[3:8] = rng.uniform(-.2 * args.weight_bound, .2 * args.weight_bound, 5)
        initial = diagnostics(z0, args.delta, args.grid)
        print(json.dumps({"trial": trial, "initial": initial}), flush=True)
        progress = []
        stop = {"reason": None}
        started = time.monotonic()

        def save(intermediate_result):
            if intermediate_result.nit % 5:
                return
            x = intermediate_result.x
            point = {"iteration": int(intermediate_result.nit), "nfev": int(intermediate_result.nfev),
                     "cost": float(intermediate_result.cost),
                     "full_anomaly_rms": float(np.sqrt(2 * intermediate_result.cost / 9)),
                     "alpha": float(np.exp(x[8]))}
            progress.append(point)
            interim = {"status": "running", "pid": os.getpid(), "parameters": x.tolist(),
                       "initial": initial, "progress": progress}
            with open(args.output, "w", encoding="utf-8") as output:
                json.dump({"arguments": vars(args), "records": records + [interim]}, output, indent=2)
            print(json.dumps({"trial": trial, "checkpoint": point}), flush=True)
            if len(progress) >= 3 and point["full_anomaly_rms"] > 1e-6:
                previous = progress[-3]["cost"]
                if (previous - point["cost"]) / max(previous, 1e-30) < args.plateau_rtol:
                    stop["reason"] = "nonzero_full_residual_plateau"
                    raise StopIteration

        result = least_squares(fun, z0, jac=jac, bounds=(lower, upper), max_nfev=args.max_nfev,
                               ftol=1e-10, xtol=1e-10, gtol=1e-10, x_scale="jac", callback=save)
        record = {"trial": trial, "initial": initial, "parameters": result.x.tolist(),
                  "seconds": time.monotonic() - started, "status": int(result.status),
                  "nfev": result.nfev, "cost": result.cost, "optimality": result.optimality,
                  "message": str(result.message), "stop_reason": stop["reason"], "progress": progress,
                  "coarse": diagnostics(result.x, args.delta, args.grid),
                  "fine": diagnostics(result.x, args.delta, args.fine_grid)}
        records.append(record)
        print(json.dumps(record), flush=True)
        with open(args.output, "w", encoding="utf-8") as output:
            json.dump({"arguments": vars(args),
                       "version": {"numpy": np.__version__, "scipy": scipy.__version__,
                                   "jax": jax.__version__, "python": sys.version},
                       "records": records}, output, indent=2)


if __name__ == "__main__":
    main()
