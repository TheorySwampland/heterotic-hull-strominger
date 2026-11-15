# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4", "scipy==1.18.1", "jax==0.12.0.1"]
# ///
"""Globally positive six-real-coordinate torus search with Sobol diagnostics.

The holomorphic and antiholomorphic derivatives are kept separate. Sobol and
core-point residuals are numerical evidence only, never an existence certificate.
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
from scipy.stats import qmc

from torus_complex_search import (EPS, IDENTITY, EFORM, add_form, cofpolar,
                                 form_from_matrix, star4_matrix, wedge)

jax.config.update("jax_enable_x64", True)

# Real coordinate order is (x1,x2,x3,y1,y2,y3), not interleaved.
FREQUENCIES = np.array([
    [1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0],
    [1, 1, 0, 1, 0, 0], [0, 1, 1, 0, 1, 0], [1, 0, 1, 0, 0, 1],
    [1, 1, 1, 1, 1, 0], [1, -1, 1, 0, 1, 1],
], dtype=float)
XI_NUMPY = FREQUENCIES[:, :3] - 1j * FREQUENCIES[:, 3:]


def polarization():
    us, vs = [], []
    for xi in XI_NUMPY:
        a = np.array([-xi[1].conjugate(), xi[0].conjugate(), 0], dtype=complex)
        if np.linalg.norm(a) < 1e-12:
            a = np.array([1, 0, 0], dtype=complex)
        a /= np.linalg.norm(a)
        b = np.cross(xi, a).conjugate()
        b /= np.linalg.norm(b)
        u, v = (a + b) / np.sqrt(2), (a - b) / np.sqrt(2)
        assert abs(np.vdot(xi, u)) < 1e-14 and abs(np.vdot(xi, v)) < 1e-14
        assert abs(np.vdot(u, v)) < 1e-14
        us.append(u)
        vs.append(v)
    return np.asarray(us), np.asarray(vs)


U, V = polarization()
BASE = jnp.asarray(np.einsum("ai,aj->aij", U, U.conj()) + np.einsum("ai,aj->aij", V, V.conj()))
FORWARD = jnp.asarray(np.einsum("ai,aj->aij", V, U.conj()))
BACKWARD = jnp.asarray(np.einsum("ai,aj->aij", U, V.conj()))
WAVE = jnp.asarray(FREQUENCIES)
XI = jnp.asarray(XI_NUMPY)


def parameters(z, delta):
    phases = jnp.concatenate((jnp.zeros(6), z[:2]))
    weights = 1.5 * (1 - delta) * jax.nn.softmax(jnp.concatenate((z[2:9], jnp.zeros(1))))
    return phases, weights, jnp.exp(z[9])


def h_jets(z, points, delta):
    phases, weights, alpha = parameters(z, delta)
    angles = WAVE @ points.T + phases[:, None]
    exponential = jnp.exp(1j * angles)[..., None, None]
    forward = exponential * FORWARD[:, None]
    backward = jnp.conj(exponential) * BACKWARD[:, None]
    p = BASE[:, None] + forward + backward
    dp = 1j * (forward - backward)
    ddp = -(forward + backward)
    h = delta * IDENTITY + jnp.einsum("a,anij->nij", weights, p)
    hp = .5 * jnp.einsum("a,ak,anij->nkij", weights, XI, dp)
    hb = .5 * jnp.einsum("a,ak,anij->nkij", weights, jnp.conj(XI), dp)
    hpb = .25 * jnp.einsum("a,ak,al,anij->nklij", weights, XI, jnp.conj(XI), ddp)
    hr = jnp.einsum("a,ar,anij->nrij", weights, WAVE, dp)
    return h, hp, hb, hpb, hr, alpha


def metric_jets(z, points, delta):
    h, hp, hb, hpb, hr, alpha = h_jets(z, points, delta)
    g = cofpolar(h, h)
    gp = 2 * cofpolar(h[:, None], hp)
    gb = 2 * cofpolar(h[:, None], hb)
    gpb = 2 * (cofpolar(hp[:, :, None], hb[:, None, :]) + cofpolar(h[:, None, None], hpb))
    gr = 2 * cofpolar(h[:, None], hr)
    return h, g, gp, gb, gpb, gr, alpha


def chern_curvature(g, gp, gb, gpb):
    # The tangent metric is G^T. These inputs already are complex derivatives;
    # there must be NO additional factor 1/4 outside this formula.
    inverse = jnp.linalg.inv(jnp.swapaxes(g, -1, -2))
    cp = inverse[:, None] @ jnp.swapaxes(gp, -1, -2)
    cb = inverse[:, None] @ jnp.swapaxes(gb, -1, -2)
    return -(inverse[:, None, None] @ jnp.swapaxes(gpb, -1, -2)
             - cb[:, None, :] @ cp[:, :, None])


def reference_metric(z, delta):
    _, weights, _ = parameters(z, delta)
    mean_h = delta * IDENTITY + jnp.einsum("a,aij->ij", weights, BASE)
    unit_xi = XI / jnp.linalg.norm(XI, axis=1)[:, None]
    mean_g = cofpolar(mean_h, mean_h) - jnp.einsum("a,ai,aj->ij", weights ** 2, unit_xi, jnp.conj(unit_xi))
    scale = 3 / jnp.real(jnp.trace(mean_g))
    return mean_g, scale


def fields(z, points, delta):
    h, g, gp, gb, gpb, _, alpha = metric_jets(z, points, delta)
    curvature = chern_curvature(g, gp, gb, gpb)
    linear = jnp.einsum("qac,pbd,nabcd->npq", EPS, EPS, gpb)
    quadratic = jnp.einsum("qac,pbd,nabef,ncdfe->npq", EPS, EPS, curvature, curvature)
    return h, g, linear, alpha * quadratic, curvature


def new_derivative_check():
    delta = .03
    z = jnp.asarray(np.r_[.04, -.03, np.linspace(-.1, .1, 7), np.log(.02)])
    points = jnp.asarray([[.31, .52, .74, .29, .81, .45], [.8, .2, .6, .4, .7, .1]])
    h, g, gp, gb, gpb, gr, alpha = [np.asarray(x) for x in metric_jets(z, points, delta)]
    _, _, linear, quadratic, curvature = [np.asarray(x) for x in fields(z, points, delta)]
    assert np.max(np.abs(gr[:, 3:])) > 1e-3
    assert np.max(np.abs(gp - gb)) > 1e-3
    real_indices = [0, 2, 4, 1, 3, 5]
    for n in range(len(points)):
        omega = form_from_matrix(g[n])
        omega2 = wedge(omega, omega)
        f = float(np.linalg.det(g[n]).real ** -.5)
        df = -.5 * f * np.einsum("ij,rji->r", np.linalg.inv(g[n]), gr[n])
        balanced_derivative = {}
        for r in range(6):
            derivative = {}
            add_form(derivative, omega2, df[r])
            add_form(derivative, wedge(omega, form_from_matrix(gr[n, r])), 2 * f)
            add_form(balanced_derivative, wedge({(real_indices[r],): 1}, derivative))
        assert max(abs(value) for value in balanced_derivative.values()) < 3e-11
        exterior = {}
        for a, b, c, d in itertools.product(range(3), repeat=4):
            coefficient = gpb[n, a, b, c, d] + alpha * np.trace(curvature[n, a, b] @ curvature[n, c, d])
            add_form(exterior, wedge(EFORM[a][b], EFORM[c][d]), coefficient)
        assert max(abs(complex(value).imag) for value in exterior.values()) < 3e-11
        assert np.max(np.abs(star4_matrix(exterior) - linear[n] - quadratic[n])) < 3e-11
        tangent_metric = g[n].T
        for a, b in itertools.product(range(3), repeat=2):
            assert np.max(np.abs(curvature[n, a, b].conj().T @ tangent_metric
                                 - tangent_metric @ curvature[n, b, a])) < 3e-11

    # Independent scalar conformal jet with both x and y dependence:
    # R_ab = -(xi_a bar(xi_b)/4) (log q)'' Id.
    base = np.array([[1.3, .1+.2j, 0], [.1-.2j, 1.1, .07j], [0, -.07j, .9]])
    xi = np.array([1-2j, 2+1j, -1-1j])
    theta = .7
    q, q1, q2 = 1+.2*np.cos(theta), -.2*np.sin(theta), -.2*np.cos(theta)
    sg = (q * base)[None]
    sp = (.5 * xi[:, None, None] * q1 * base)[None]
    sb = (.5 * xi.conj()[:, None, None] * q1 * base)[None]
    spb = (.25 * np.outer(xi, xi.conj())[:, :, None, None] * q2 * base)[None]
    got = np.asarray(chern_curvature(jnp.asarray(sg), jnp.asarray(sp), jnp.asarray(sb), jnp.asarray(spb)))[0]
    expected = -.25 * np.outer(xi, xi.conj())[:, :, None, None] * (q2/q-q1*q1/q/q) * np.eye(3)
    assert np.max(np.abs(got-expected)) < 3e-12
    print(json.dumps({"six_derivative_check": "genuine y dependence: direct balance, full exterior anomaly, h-unitarity and scalar conformal jet passed"}), flush=True)


def sobol_points(power, seed):
    return 2*np.pi*qmc.Sobol(d=6, scramble=True, seed=seed).random_base2(power)


def core_points():
    points = [np.zeros(6)]
    for r in range(6):
        for sign in (-1, 1):
            p = np.zeros(6)
            p[r] = sign * .05
            points.append(p % (2*np.pi))
    return np.asarray(points)


def aggregate(evaluate, z, delta, points, chunk):
    g0, scale = [np.asarray(x) for x in reference_metric(jnp.asarray(z), delta)]
    values, vectors = np.linalg.eigh(g0)
    inverse_root = (vectors * values**-.5) @ vectors.conj().T
    sums = np.zeros(3)
    mean_g = np.zeros((3,3), dtype=complex)
    max_error = max_condition = max_h_condition = hermitian_defect = 0.
    minimum_h = np.inf
    for first in range(0, len(points), chunk):
        h, g, linear, quadratic, curvature = [np.asarray(x) for x in evaluate(jnp.asarray(z), jnp.asarray(points[first:first+chunk]))]
        anomaly = linear+quadratic
        sums += np.array([np.sum(np.abs(anomaly)**2), np.sum(np.abs(linear)**2), np.sum(np.abs(quadratic)**2)])
        mean_g += np.sum(g, axis=0)
        max_error = max(max_error, float(np.max(np.abs(anomaly))))
        he = np.linalg.eigvalsh(h)
        minimum_h = min(minimum_h, float(he.min()))
        max_h_condition = max(max_h_condition, float(np.max(he[:,-1]/he[:,0])))
        relative = np.linalg.eigvalsh(inverse_root[None] @ g @ inverse_root[None])
        max_condition = max(max_condition, float(np.max(relative[:,-1]/relative[:,0])))
        hermitian_defect = max(hermitian_defect, float(np.max(np.abs(anomaly-anomaly.conj().swapaxes(-1,-2)))))
    rms = np.sqrt(sums/(9*len(points)))
    return {"count": len(points), "full_anomaly_rms": float(rms[0]), "linear_rms": float(rms[1]),
            "quadratic_rms": float(rms[2]), "relative_anomaly_rms": float(rms[0]/max(rms[1],1e-300)),
            "full_anomaly_max": max_error, "physical_full_anomaly_rms": float(scale*rms[0]),
            "physical_full_anomaly_max": float(scale*max_error), "physical_scale": float(scale),
            "reference_trace": float(np.trace(g0).real), "reference_g_real": g0.real.tolist(),
            "reference_g_imaginary": g0.imag.tolist(), "sample_mean_g_error": float(np.max(np.abs(mean_g/len(points)-g0))),
            "minimum_h_eigenvalue": minimum_h, "maximum_h_condition": max_h_condition,
            "maximum_reference_condition": max_condition, "hermitian_anomaly_defect": hermitian_defect,
            "analytic_h_lower_bound": delta, "analytic_g_lower_bound": delta**2,
            "physical_g_lower_bound": float(scale*delta**2)}


def throttle(duty):
    if duty >= 1:
        return
    source = """import os,signal,sys,time
parent=int(sys.argv[1]); duty=float(sys.argv[2])
try:
    while os.getppid()==parent:
        os.kill(parent,signal.SIGSTOP); time.sleep(.2*(1-duty))
        os.kill(parent,signal.SIGCONT); time.sleep(.2*duty)
except ProcessLookupError:
    pass
"""
    subprocess.Popen([sys.executable,"-c",source,str(os.getpid()),str(duty)])


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--delta",type=float,default=.01)
    parser.add_argument("--phase-bound",type=float,default=.1)
    parser.add_argument("--weight-bound",type=float,default=.5)
    parser.add_argument("--train-power",type=int,default=11)
    parser.add_argument("--diagnostic-power",type=int,default=14)
    parser.add_argument("--chunk",type=int,default=1024)
    parser.add_argument("--max-nfev",type=int,default=40)
    parser.add_argument("--initial-alpha",type=float,nargs="+",default=[.01,.1])
    parser.add_argument("--seed",type=int,default=599)
    parser.add_argument("--duty-cycle",type=float,default=.4)
    parser.add_argument("--check-only",action="store_true")
    parser.add_argument("--skip-check",action="store_true")
    parser.add_argument("--output",required=True)
    args=parser.parse_args()
    if not 0<args.delta<1 or not 0<args.duty_cycle<=1:
        parser.error("delta or duty cycle outside its range")
    throttle(args.duty_cycle)
    print(json.dumps({"pid":os.getpid(),"arguments":vars(args)}),flush=True)
    if not args.skip_check:
        new_derivative_check()
    if args.check_only:
        return
    train_sobol=sobol_points(args.train_power,args.seed)
    probes=core_points()
    train=jnp.asarray(np.concatenate((train_sobol,probes)))
    evaluate=jax.jit(lambda z,points: fields(z,points,args.delta))

    def residual(z):
        _,_,linear,quadratic,_=fields(z,train,args.delta)
        _,scale=reference_metric(z,args.delta)
        anomaly=scale*(linear+quadratic)
        return jnp.concatenate((anomaly.real.ravel(),anomaly.imag.ravel()))/jnp.sqrt(len(train))

    fun=jax.jit(residual)
    jac=jax.jit(jax.jacfwd(residual))
    lower=np.r_[np.full(2,-args.phase_bound),np.full(7,-args.weight_bound),-18.]
    upper=np.r_[np.full(2,args.phase_bound),np.full(7,args.weight_bound),8.]
    rng=np.random.default_rng(args.seed)
    records=[]
    for trial,alpha0 in enumerate(args.initial_alpha):
        z0=np.r_[np.zeros(9),np.log(alpha0)]
        if trial:
            z0[:2]=rng.uniform(-.5*args.phase_bound,.5*args.phase_bound,2)
            z0[2:9]=rng.uniform(-.2*args.weight_bound,.2*args.weight_bound,7)
        initial={"sobol":aggregate(evaluate,z0,args.delta,train_sobol,args.chunk),
                 "core":aggregate(evaluate,z0,args.delta,probes,args.chunk)}
        print(json.dumps({"trial":trial,"initial":initial}),flush=True)
        progress=[]
        stop={"reason":None}
        started=time.monotonic()

        def checkpoint(intermediate_result):
            if intermediate_result.nit%5:
                return
            x=intermediate_result.x
            point={"iteration":int(intermediate_result.nit),"nfev":int(intermediate_result.nfev),
                   "cost":float(intermediate_result.cost),
                   "physical_training_rms":float(np.sqrt(2*intermediate_result.cost/9)),
                   "alpha":float(np.exp(x[9]))}
            progress.append(point)
            interim={"status":"running","pid":os.getpid(),"parameters":x.tolist(),"initial":initial,"progress":progress}
            with open(args.output,"w",encoding="utf-8") as output:
                json.dump({"arguments":vars(args),"frequencies":FREQUENCIES.tolist(),"records":records+[interim]},output,indent=2)
            print(json.dumps({"trial":trial,"checkpoint":point}),flush=True)
            if len(progress)>=3 and point["physical_training_rms"]>1e-6:
                previous=progress[-3]["cost"]
                if (previous-point["cost"])/max(previous,1e-30)<1e-5:
                    stop["reason"]="nonzero_full_residual_plateau"
                    raise StopIteration

        result=least_squares(fun,z0,jac=jac,bounds=(lower,upper),max_nfev=args.max_nfev,
                             ftol=1e-10,xtol=1e-10,gtol=1e-10,x_scale="jac",callback=checkpoint)
        finer=[]
        for seed in (args.seed+10000,args.seed+20000):
            entry=aggregate(evaluate,result.x,args.delta,sobol_points(args.diagnostic_power,seed),args.chunk)
            entry["seed"]=seed
            finer.append(entry)
        phases,weights,alpha=[np.asarray(x) for x in parameters(jnp.asarray(result.x),args.delta)]
        record={"trial":trial,"initial_alpha":alpha0,"initial":initial,"parameters":result.x.tolist(),
                "phases":phases.tolist(),"weights":weights.tolist(),"alpha":float(alpha),
                "seconds":time.monotonic()-started,"status":int(result.status),"nfev":result.nfev,
                "cost":result.cost,"optimality":result.optimality,"message":str(result.message),
                "stop_reason":stop["reason"],"progress":progress,
                "training":aggregate(evaluate,result.x,args.delta,train_sobol,args.chunk),
                "core":aggregate(evaluate,result.x,args.delta,probes,args.chunk),"independent_sobol":finer}
        records.append(record)
        print(json.dumps(record),flush=True)
        with open(args.output,"w",encoding="utf-8") as output:
            json.dump({"arguments":vars(args),"frequencies":FREQUENCIES.tolist(),
                       "version":{"numpy":np.__version__,"scipy":scipy.__version__,"jax":jax.__version__,"python":sys.version},
                       "records":records},output,indent=2)


if __name__=="__main__":
    main()
