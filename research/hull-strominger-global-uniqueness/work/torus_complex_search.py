# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4", "scipy==1.18.1", "jax==0.12.0.1"]
# ///
"""Exploratory search in complex-Hermitian balanced torus metrics.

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
                  (np.outer(u, v) + np.outer(v, u)) / np.sqrt(2),
                  1j * (np.outer(u, v) - np.outer(v, u)) / np.sqrt(2)):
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
IDENTITY = jnp.eye(3, dtype=jnp.complex128)


def cofpolar(x, y):
    tx = jnp.trace(x, axis1=-2, axis2=-1)
    ty = jnp.trace(y, axis1=-2, axis2=-1)
    xy = x @ y
    txy = jnp.trace(xy, axis1=-2, axis2=-1)
    return .5 * ((tx * ty - txy)[..., None, None] * IDENTITY
                 - tx[..., None, None] * y - ty[..., None, None] * x
                 + xy + y @ x)


def curvature_from_metric(g, dg, ddg):
    # The form is omega = i G_{a bar b} dz_a wedge dbar z_b.
    # The tangent-bundle Hermitian pairing bar(v)^T h w has h = G^T.
    metric = jnp.swapaxes(g, -1, -2)
    dmetric = jnp.swapaxes(dg, -1, -2)
    ddmetric = jnp.swapaxes(ddg, -1, -2)
    inverse = jnp.linalg.inv(metric)
    connection = inverse[:, None] @ dmetric
    return -.25 * (inverse[:, None, None] @ ddmetric
                   - connection[:, None, :] @ connection[:, :, None])


def metric_jets(coefficients, basis):
    b, db, ddb = basis
    h = IDENTITY + jnp.einsum("a,anij->nij", coefficients, b)
    dh = jnp.einsum("a,ankij->nkij", coefficients, db)
    ddh = jnp.einsum("a,anklij->nklij", coefficients, ddb)
    g = cofpolar(h, h)
    dg = 2 * cofpolar(h[:, None], dh)
    ddg = 2 * (cofpolar(dh[:, :, None], dh[:, None, :])
               + cofpolar(h[:, None, None], ddh))
    return h, g, dg, ddg


def fields(coefficients, basis):
    h, g, dg, ddg = metric_jets(coefficients, basis)
    curvature = curvature_from_metric(g, dg, ddg)
    # Swap p,q in the complement epsilon matrix to obtain the ACTUAL flat star.
    linear = .25 * jnp.einsum("qac,pbd,nabcd->npq", EPS, EPS, ddg)
    quadratic = jnp.einsum("qac,pbd,nabef,ncdfe->npq", EPS, EPS,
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
            equation = 2 * jnp.real(jnp.einsum("anij,nij->a", jnp.conj(b), anomaly)) / b.shape[1]
            amplitude_weight = 1.
        else:
            equation = jnp.concatenate((jnp.real(anomaly).ravel(), jnp.imag(anomaly).ravel())) / jnp.sqrt(b.shape[1])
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
    projected = 2 * np.real(np.einsum("anij,nij->a", b.conj(), anomaly)) / b.shape[1]
    imaginary = np.asarray([i for i, key in enumerate(mode_keys(cutoff)) if key[1] == 3])
    return {
        "grid": grid,
        "alpha": float(alpha),
        "coefficient_norm": float(np.linalg.norm(coefficients)),
        "minimum_h_eigenvalue": float(np.linalg.eigvalsh(h).min()),
        "maximum_h_eigenvalue": float(np.linalg.eigvalsh(h).max()),
        "mean_g_real": np.mean(g, axis=0).real.tolist(),
        "mean_g_imaginary": np.mean(g, axis=0).imag.tolist(),
        "imaginary_polarization_norm": float(np.linalg.norm(np.asarray(coefficients)[imaginary])),
        "hermitian_anomaly_defect": float(np.max(np.abs(anomaly - anomaly.conj().swapaxes(-1, -2)))),
        "galerkin_rms": float(np.sqrt(np.mean(projected ** 2))),
        "full_anomaly_rms": float(np.sqrt(np.mean(np.abs(anomaly) ** 2))),
        "full_anomaly_max": float(np.max(np.abs(anomaly))),
        "linear_rms": float(np.sqrt(np.mean(np.abs(linear) ** 2))),
        "quadratic_rms": float(np.sqrt(np.mean(np.abs(alpha * quadratic) ** 2))),
        "curvature_coefficient_max": float(np.max(np.abs(curvature))),
    }


def mode_keys(cutoff):
    modes, _ = modes_and_matrices(cutoff)
    return [(tuple(int(t) for t in k), (i // 2) % 4, parity)
            for i, (k, parity) in enumerate(modes)]


def wedge(left, right):
    result = {}
    for a, ca in left.items():
        for b, cb in right.items():
            if set(a).intersection(b):
                continue
            sign = (-1) ** sum(i > j for i in a for j in b)
            key = tuple(sorted(a + b))
            result[key] = result.get(key, 0) + sign * ca * cb
    return result


def add_form(target, source, scale=1):
    for key, value in source.items():
        target[key] = target.get(key, 0) + scale * value
    return target


DZ = [{(2 * a,): 1, (2 * a + 1,): 1j} for a in range(3)]
DBAR = [{(2 * a,): 1, (2 * a + 1,): -1j} for a in range(3)]
EFORM = [[{key: 1j * value for key, value in wedge(DZ[a], DBAR[b]).items()}
          for b in range(3)] for a in range(3)]


def form_from_matrix(matrix):
    result = {}
    for a in range(3):
        for b in range(3):
            add_form(result, EFORM[a][b], matrix[a, b])
    return result


def star4_matrix(form):
    # omega0 = i sum dz_a dbarz_a gives the real metric 2 sum(dx_a²+dy_a²).
    # Its star on real four-forms is one half the Euclidean complementary star.
    starred = {}
    for key, value in form.items():
        complement = tuple(i for i in range(6) if i not in key)
        sign = (-1) ** sum(i > j for i in key for j in complement)
        starred[complement] = starred.get(complement, 0) + .5 * sign * value
    pairs = list(itertools.combinations(range(6), 2))
    basis = np.asarray([[EFORM[a][b].get(key, 0) for a in range(3) for b in range(3)]
                        for key in pairs])
    vector = np.asarray([starred.get(key, 0) for key in pairs])
    coefficient, *_ = np.linalg.lstsq(basis, vector, rcond=None)
    assert np.max(np.abs(basis @ coefficient - vector)) < 2e-12
    return coefficient.reshape(3, 3)


def exterior_anomaly(g, dg, ddg, curvature, alpha):
    result = {}
    for a, b, c, d in itertools.product(range(3), repeat=4):
        coefficient = .25 * ddg[a, b, c, d] + alpha * np.trace(curvature[a, b] @ curvature[c, d])
        add_form(result, wedge(EFORM[a][b], EFORM[c][d]), coefficient)
    assert max(abs(complex(value).imag) for value in result.values()) < 2e-12
    return star4_matrix(result)


def complex_convention_check():
    basis = grid_basis(1, 5)
    rng = np.random.default_rng(2718)
    coefficients = rng.normal(size=basis[0].shape[0])
    coefficients *= .3 / np.linalg.norm(coefficients)
    h, g, dg, ddg = [np.asarray(x) for x in metric_jets(coefficients, basis)]
    _, _, curvature, linear, quadratic = [np.asarray(x) for x in fields(coefficients, basis)]
    assert np.max(np.abs(h.imag)) > .01
    for n in (0, 13, 42):
        omega = form_from_matrix(g[n])
        omega2 = wedge(omega, omega)
        direct_star = star4_matrix(omega2)
        assert np.max(np.abs(direct_star - 2 * np.linalg.det(g[n]) * np.linalg.inv(g[n]))) < 2e-12
        f = float(np.linalg.det(g[n]).real ** -.5)
        df = -.5 * f * np.einsum("ij,aji->a", np.linalg.inv(g[n]), dg[n])
        balanced_derivative = {}
        for a in range(3):
            derivative = {}
            add_form(derivative, omega2, df[a])
            add_form(derivative, wedge(omega, form_from_matrix(dg[n, a])), 2 * f)
            add_form(balanced_derivative, wedge({(2 * a,): 1}, derivative))
        assert max(abs(value) for value in balanced_derivative.values()) < 2e-12
        direct = exterior_anomaly(g[n], dg[n], ddg[n], curvature[n], .7)
        assert np.max(np.abs(direct - linear[n] - .7 * quadratic[n])) < 2e-12
        metric = g[n].T
        for a, b in itertools.product(range(3), repeat=2):
            assert np.max(np.abs(curvature[n, a, b].conj().T @ metric
                                 - metric @ curvature[n, b, a])) < 2e-12

    # A transpose-sensitive Pauli-matrix jet: the wrong G rather than G^T
    # tangent metric changes a nonzero imaginary mixed curvature-square term.
    g0 = np.eye(3, dtype=complex)[None]
    dg0 = np.zeros((1, 3, 3, 3), dtype=complex)
    ddg0 = np.zeros((1, 3, 3, 3, 3), dtype=complex)
    dg0[0, 0, :2, :2] = .3 * np.array([[0, 1], [1, 0]])
    dg0[0, 1, :2, :2] = .3 * np.array([[0, -1j], [1j, 0]])
    ddg0[0, 2, 2, :2, :2] = .2 * np.diag([1, -1])
    actual = np.asarray(curvature_from_metric(jnp.asarray(g0), jnp.asarray(dg0), jnp.asarray(ddg0)))[0]
    wrong = -.25 * (ddg0[0] - dg0[0][None, :] @ dg0[0][:, None])
    difference = exterior_anomaly(g0[0], dg0[0], ddg0[0], actual, 1) - exterior_anomaly(g0[0], dg0[0], ddg0[0], wrong, 1)
    assert np.max(np.abs(difference)) > 1e-4
    print(json.dumps({"complex_convention_check": "direct exterior balance, star, full anomaly, h-unitarity passed",
                      "transpose_sensitive_difference": float(np.max(np.abs(difference)))}), flush=True)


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
    complex_convention_check()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--cutoff", type=int, default=1)
    parser.add_argument("--grid", type=int, default=7)
    parser.add_argument("--amplitude", type=float, default=.25)
    parser.add_argument("--trials", type=int, default=4)
    parser.add_argument("--max-nfev", type=int, default=100)
    parser.add_argument("--seed", type=int, default=99)
    parser.add_argument("--initial-imaginary-share", type=float,
                        help="Optional fraction of initial squared coefficient norm in the imaginary polarization.")
    parser.add_argument("--initial-json")
    parser.add_argument("--initial-trial", type=int, default=1)
    parser.add_argument("--objective", choices=("galerkin", "full"), default="full")
    parser.add_argument("--self-check-only", action="store_true")
    parser.add_argument("--plateau-rtol", type=float, default=1e-5)
    parser.add_argument("--duty-cycle", type=float, default=.4,
                        help="Average CPU duty fraction; .4 caps an 8-core host below four cores.")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    if not 0 < args.duty_cycle <= 1:
        parser.error("--duty-cycle must be in (0,1]")
    if args.initial_imaginary_share is not None and not 0 < args.initial_imaginary_share < 1:
        parser.error("--initial-imaginary-share must be strictly between zero and one")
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
    if args.self_check_only:
        return
    fun, jac, count = make_problem(args.cutoff, args.grid, args.amplitude, args.objective)
    rng = np.random.default_rng(args.seed)
    records = []
    for trial in range(args.trials):
        coefficients = rng.normal(size=count)
        coefficients *= args.amplitude / np.linalg.norm(coefficients)
        imaginary_mask = np.asarray([key[1] == 3 for key in mode_keys(args.cutoff)])
        if args.initial_imaginary_share is not None:
            share = args.initial_imaginary_share
            coefficients[imaginary_mask] *= args.amplitude * np.sqrt(share) / np.linalg.norm(coefficients[imaginary_mask])
            coefficients[~imaginary_mask] *= args.amplitude * np.sqrt(1 - share) / np.linalg.norm(coefficients[~imaginary_mask])
        alpha0 = (1, 10, 100, 1000)[trial % 4]
        if args.initial_json and trial == 0:
            with open(args.initial_json, encoding="utf-8") as initial_file:
                initial = json.load(initial_file)
            record = initial["records"][args.initial_trial]
            old = dict(zip(mode_keys(initial["arguments"]["cutoff"]), record["coefficients"]))
            coefficients = np.asarray([old.get(key, 0.) for key in mode_keys(args.cutoff)])
            alpha0 = record["alpha"] if "alpha" in record else record["fine"]["alpha"]
        initial_basis = np.asarray(grid_basis(args.cutoff, args.grid)[0])
        initial_h = np.eye(3) + np.einsum("a,anij->nij", coefficients, initial_basis)
        while not args.initial_json and np.linalg.eigvalsh(initial_h).min() < .2:
            coefficients *= .9
            initial_h = np.eye(3) + np.einsum("a,anij->nij", coefficients, initial_basis)
        initial_statistics = {"coefficient_norm": float(np.linalg.norm(coefficients)),
                              "imaginary_polarization_norm": float(np.linalg.norm(coefficients[imaginary_mask])),
                              "minimum_h_eigenvalue": float(np.linalg.eigvalsh(initial_h).min())}
        z0 = np.r_[coefficients, np.log(alpha0)]
        started = time.monotonic()
        progress = []
        control = {"stop_reason": None}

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
                equation = intermediate_result.fun[:18 * args.grid ** 3]
                point["full_anomaly_rms"] = float(np.sqrt(np.sum(equation ** 2) / 9))
            progress.append(point)
            interim = {"status": "running", "coefficients": x[:-1].tolist(),
                       "alpha": point["alpha"], "progress": progress}
            with open(args.output, "w", encoding="utf-8") as output:
                json.dump({"arguments": vars(args), "records": records + [interim]}, output, indent=2)
            print(json.dumps({"checkpoint": point}), flush=True)
            if len(progress) >= 3 and args.objective == "full" and point["full_anomaly_rms"] > 1e-6:
                prior = progress[-3]["cost"]
                if (prior - point["cost"]) / max(prior, 1e-30) < args.plateau_rtol:
                    control["stop_reason"] = "nonzero_full_residual_plateau"
                    raise StopIteration

        result = least_squares(fun, z0, jac=jac, max_nfev=args.max_nfev,
                               bounds=(np.r_[np.full(count, -2.), -9.],
                                       np.r_[np.full(count, 2.), 14.]),
                               ftol=1e-11, xtol=1e-11, gtol=1e-11,
                               x_scale="jac", callback=checkpoint)
        alpha = float(np.exp(result.x[-1]))
        record = {
            "trial": trial, "seed": args.seed, "initial_alpha": alpha0,
            "initial_statistics": initial_statistics,
            "seconds": time.monotonic() - started, "status": int(result.status),
            "nfev": result.nfev, "cost": result.cost,
            "message": str(result.message), "stop_reason": control["stop_reason"],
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
