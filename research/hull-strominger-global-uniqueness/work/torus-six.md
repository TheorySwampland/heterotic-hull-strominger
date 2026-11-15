# Six real coordinate torus search

This experiment removes the restriction to coefficients depending only on the three real parts of the complex coordinates. It uses globally positive rotating projectors with eight frequencies spanning all six real directions. The full anomaly is sampled, not projected onto a few modes. Numerical residuals below are evidence about this bounded search only; they do not provide an existence or nonexistence certificate for the research proposition.

## Positive family and balance

Use the real coordinate order \((x_1,x_2,x_3,y_1,y_2,y_3)\), with \(z_j=x_j+iy_j\), and write a phase as

\[
\theta_a=k_a\cdot x+l_a\cdot y+\phi_a,
\qquad \xi_a=k_a-il_a.
\]

For \(\omega=iG_{p\bar q}dz_p\wedge d\bar z_q\), put \(H=\sqrt{\det G}\,G^{-1}\). In the coefficient convention of [complex torus search](torus-complex.md), conformal balance requires

\[
\sum_p\bar\partial_pH_{pq}=0
\]

and its conjugate. Since \(\bar\partial\theta_a=\bar\xi_a/2\), the transverse condition is \(\xi_a^*u_a=\xi_a^*v_a=0\), not the un-conjugated scalar product used for a general complex vector.

Choose complex orthonormal \(u_a,v_a\in\xi_a^\perp\), and set

\[
w_a=u_a+e^{i\theta_a}v_a,
\qquad
H=\delta I+\sum_a c_aw_aw_a^*,
\qquad G=\operatorname{adj}H,
\qquad c_a>0.
\tag{1}
\]

Transversality makes (1) conformally balanced exactly. It also gives global positivity \(H\geq\delta I\) and \(G\geq\delta^2I\), independent of sampling. This is the rotating, not fixed-projector, family; its nonconstant rank-one Fourier coefficients are nilpotent, so the finite-profile exclusion in [positive balanced family](positive-balanced.md) does not apply directly.

The frequencies used were the phases

\[
\begin{gathered}
x_1,\quad x_2,\quad x_3,\quad
x_1+x_2+y_1,\quad x_2+x_3+y_2,\quad x_1+x_3+y_3,\\
x_1+x_2+x_3+y_1+y_2,\quad
x_1-x_2+x_3+y_2+y_3.
\end{gathered}
\tag{2}
\]

Their first six coefficient vectors form a unimodular basis of \(\mathbb Z^6\). Thus this metric family has no common continuous translation direction; in particular it is not an elliptic-factor-invariant reduction. Translation fixes the first six phases to zero. The remaining two phases vary in \([-0.1,0.1]\).

## Strong anisotropy and physical scale

For each \(\xi_a\), choose a unit vector \(a_a\in\xi_a^\perp\cap e_3^\perp\), extend it to an orthonormal pair \(a_a,b_a\) in \(\xi_a^\perp\), and take

\[
u_a=(a_a+b_a)/\sqrt2,\qquad
v_a=(a_a-b_a)/\sqrt2.
\]

Then \(w_a=\sqrt2a_a\) at zero phase. Use \(\delta=0.01\) and normalize

\[
\sum_a c_a=C:=\frac32(1-\delta).
\]

Because \(|w_a|^2=2\), \(\operatorname{Tr}H=3\) pointwise. At the coordinate origin and zero phases, \(H e_3=\delta e_3\). Throughout the allowed phase box,

\[
\langle He_3,e_3\rangle
\leq t:=\delta+\frac34(1-\delta)(0.1)^2=0.017425,
\]

so \(\operatorname{cond}H(0)=\operatorname{cond}G(0)\geq(3-t)/(2t)>85\). Thus the search cannot return to a nearly isotropic family by moving these parameters.

The weights are softmax functions of seven logits in \([-0.5,0.5]\), with an eighth logit fixed to zero. Let \(\widehat\xi_a=\xi_a/|\xi_a|\). Since the distinct real frequencies are pairwise nonparallel, the exact phase-independent mean metric is

\[
\overline H=\delta I+\sum_a c_a(I-\widehat\xi_a\widehat\xi_a^*),
\qquad
G_0=\overline G=\operatorname{adj}\overline H
-\sum_a c_a^2\widehat\xi_a\widehat\xi_a^*.
\tag{3}
\]

It can have a nonzero imaginary part. It is the prospective flat reference for a successful seed, not an identity-matrix normalization substituted for the corrected class.

There is also a parameter-box lower bound preventing overall scale collapse. For \(N=8\) weights and logit bound \(b=0.5\),

\[
\operatorname{Tr}G_0
\geq\frac{9+6\delta-3\delta^2}{4}
-C^2\frac{e^{2b}}{N-1+e^{2b}}>1.64.
\tag{4}
\]

Indeed \(\operatorname{Tr}\overline H=3\) and its eigenvalues are at most \(\delta+C=(3-\delta)/2\), giving the first term as a lower bound for \(\operatorname{Tr}\operatorname{adj}\overline H\). Also \(c_{\max}\leq Ce^{2b}/(N-1+e^{2b})\), hence \(\sum c_a^2\leq Cc_{\max}\).

The objective uses the physical rescaling \(s=3/\operatorname{Tr}G_0\), \(\widetilde G=sG\), and \(\widetilde\alpha'=s\alpha'\). Curvature is unchanged by this spatially constant scaling, and the anomaly residual is multiplied by \(s\). Both the absolute physically normalized residual and its ratio to the linear term are recorded.

## Separate complex derivative

For each phase,

\[
\partial_i\theta_a=\frac{(\xi_a)_i}{2},
\qquad \bar\partial_j\theta_a=\frac{\overline{(\xi_a)_j}}2.
\]

The code forms \(H_i\), \(H_{\bar j}\), and \(H_{i\bar j}\) separately, differentiates the quadratic adjugate to obtain the corresponding \(G\) derivatives, and then uses the tangent metric \(h=G^T\):

\[
F_{i\bar j}
=-h^{-1}h_{i\bar j}
+h^{-1}h_{\bar j}h^{-1}h_i.
\tag{5}
\]

There is no additional factor \(1/4\) outside (5), because the phase derivatives already contain the factors \(1/2\). The actual-star anomaly matrix is

\[
\mathcal R_{pq}
=\sum_{a,b,c,d}\epsilon_{qac}\epsilon_{pbd}
\left[(G_{c\bar d})_{a\bar b}
+\alpha'\operatorname{Tr}(F_{a\bar b}F_{c\bar d})\right].
\tag{6}
\]

The new derivative implementation in [torus_six_search.py](torus_six_search.py) was checked on genuinely \(y\)-dependent, noncommuting jets by direct real exterior algebra. The checks cover \(d(\|\Omega\|\omega^2)=0\), every anomaly form component, and Chern unitarity. An independent scalar conformal jet verifies the factor \(\xi_i\bar\xi_j/4\). These checks passed. The previously checked Hodge-star convention was reused, rather than re-auditing the earlier implementation.

## Sampling protocol

The bounded optimization has ten variables: two relative phases, seven weight logits, and the coupling. It minimizes the full physically normalized complex anomaly matrix on 2,048 scrambled Sobol points in the six-dimensional real torus, augmented by 13 explicit probes at the origin and small positive and negative coordinate offsets. These probes prevent the known anisotropic core from being omitted merely because it occupies a small volume.

Every completed trial is evaluated on two independent scrambled Sobol sets of 16,384 points, with different fixed seeds, and on the core probes separately. Evaluations are chunked in groups of 1,024 points. The random seeds, frequency vectors, parameters, and intermediate checkpoints are retained in [torus_six_run.json](torus_six_run.json). A Sobol residual is not a supremum bound, an interval estimate, or an existence certificate; disagreement between independent diagnostics would be sampling evidence requiring further attention, not a reason to promote a candidate.

Positivity is exact for the mathematical family. The anomaly equation remains the condition being searched for. The normalized trivial line bundle is used throughout, and no additional tangent instanton equation is imposed.

## Outcome

Two starts used raw couplings \(0.01\) and \(0.1\). Both selected the smallest allowed coupling, \(e^{-18}=1.522998\times10^{-8}\), and approached the same nonzero full-residual level. Their independent physically normalized diagnostics were:

| Start | Independent Sobol RMS A | Independent Sobol RMS B | Full RMS divided by linear RMS | Core RMS | Core maximum coefficient | Core reference condition number |
| --- | --- | --- | --- | --- | --- | --- |
| 0.01 | 0.16531993 | 0.16589618 | \(1+1.4\times10^{-9}\) | 0.37219210 | 0.98326214 | 169.88 |
| 0.1 | 0.16531990 | 0.16590377 | \(1+1.4\times10^{-9}\) | 0.37228241 | 0.98377873 | 168.22 |

The curvature correction was suppressed rather than cancelling the linear anomaly. These errors are large; no near-solution emerged. The mean reference traces were approximately \(2.6435\), and the objective already used the scale \(s\) from (3), so the outcome is not an artifact of overall metric-scale collapse.

The first run stopped on its prescribed nonzero-plateau criterion after 26 function evaluations. The second met the bound-constrained gradient stopping criterion at 40 evaluations. Several phase and weight variables reached their permitted boundaries. These are outcomes within this finite parameter box, not minimization results over all positive balanced metrics.

The core probes were material. The independent Sobol sets sampled reference condition numbers only around 38–40, whereas the explicit core probes retained condition numbers around 168–170. The core residual was also more than twice the sampled RMS. Increasing the Sobol count therefore cannot by itself be treated as a certificate that a localized pointwise defect is absent. Here both the sampled and core errors are already decisive against promoting the computed endpoints to solutions.

No further sampling expansion, mode refinement, or principal-symbol certification was performed after these failed endpoints. No process remains live. All parameters and checkpoints are retained for a future task only if a materially new mechanism justifies revisiting this family.

A separate analytic follow-up gives a necessary Laurent-divisibility condition at complex zeros of \(\det H\), with an explicit positive balanced example violating it. This can reject some finite-Fourier proposals before optimization. It is not a uniform exclusion of the eight-ray family here and was not used to reinterpret the numerical residuals as a nonexistence proof. See [determinant zero](determinant-zero.md).

## Reproduction

The separate complex-derivative checks can be run with

```sh
UV_CACHE_DIR=/tmp/hull-strominger-uv-cache uv run research/hull-strominger-global-uniqueness/work/torus_six_search.py --check-only --output /tmp/hull-strominger-six-check.json
```

The completed optimization batch used

```sh
UV_CACHE_DIR=/tmp/hull-strominger-uv-cache uv run research/hull-strominger-global-uniqueness/work/torus_six_search.py --skip-check --delta 0.01 --phase-bound 0.1 --weight-bound 0.5 --train-power 11 --diagnostic-power 14 --chunk 1024 --max-nfev 40 --initial-alpha 0.01 0.1 --seed 599 --output /tmp/hull-strominger-six-repeat.json
```

The derivatives were checked once before that batch; the unchanged check was not repeated during optimization. Dependency versions and the full frequency matrix are included in the saved record. New dependency caches stay in the temporary directory, and the duty-cycle helper limits average CPU use to fewer than four cores on the eight-core host.
