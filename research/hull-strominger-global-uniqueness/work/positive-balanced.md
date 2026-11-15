# Positive balanced ridge family

A sum of positive transverse rank-one terms gives exact positivity and conformal balance at arbitrarily large anisotropy. However, the proposed finite-profile family with distinct leading frequencies has an analytic obstruction: it cannot solve the Chern anomaly equation nontrivially. The obstruction applies before numerical optimization and covers a nondiagonal family distinct from the earlier finite-Fourier-logarithm exclusion. This is an exploration derivation awaiting separate review.

## Exact positive construction

Work on the square complex three torus with \(z_j=x_j+iy_j\), where all real coordinates have period \(2\pi\). Choose nonzero integer wavevectors \(k_a\in\mathbb Z^3\), constant unit complex vectors \(v_a\in\mathbb C^3\) satisfying

\[
k_a^Tv_a=0,
\qquad P_a=v_av_a^*,
\]

and positive periodic profiles \(q_a\). Define

\[
H=\delta I+\sum_{a=1}^Nq_a(k_a\cdot x)P_a,
\qquad \delta>0,
\qquad G=\operatorname{adj}H.
\tag{1}
\]

Then \(H\geq\delta I\) globally, and \(G>0\) globally. Since

\[
\sum_i\partial_{x_i}H_{ij}
=\sum_a q_a'(k_a\cdot x)(k_a^Tv_a)\overline{(v_a)_j}=0,
\]

the form \(\omega=iG_{j\bar k}dz_j\wedge d\bar z_k\) is conformally balanced. The identity used here is

\[
H=\sqrt{\det G}\,G^{-1},
\qquad *_0(\|\Omega\|_\omega\omega^2)=2H
\]

after a fixed constant normalization of \(\Omega\). These statements hold everywhere, rather than only at a collocation grid. The normalized trivial line has zero curvature.

One proposed profile is

\[
q_a(\theta)
=c_a\frac{\varepsilon+(1+\cos(\theta+\phi_a))^2}
{\varepsilon+3/2},
\qquad c_a>0,\quad\varepsilon>0.
\tag{2}
\]

Its mean is \(c_a\). Requiring \(\sum_a c_a=3(1-\delta)\) fixes \(\langle\operatorname{Tr}H\rangle=3\) and removes overall scale collapse from a search. It does not replace the corrected Aeppli normalization. For an actual seed, the positive constant matrix \(\langle G\rangle\) could be chosen once as the reference metric, as in [torus covering](torus-covering.md).

The construction reaches anisotropy far beyond the earlier nearly identity basins. For example, set \(N=6\), \(\delta=0.01\), \(\varepsilon=10^{-4}\), and \(c_a=3(1-\delta)/6\). At a point where one profile is at its maximum and the others are at their minima,

\[
\frac{\lambda_{\max}(H)}{\lambda_{\min}(H)}
\geq
\frac{\delta+c_1(\varepsilon+4)/(\varepsilon+3/2)}
{\delta+\sum_{a>1}c_a\varepsilon/(\varepsilon+3/2)}
>130.
\]

The same condition number belongs to \(G\). On the other hand, the exact lower bound \(H\geq\delta I\) gives \(G\geq\delta^2I\). Thus this is a strongly anisotropic but globally positive family.

## Finite-profile exclusion

**Proposition.** Let

\[
H=H_c+\sum_{a=1}^Nq_a(k_a\cdot x)v_av_a^*,
\]

where \(H_c\) is constant positive Hermitian, each \(q_a\) is a nonconstant real trigonometric polynomial of degree \(d_a\), and \(k_a^Tv_a=0\). Assume \(H>0\) on the real torus. If the highest profile frequencies

\[
m_a=d_ak_a
\]

are pairwise distinct up to sign, then a solution of the Chern anomaly equation with the trivial line bundle is constant. In particular, no nonconstant member of this family supplies a torus seed at any positive coupling.

The profiles need not have small amplitude, the projectors need not commute, and no curvature bound is assumed. The finite-frequency and noncollision assumptions are essential to this proof.

### Meromorphic continuation

Use Laurent coordinates \(t_j=e^{ix_j}\). Every entry of \(H\), and hence of \(G=\operatorname{adj}H\), is a Laurent polynomial. The physical tangent metric is \(h=G^T\), as derived in [complex torus search](torus-complex.md), so its Chern curvature coefficients are rational Laurent functions. Positivity on the real torus ensures that the determinant is not the zero polynomial.

If the anomaly equation holds on the real torus, clearing its denominators produces a Laurent-polynomial identity. Its Fourier coefficients vanish, so the identity holds meromorphically on \((\mathbb C^*)^3\).

For an integer vector \(n\), consider the complex ray \(x=-isn\), or \(t_j=e^{sn_j}\), as \(s\to+\infty\). Choose \(n\) outside the finitely many hyperplanes

\[
m_a\cdot n=0,
\qquad (m_a\pm m_b)\cdot n=0.
\]

The noncollision hypothesis makes these hyperplanes proper. The growth rates \(\lambda_a=|m_a\cdot n|\) are then distinct and positive. Along this ray,

\[
q_a(k_a\cdot x)
=\gamma_a e^{\lambda_as}\bigl(1+O(e^{-\eta s})\bigr),
\qquad \gamma_a\ne0,
\tag{3}
\]

for some \(\eta>0\). The logarithmic derivative in every coordinate tends to a constant:

\[
\frac{\partial_{x_j}q_a}{q_a}
=i\sigma_a(m_a)_j+O(e^{-\eta s}),
\qquad \sigma_a=\operatorname{sign}(m_a\cdot n).
\tag{4}
\]

The error estimates persist after any fixed finite number of coordinate derivatives.

### Rank-one flag and curvature decay

Whiten \(H_c\) by a constant congruence, so it suffices to study

\[
K=I+\sum_aq_a u_au_a^*.
\]

Order the profiles by decreasing \(\lambda_a\). Greedily select the first vector not in the span of previously selected vectors. Let the selected indices be \(b_1,\ldots,b_r\), where \(r\leq3\). Complete these vectors by an orthonormal basis of their Hermitian orthogonal complement, forming an invertible constant matrix \(V\).

In this basis,

\[
K=V(D+E)V^*,
\qquad
D=\operatorname{diag}(q_{b_1},\ldots,q_{b_r},I_{3-r}).
\tag{5}
\]

Every skipped vector lies in the span of selected vectors with strictly larger growth rates. Thus every nonzero coordinate of that vector occurs in a row \(j\) for which \(\lambda_{b_j}>\lambda_a\). Consequently each entry of its contribution to \(D^{-1}E\) contains a decaying ratio \(q_a/q_{b_j}\). The constant identity contributes only decaying terms in the first \(r\) rows. There are no cross terms into the orthogonal complement, whose constant block was included in \(D\). It follows that

\[
D^{-1}E=O(e^{-\eta' s}),
\]

again with coordinate derivatives, for some \(\eta'>0\).

Therefore

\[
(D+E)^{-1}\partial_{x_j}(D+E)
=(I+D^{-1}E)^{-1}
\bigl(D^{-1}\partial_{x_j}D+D^{-1}\partial_{x_j}E\bigr)
\]

tends to a constant diagonal matrix, with exponentially decaying coordinate derivatives. After undoing the constant changes of basis, the same conclusion holds for \(H^{-1}\partial H\).

The connection of \(G=\operatorname{adj}H\) has the exact expression

\[
\Gamma_G
=\bigl((\partial G)G^{-1}\bigr)^T
=\operatorname{Tr}(A_H)I-A_H^T,
\qquad A_H=H^{-1}\partial H.
\tag{6}
\]

Thus every coefficient of \(R_G=\bar\partial\Gamma_G\), in the fixed coordinate frame, tends to zero exponentially on the ray. In particular \(\operatorname{Tr}R_G^2\) decays. This is a coefficient estimate for a meromorphic continuation, not a norm estimate in a positive metric off the real torus.

### The polynomial left side cannot grow

The coefficients of \(D\omega=i\partial\bar\partial\omega\) are finite Laurent polynomials with zero constant Fourier mode. Suppose \(D\omega\not\equiv0\). There is an open set of real directions exposing one of its nonzero frequencies with strictly positive growth. Choose an integer \(n\) in that set which also avoids the profile hyperplanes above and the finitely many ties among frequencies of \(D\omega\).

Along its ray, at least one coefficient of \(D\omega\) grows exponentially with a nonzero leading coefficient. By (6), the right side \(\alpha'\operatorname{Tr}R_G^2\) decays. This contradicts the meromorphic anomaly identity. Hence

\[
D\omega=0.
\]

On the compact torus, conformal balance and this pluriclosed condition force \(\omega\) to be Kähler; the weighted torsion proof is in [global estimate](global-estimate.md). Conformal balance then makes it Ricci-flat, and a Ricci-flat Kähler metric on a complex torus is constant. The fixed corrected class selects its constant reference. This proves the proposition.

## Application to the proposed anisotropic family

For (2), every profile has degree two and nonzero highest Fourier coefficient for every positive \(c_a\), every phase \(\phi_a\), and every \(\varepsilon\geq0\). If the chosen \(k_a\) are pairwise nonparallel, their highest frequencies are distinct up to sign. The proposition therefore excludes the entire family, even with six or more noncommuting projectors and strong anisotropy.

Circular polarizations \(v=(u+iw)/\sqrt2\), with \(u,w\) real orthonormal in \(k^\perp\), are included. They satisfy \(v^Tv=0\); any three distinct projective such vectors are linearly independent, giving a particularly simple version of the flag argument. The greedy proof shows that changing circular polarizations to other fixed vectors does not avoid the obstruction.

No optimization of this excluded family is required. A numerical zero at collocation points would have to fail away from the grid, and a small residual alone would not overturn the exact argument.

Positive Jacobi \(\mathrm{dn}^2\) profiles were also considered as a non-finite extension. The separate [meromorphic pole calculation](meromorphic-pole.md) excludes them under its specified transverse nonresonance condition on the directions. That conditional result is not an exclusion of every arrangement of Jacobi profiles. No Jacobi optimization was launched; the numerical experiment below uses rotating projectors instead.

## A positive family not covered by the argument

The obstruction does not cover all finite Fourier balanced matrices. Several projectors at the same highest frequency can combine into a non-Hermitian leading coefficient, so the rank-one flag need not diagonalize the dominant asymptotic behavior.

For example, choose orthonormal complex vectors \(u_a,v_a\) transverse to \(k_a\), and put

\[
w_a(x)=u_a+e^{i(k_a\cdot x+\phi_a)}v_a,
\qquad
H=\delta I+\sum_a c_a w_a(x)w_a(x)^*,
\quad c_a>0.
\tag{7}
\]

This is globally positive and divergence free. Its nonconstant Fourier coefficient in a given direction is a multiple of \(v_au_a^*\), which is nilpotent when \(u_a^*v_a=0\). The connection-decay argument above does not apply to this leading matrix. The family is not asserted to contain a solution; it is a specific way to leave the now-excluded fixed-projector family while retaining exact positivity and balance.

More generally, increasing Fourier support with convergence control, coincident profile frequencies, or non-finite profiles are outside the proposition's hypotheses. A new search must identify which of those hypotheses it leaves rather than merely changing amplitudes or fixed polarizations in (1).

## Strongly anisotropic rotating family

The bounded numerical experiment used (7), rather than the excluded fixed-projector family. Its directions were

\[
k_1=e_1,\quad k_2=e_2,\quad k_3=e_3,\quad
k_4=e_1+e_2,\quad k_5=e_1+e_3,\quad k_6=e_2+e_3.
\]

Put \(n=e_3\). For \(k_a\not\parallel n\), define real unit vectors

\[
a_a=\frac{n\times k_a}{|n\times k_a|},\qquad
b_a=\frac{k_a}{|k_a|}\times a_a,
\qquad
u_a=\frac{a_a+b_a}{\sqrt2},\quad
v_a=\frac{a_a-b_a}{\sqrt2}.
\]

For \(k_3=e_3\), use \(a_3=e_1,b_3=e_2\). Every \(u_a,v_a\) pair is orthonormal and transverse to its wavevector. The first three phases are fixed to zero using translation, while \(|\phi_4|,|\phi_5|,|\phi_6|\leq0.1\). The weights are positive softmax functions of five logits in \([-0.5,0.5]\), with a sixth logit fixed to zero and

\[
\sum_a c_a=\frac32(1-\delta),\qquad \delta=0.01.
\]

Since \(|w_a(x)|^2=2\), this enforces \(\operatorname{Tr}H=3\) pointwise. It also gives exact global bounds

\[
H\geq\delta I,\qquad G\geq\delta^2 I.
\]

These are continuum positivity statements and need no collocation-grid inference. The bounded weight ratios prevent the optimizer from sending all oscillatory weight into one term or removing the nonconstant modes.

At zero phases and \(x=0\), every \(w_a=\sqrt2a_a\) lies in the real plane \(n^\perp\). Hence \(H(0)n=\delta n\), while its other two eigenvalues sum to \(3-\delta\). The initial condition number is therefore at least \((3-\delta)/(2\delta)\). More generally, throughout the allowed phase box, set

\[
t=\delta+\frac34(1-\delta)(0.1)^2=0.017425.
\]

The Rayleigh quotient in direction \(n\) is at most \(t\), while the average Rayleigh quotient on \(n^\perp\) is at least \((3-t)/2\). Thus

\[
\operatorname{cond}H(0)=\operatorname{cond}G(0)
\geq\frac{3-t}{2t}>85.
\]

The search cannot leave strong anisotropy merely by changing these phases or weights. This is a statement relative to the fixed coordinate Euclidean form; condition numbers relative to the exact reference \(\langle G\rangle\) are also recorded numerically below.

## Exact mean metric and covariance scope

Let \(\widehat k_a=k_a/|k_a|\). Because the six frequencies are pairwise nonparallel, cross products of nonconstant terms from different waves have zero average. The adjugate is quadratic, and each pointwise summand \(c_aw_aw_a^*\) has rank one. Therefore

\[
\overline H=\delta I+\sum_a c_a(I-\widehat k_a\widehat k_a^T),
\qquad
\boxed{\quad
\overline G=\operatorname{adj}\overline H
-\sum_a c_a^2\widehat k_a\widehat k_a^T.
\quad}
\tag{8}
\]

The mean metric is independent of the phases. With the weights fixed, any actual solution in this family would already lie in one harmonic target. Varying weights during a seed search varies the prospective datum; a successful seed would fix it once before the covering construction. Formula (8), rather than \(\operatorname{adj}\overline H\) alone, is needed for physical scale diagnostics in this rotating family.

This family does not have the translation-conjugation symmetry used to exclude the simple three-axis cycle. Already its first three pairs are proportional to

\[
(e_2+e_3,e_2-e_3),\quad
(-e_1+e_3,-e_1-e_3),\quad
(e_1+e_2,e_1-e_2).
\]

If a constant invertible matrix implemented a translation by congruence, the distinct rank-one Fourier coefficients would force it to preserve all six displayed lines. It would then preserve all three coordinate planes, hence be diagonal; preserving the mixed lines makes it scalar. The three axial frequencies then force the translation to be trivial locally. Thus the known cyclic covariance obstruction does not directly preclude this six-direction experiment.

## Bounded full-residual experiment

[torus_positive_search.py](torus_positive_search.py) imports the already checked physical complex Chern and Hodge implementation from [complex torus search](torus-complex.md). Its new ingredients are only the rotating-projector parameterization and its exact first and second derivatives. The positivity and balance statements above were used directly; the unchanged convention checks were not rerun.

The optimization has nine real variables: three relative phases, five bounded weight logits, and \(\log\alpha'\). It minimizes every anomaly matrix component on a \(21^3\) grid, with independent \(41^3\) diagnostics. There is no positivity penalty and no artificial nonzero-amplitude constraint: global positivity is built in, and distinct nonzero Fourier coefficients with positive bounded weights make every member nonconstant. The scale is monitored through (8), as fixing \(\operatorname{Tr}H\) alone would not prevent all forms of metric-scale degeneration in a larger weight range.

Two starts used couplings \(10^{-4}\) and \(10^{-2}\). The first had zero relative phases and equal weights; the second had small phase and weight perturbations. Their initial maximum condition numbers relative to \(\overline G\) were approximately 176.7 and 176.8. All records, parameters, and checkpoints are retained in [torus_positive_run.json](torus_positive_run.json).

| Start | Final coupling | Fine full RMS | Full RMS divided by linear RMS | Fine reference condition number | \(\operatorname{Tr}\overline G\) |
| --- | --- | --- | --- | --- | --- |
| \(10^{-4}\) | \(1.522998\times10^{-8}\) | 0.09376258 | 1.000000007 | 196.46 | 2.49989 |
| \(10^{-2}\) | \(1.522998\times10^{-8}\) | 0.09372728 | 1.000000007 | 188.38 | 2.49989 |

Both optimizations selected the smallest allowed coupling, \(e^{-18}\), and bounded weight endpoints. The second also reached two phase bounds. These are bound-constrained optimization outcomes, not unconstrained minima for every rotating family. The curvature correction was essentially switched off rather than cancelling the linear anomaly. No near-solution was found.

The final weights ranged from about 0.147 to 0.400, so a single vanishing or dominant weight did not create a false small residual. For an additional physical-scale diagnostic, rescale \(G\) and \(\alpha'\) by \(s=3/\operatorname{Tr}\overline G\). The anomaly residual scales by the same \(s\), and the two normalized full RMS errors are respectively 0.112520 and 0.112478. The rejection therefore does not depend on the modest variation in overall reference scale. These last values were computed algebraically from saved diagnostics, without another PDE evaluation.

The model is globally positive and remains strongly anisotropic, but its full equation error is large. No continuation, mode refinement, or principal-symbol certification is justified by these endpoints. This bounded search does not establish nonexistence beyond the tested phase and weight ranges.

## Reproduction

The completed experiment can be reproduced from the repository root with

```sh
UV_CACHE_DIR=/tmp/hull-strominger-uv-cache uv run research/hull-strominger-global-uniqueness/work/torus_positive_search.py --delta 0.01 --phase-bound 0.1 --weight-bound 0.5 --grid 21 --fine-grid 41 --max-nfev 40 --initial-alpha 0.0001 0.01 --output /tmp/hull-strominger-positive-repeat.json
```

The program uses version-pinned dependencies, a temporary dependency cache, and the same duty-cycle limit of fewer than four average CPU cores as the earlier searches. Both runs terminated normally, after 13 and 22 function evaluations. No optimization of the excluded fixed-projector family was launched.
