# Compact torus seed search

An exact finite Fourier ansatz for the logarithms of the diagonal balanced variables cannot produce a nonflat compact seed. The exclusion below uses the mixed anomaly components, not a scalar trace or a numerical residual. It applies at every positive coupling and awaits separate review. It does not exclude a general smooth diagonal solution or a sequence of Fourier approximations with increasing support.

## Exact finite Fourier exclusion

Let \(X=C_1\times C_2\times C_3\) be a product of elliptic curves with its constant holomorphic frame. Consider

\[
\omega=\sum_{i=1}^3g_i\,i\,dz_i\wedge d\bar z_i,
\qquad
g_i=e^{a_j+a_k},
\qquad \{i,j,k\}=\{1,2,3\},
\]

where every \(a_i\) is a real trigonometric polynomial in the real periodic coordinates of \(X\), independent of the elliptic coordinate \(z_i\). This parametrization makes the metric positive and conformally balanced. Constants are allowed, and the Fourier supports need not have a common cutoff or symmetry. The functions may depend on both real coordinates of each permitted elliptic factor.

**Proposition.** If this metric satisfies the Chern anomaly equation with the trivial normalized line bundle, it is constant. Consequently, the fixed corrected class forces it to equal its flat reference. The result holds for every positive coupling.

The proof has three steps.

### Laurent exponential lemma

Suppose \(V,P,Q\) are Laurent polynomials in finitely many variables and

\[
e^V P=Q
\]

on the real torus. If \(V\) is nonconstant, then \(P=Q=0\).

To prove this, first extend the identity to \((\mathbb C^*)^d\). This follows by applying the one-variable identity theorem successively to the torus variables. If \(P\ne0\), choose an integer vector \(n\in\mathbb Z^d\) avoiding the finitely many hyperplanes on which two exponents in the support of \(V\) or \(P\) have the same pairing with \(n\), and also avoiding the hyperplanes pairing a nonzero exponent of \(V\) to zero. Restrict to the complex curve

\[
(t_1,\ldots,t_d)=(t^{n_1},\ldots,t^{n_d}).
\]

The restriction of \(P\) is a nonzero Laurent polynomial and that of \(V\) is nonconstant. The latter has a pole at zero or infinity. Its exponential has an essential singularity there, which multiplication by a nonzero Laurent polynomial cannot remove. This contradicts the Laurent-polynomial nature of \(Q\). Hence \(P=0\), and then \(Q=0\).

This is a statement about the exact analytic functions, not their values at a finite collocation grid.

### Mixed component eliminates mutual dependence

Put \(v_k=\log g_k=a_i+a_j\). For distinct \(i,j,k\), the mixed anomaly component from [the diagonal equation](torus-diagonal.md) is

\[
\partial_i\bar\partial_jg_k
+2\alpha'\sum_l\left(
(v_l)_{k\bar k}(v_l)_{i\bar j}
-(v_l)_{i\bar k}(v_l)_{k\bar j}
\right)=0.
\]

Since \(a_i\) is independent of \(z_i\) and \(a_j\) is independent of \(z_j\),

\[
\partial_i\bar\partial_jv_k=0,
\qquad
\partial_i\bar\partial_jg_k
=e^{v_k}(\partial_i a_j)(\bar\partial_j a_i).
\]

All derivatives of the \(a_i\), and the entire curvature-quadratic sum, are trigonometric polynomials. In Fourier variables the equation therefore has the form

\[
e^{v_k}P_{ij}=Q_{ij},
\qquad P_{ij}=(\partial_i a_j)(\bar\partial_j a_i),
\]

with Laurent-polynomial \(P_{ij},Q_{ij}\). If \(v_k\) is nonconstant, the lemma gives \(P_{ij}=0\). If \(v_k\) is constant, differentiation already gives \(\partial_i a_j=\bar\partial_j a_i=0\). Thus \(P_{ij}=0\) in either case.

The Laurent polynomial ring has no zero divisors. Hence, for every pair \(i\ne j\), either \(\partial_i a_j\equiv0\) or \(\bar\partial_j a_i\equiv0\). Because the \(a_i\) are real, either condition means independence of that entire elliptic coordinate. In particular, two functions cannot depend mutually on each other's elliptic coordinates.

### Dependency graph and the remaining cycle

Draw a directed edge \(i\to j\) exactly when \(a_j\) depends on the elliptic coordinate \(z_i\). There are no loops and no directed two-cycles. A directed graph on three vertices with these properties is either acyclic or is the directed three-cycle.

In the acyclic case, a vertex has no outgoing edge. No \(a_j\), and hence no coefficient of \(\omega\), depends on its elliptic coordinate. The metric is invariant under translations of that factor. The all-coupling rigidity theorem in [explicit branch](explicit-branch.md), which allows arbitrary mixed coefficients and therefore includes this diagonal case, makes \(\omega\) flat and constant.

In the cyclic case, relabel the coordinates so that

\[
a_1=a_1(z_2,\bar z_2),\qquad
a_2=a_2(z_3,\bar z_3),\qquad
a_3=a_3(z_1,\bar z_1).
\]

All three edges are the entire graph; no additional edge is possible without a forbidden two-cycle. The diagonal anomaly component with index pair \((1,2)\) reduces to

\[
e^{a_1}\partial_1\bar\partial_1(e^{a_3})
+2\alpha'(\partial_1\bar\partial_1a_3)
(\partial_2\bar\partial_2a_1)=0.
\]

Integrate over \(C_2\) with its flat area form. The second summand integrates to zero. The positive constant \(\int_{C_2}e^{a_1}\) therefore multiplies \(\partial_1\bar\partial_1(e^{a_3})=0\). A harmonic function on the compact elliptic curve is constant, so \(a_3\) is constant. The graph is then acyclic, and the preceding argument applies. This completes the proof.

## Consequence for a numerical search

A finite Fourier representation of \(a_i=\log q_i\) enforces positivity and balance conveniently, but it cannot contain an exact nonflat zero of the full anomaly operator. In particular, a zero found only at collocation points must be checked away from that grid; aliasing could conceal the nonzero Fourier tail of \(e^{a_j+a_k}\).

This theorem does not give a uniform lower bound on the residual over all Fourier degrees. An increasing-support sequence of finite Fourier logarithms could still approximate a genuine smooth nonflat solution. It also does not apply to finite Fourier \(q_i\) themselves, for which \(\log q_i\) has an infinite Fourier expansion, or to nondiagonal balanced variables. Those are distinct search spaces.

## Nondiagonal numerical search space

The executable [torus_search.py](torus_search.py) instead uses a real symmetric matrix \(H(x_1,x_2,x_3)\) on a product of square elliptic curves, independent of the three imaginary coordinates. It imposes

\[
H>0,\qquad \partial_{x_i}H_{ij}=0,\qquad
\langle H\rangle=I,
\qquad G=\operatorname{cof}H=(\det H)H^{-1}.
\]

For \(\omega=iG_{a b}dz_a\wedge d\bar z_b\), the identity \(H=\sqrt{\det G}\,G^{-1}\) makes conformal balance equivalent to the displayed divergence equation. Positivity and balance are therefore built into the ansatz, apart from the fact that the numerical solver checks positivity on sampled grids rather than proving it globally.

For each nonzero integer frequency \(k\) with \(|k_j|\leq K\), take an orthonormal basis of its real perpendicular plane. The three symmetric matrices on that plane, extended by zero in the \(k\) direction, give three divergence-free polarizations. Their sine and cosine waves give the real unknown coefficients. The \(K=1\) and \(K=2\) spaces have respectively 78 and 372 coefficients. These fields may depend on all three real coordinates and may have nondiagonal metric coefficients; the exact finite-logarithm exclusion above does not apply.

The condition \(\langle H\rangle=I\) selects a balanced parameter for this search. It is not being substituted for the corrected Aeppli condition. If an actual nonflat seed were found, its positive constant average \(\langle G\rangle\) could be chosen once as the reference datum, as in [torus covering](torus-covering.md).

## Full operator used in the computation

All derivatives of \(H\), and then of the quadratic cofactor \(G\), are evaluated analytically from their Fourier coefficients. No finite-difference approximation is used. In the fixed holomorphic frame,

\[
R=\sum_{a,b}F_{ab}\,dz_a\wedge d\bar z_b,
\qquad
F_{ab}=-\frac14\left(G^{-1}G_{ab}-G^{-1}G_bG^{-1}G_a\right),
\]

where \(G_a=\partial_{x_a}G\). The full anomaly, expressed as the coefficient matrix of its flat Hodge dual, is

\[
\mathcal R_{pq}
=\sum_{a,b,c,d}\epsilon_{pac}\epsilon_{qbd}
\left[\frac14(G_{cd})_{ab}
+\alpha'\operatorname{Tr}(F_{ab}F_{cd})\right].
\]

This retains the ordinary endomorphism trace, matrix noncommutativity, and every mixed form component. The normalized trivial line has zero curvature. The implementation is checked against the exact flat metric and an arbitrary-amplitude one-direction diagonal family, for which the curvature-square term vanishes and the linear anomaly coefficients are explicit. Those checks do not certify any numerical candidate.

There are two optimization stages. The Galerkin stage projects \(\mathcal R\) to the retained divergence-free Fourier basis. The full stage minimizes every coefficient of \(\mathcal R\) on an oversampled grid. Both also constrain the coefficient norm to approximately \(0.25\) to keep the search away from the known constant solution, allow \(\alpha'>0\) to vary, and penalize sampled eigenvalues of \(H\) below \(0.05\). The coefficient norm is not a metric norm or a curvature estimate.

## Numerical result

The first four random starts used \(K=1\), a \(7^3\) grid, coefficient norm \(0.25\), and initial couplings \(1,10,100,1000\). Their full coefficient vectors and diagnostics are in [torus_search_run.json](torus_search_run.json). Only the start at coupling 10 reached a very small projected residual. Its full anomaly was still large.

Lifting that projected root to \(K=2\), retaining all old coefficients and initializing new ones at zero, produced another very accurate Galerkin root. The full residual increased under this refinement. A subsequent full-residual correction reduced the error, but did not come close to solving the PDE.

| Stage | Cutoff | Coupling | Fine-grid full RMS | Fine-grid linear RMS | Sampled minimum eigenvalue of \(H\) |
| --- | --- | --- | --- | --- | --- |
| First projected root | 1 | 11.64309 | 0.0214552 | 0.0274082 | 0.82855 |
| Projected refinement | 2 | 12.58440 | 0.0260998 | 0.0341954 | 0.82583 |
| Full-residual correction, 100 evaluations | 2 | 10.02670 | 0.00839948 | 0.0248095 | 0.80874 |

The fine diagnostic grids were \(15^3\) for cutoff one and \(19^3\) for cutoff two. At cutoff two, the projected residual on the optimization grid was about \(10^{-14}\), but the unprojected anomaly RMS was about \(0.0261\). Thus a small finite-dimensional projected residual is not evidence of a solution here. The full-residual correction still had roughly one third of the size of its linear anomaly term and stopped at its evaluation limit.

The refinement and correction coefficients are saved in [torus_search_refine.json](torus_search_refine.json) and [torus_search_full.json](torus_search_full.json). A continuation of the same full-residual problem is recorded separately in [torus_search_continue.json](torus_search_continue.json). At its retained checkpoint after 50 iterations and 51 evaluations, the optimization-grid RMS was \(0.00837773936\), compared with \(0.00837776192\) at the completed solve above: a relative improvement of only \(2.7\times10^{-6}\). Coupling had moved to \(10.0257313\), and positivity remained enforced in the same search space. The process was deliberately stopped on this verified nonzero plateau; it was not restarted after an observation timeout. The saved coefficient vector and five progress checkpoints are resumable, but no further same-space run is justified without a new reason to expect convergence. No new fine-grid validation was performed after the retained checkpoint, so the completed 100-evaluation solve remains the main full-residual diagnostic.

No compact seed, near-solution with controlled error, or a posteriori existence certificate has been obtained. Nor does this finite search establish nonexistence in the nondiagonal family. The useful negative result is that the apparently successful Galerkin roots fail the full equations and do not improve in full residual under the tested mode refinement.

## Reproduction and continuation

From the repository root, the full-residual correction can be reproduced with

```sh
UV_CACHE_DIR=/tmp/hull-strominger-uv-cache uv run research/hull-strominger-global-uniqueness/work/torus_search.py --cutoff 2 --grid 9 --trials 1 --max-nfev 100 --objective full --initial-json research/hull-strominger-global-uniqueness/work/torus_search_refine.json --initial-trial 0 --output /tmp/hull-strominger-full-repeat.json
```

Use `--initial-json <record>` and `--initial-trial <index>` to continue a saved coefficient vector. Dependencies are version-pinned in the script. New dependency caches belong in the temporary directory. A duty-cycle helper limits the search process to 40 percent of the eight-core host, below four cores on average; the final full correction used about 3.1 GB of resident memory. Intermediate iterates are saved every ten solver iterations in later runs.

The next numerical decision should be based on the full residual and its stability under both sampling and mode refinement. Changing the sampled grid alone can expose aliasing, but cannot recover missing Fourier modes. An accurate projected zero should not be promoted to a PDE candidate without these checks.
