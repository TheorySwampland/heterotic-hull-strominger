# Complex Hermitian torus search

This search adds the imaginary transverse polarization missing from [the real-symmetric search](torus-search.md). It retains the full Chern anomaly equation. Matrix conventions are derived before numerical optimization because the real-symmetric tests cannot detect a transpose error. No compact nonflat solution or counterexample is established by the computations below.

## Metric and connection convention

Write the positive form as

\[
\omega=iG_{a\bar b}\,dz_a\wedge d\bar z_b,
\qquad G=G^*>0.
\]

For the tangent Hermitian pairing written as \(h(\bar v,w)=\bar v^T h w\), the matrix is \(h=G^T\). Therefore the Chern connection in that column-vector convention is

\[
\Gamma=h^{-1}\partial h
=\bigl((\partial G)G^{-1}\bigr)^T.
\]

The coefficients depend only on \(x_a=\operatorname{Re}z_a\), so \(\partial_a=\bar\partial_a=\tfrac12\partial_{x_a}\). If \(R=\sum F_{ab}\,dz_a\wedge d\bar z_b\), then

\[
F_{ab}=-\frac14
\left(G_{ab}G^{-1}-G_aG^{-1}G_bG^{-1}\right)^T.
\tag{1}
\]

The transpose cannot simply be omitted from the tangent metric and then forgotten: replacing \(h\) by \(G\) changes complex mixed components of the curvature square. Transposition of each endomorphism inside \(\operatorname{Tr}(F_{ab}F_{cd})\) is harmless only when the accompanying matrix-product order is treated consistently.

## Balanced variable and the Hodge star

With the standard flat reference,

\[
*_0\omega^2=2\operatorname{adj}G,
\qquad
H=\sqrt{\det G}\,G^{-1},
\qquad G=\operatorname{adj}H.
\]

Here matrices on the right represent real \((1,1)\)-forms using the same \(i\,dz_a\wedge d\bar z_b\) convention. For coefficients independent of all imaginary coordinates, conformal balance is exactly

\[
\sum_a\partial_{x_a}H_{ab}=0.
\]

The search takes \(\langle H\rangle=I\) and expands the remaining Hermitian matrix in divergence-free Fourier modes. For each nonzero real frequency \(k\), choose real orthonormal \(u,v\perp k\). Its four real Hermitian transverse polarizations are

\[
uu^T,\qquad vv^T,\qquad
\frac{uv^T+vu^T}{\sqrt2},\qquad
\frac{i(uv^T-vu^T)}{\sqrt2}.
\]

The last polarization is new. Sine and cosine coefficients are real, so every field remains Hermitian. With all \(|k_a|\leq1\), there are 104 real unknown coefficients, compared with 78 in the old real-symmetric search. Dependence on the imaginary coordinates is still excluded; this is a larger matrix sector, not the space of all Hermitian metrics on the six-real-dimensional torus.

For a \((2,2)\)-form written as \(\sum T_{abcd}E_{ab}\wedge E_{cd}\), where \(E_{ab}=i\,dz_a\wedge d\bar z_b\), the coefficient matrix of its actual flat star is

\[
(*_0T)_{pq}=\sum_{a,b,c,d}\epsilon_{qac}\epsilon_{pbd}T_{abcd}.
\tag{2}
\]

The common unstarred complementary-index matrix has its two free indices reversed. In particular, the full anomaly matrix used here is

\[
\mathcal R_{pq}
=\sum_{a,b,c,d}\epsilon_{qac}\epsilon_{pbd}
\left[\frac14(G_{cd})_{ab}
+\alpha'\operatorname{Tr}(F_{ab}F_{cd})\right],
\tag{3}
\]

with \(F\) from (1). It includes every diagonal and mixed component. The trivial normalized line metric has zero curvature; no independent tangent HYM equation is imposed.

## Direct convention check

The separate executable [torus_complex_search.py](torus_complex_search.py) implements (1)–(3) literally, using \(h=G^T\) before computing the Chern curvature. Its checks use an exterior-algebra implementation in the six real covectors \(dx_1,dy_1,dx_2,dy_2,dx_3,dy_3\), independent of the epsilon contraction used by the solver.

For the reference \(\omega_0=i\sum dz_a\wedge d\bar z_a\), the real metric is \(2\sum(dx_a^2+dy_a^2)\); its star on real four-forms is one half the Euclidean complementary star. Direct wedge expansion at genuinely complex, noncommuting balanced Fourier jets confirms:

* \(*_0\omega^2=2\operatorname{adj}G\).
* \(d(\|\Omega\|_\omega\omega^2)=0\) for the divergence-free Hermitian parameterization.
* The entire exterior anomaly agrees with (3), including imaginary mixed coefficients.
* \(F_{ab}^*h=hF_{ba}\), the coefficient form of Chern unitarity.

A further transpose-sensitive jet has \(G=I\), first derivatives \(G_1=0.3\sigma_x\), \(G_2=0.3\sigma_y\), and second derivative \(G_{33}=0.2\sigma_z\) in a two-dimensional fiber block. Using the wrong tangent metric changes a mixed anomaly coefficient by \(0.009\); the check detects that difference. This jet is a convention test, not a balanced solution candidate.

The checks pass at double precision to the stated \(2\times10^{-12}\) tolerances. They verify the finite implementation of these conventions, not existence or continuum positivity of an optimized metric.

## Search protocol

The initial batch uses random mixed real and imaginary coefficients with norm \(0.25\), cutoff one, a \(7^3\) optimization grid, and three starting couplings \(1,10,100\). The objective is the full matrix anomaly from the start, rather than only its retained Fourier projection. It also enforces the coefficient norm and penalizes sampled eigenvalues of \(H\) below \(0.05\).

Every completed trial is evaluated independently on a \(15^3\) grid. The reported full RMS is \(\sqrt{\operatorname{mean}|\mathcal R_{pq}|^2}\), not a projected error. The code stores the real and imaginary parts of the mean metric separately, the remaining imaginary-polarization norm, and the Hermitian defect of the anomaly matrix. All coefficients and progress checkpoints are retained in [torus_complex_run.json](torus_complex_run.json).

The search is limited to four cores on average by its duty-cycle helper. The observed resident memory in the first batch was about 2.2 GB. Dependencies are version-pinned, and caches are directed to `/tmp/hull-strominger-uv-cache`.

The exact constant-real-part plus imaginary-sector rigidity result in [skew sector](skew-sector.md) excludes a simpler family. The current starts vary both sectors and therefore do not assume that excluded ansatz.

## Small-amplitude outcome

All three initial trials stopped at 60 function evaluations. Their finer-grid diagnostics were:

| Initial coupling | Final coupling | Full anomaly RMS | RMS relative to linear term | Imaginary coefficient norm | Sampled minimum eigenvalue of \(H\) |
| --- | --- | --- | --- | --- | --- |
| 1 | 57.25093 | 0.00683158 | 0.373 | \(5.69\times10^{-12}\) | 0.84311 |
| 10 | 7.75378 | 0.00812995 | 0.381 | \(2.93\times10^{-19}\) | 0.86751 |
| 100 | 30.10582 | 0.00833533 | 0.524 | \(6.02\times10^{-14}\) | 0.84119 |

Every trial drove the imaginary sector effectively to zero. The full residual remained a large fraction of its linear term; none was a near-solution suitable for a posteriori certification. The extra polarization therefore did not produce a new complex candidate in this batch. This is an observation about the tested optimization basins, not an analytic theorem that every mixed complex solution is real.

Because the original coefficient norm was small, a separate bounded batch at norm \(0.6\) was used to probe stronger mixed coupling. Its two random starts assign equal initial squared norm to the real and imaginary polarizations, use initial couplings 1 and 10, and retain the same full-residual objective and positivity penalty. If needed, initial coefficients are uniformly reduced until the sampled minimum eigenvalue exceeds \(0.2\); the actual starting norm is recorded. No exact nonzero imaginary-norm constraint is imposed during optimization. Those records are saved in [torus_complex_high.json](torus_complex_high.json).

## Higher-amplitude outcome

Both higher-amplitude starts were positive on the initial grid without rescaling, with imaginary coefficient norm \(0.424264\). They each completed the prescribed 60 evaluations:

| Initial coupling | Final coupling | Fine full anomaly RMS | RMS relative to linear term | Final imaginary coefficient norm | Fine sampled minimum eigenvalue of \(H\) |
| --- | --- | --- | --- | --- | --- |
| 1 | 14.57951 | 0.0178156 | 0.521 | 0.00549490 | 0.67291 |
| 10 | 7.42712 | 0.0156473 | 0.362 | \(8.39\times10^{-11}\) | 0.53863 |

The second run was approaching a nonzero residual plateau. The first still had optimizer optimality approximately \(6.4\times10^{-3}\) when its evaluation budget ended, so it is not being described as a verified stationary minimum. Its imaginary component nevertheless had decreased to roughly 1.3 percent of its initial norm. The final sampled matrices were positive, but this does not certify positivity between sample points.

None of the five trials produced a small full residual. Four returned to the real-symmetric sector to numerical precision, and the remaining higher-amplitude run retained only a small imaginary component while its full error was still more than half of the linear term. The higher-amplitude fine-grid errors were larger than their optimization-grid errors, reinforcing the need to retain the unprojected, oversampled diagnostic. No further same-space continuation, mode refinement, or principal-symbol certification was performed: these endpoints do not qualify as near-solutions.

This outcome does not exclude complex solutions outside the tested basins, different mean balanced matrices, dependence on the imaginary coordinates, or higher Fourier support. The exact pure-skew theorem and these mixed numerical observations have different logical scopes.

## Reproduction

The convention checks can be run independently:

```sh
UV_CACHE_DIR=/tmp/hull-strominger-uv-cache uv run research/hull-strominger-global-uniqueness/work/torus_complex_search.py --self-check-only --output /tmp/hull-strominger-complex-check.json
```

The small and higher-amplitude batches used:

```sh
UV_CACHE_DIR=/tmp/hull-strominger-uv-cache uv run research/hull-strominger-global-uniqueness/work/torus_complex_search.py --cutoff 1 --grid 7 --amplitude 0.25 --trials 3 --max-nfev 60 --seed 199 --objective full --output /tmp/hull-strominger-complex-repeat.json
UV_CACHE_DIR=/tmp/hull-strominger-uv-cache uv run research/hull-strominger-global-uniqueness/work/torus_complex_search.py --cutoff 1 --grid 7 --amplitude 0.6 --initial-imaginary-share 0.5 --trials 2 --max-nfev 60 --seed 299 --objective full --output /tmp/hull-strominger-complex-high-repeat.json
```

The existing records already contain all coefficient vectors and progress checkpoints. A new run should use them only if a materially new mechanism or search space justifies it; rerunning the same failed basin is not evidence toward either answer to the research proposition. Initialization from complex-search records is supported by `--initial-json <record> --initial-trial <index>`. Real-symmetric records have a different polarization indexing and must not be passed directly to this complex loader.
