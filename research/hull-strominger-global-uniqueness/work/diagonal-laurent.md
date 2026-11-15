# Finite Fourier diagonal rigidity

Date: 2026-11-15. A diagonal torus metric with finite Fourier coefficients cannot be a nonflat Chern Hull–Strominger seed at any coupling. This concerns the metric coefficients themselves, rather than the finite Fourier logarithms excluded earlier. It allows arbitrary finite support in all six real coordinates. The proof is an exploration derivation awaiting separate review.

## Statement

Let \(X\) be a complex three torus with a fixed lattice, flat holomorphic volume form, and a constant global holomorphic coframe \(\theta^1,\theta^2,\theta^3\). Suppose

\[
\omega=i\sum_{j=1}^3g_j\,\theta^j\wedge\bar\theta^j,
\qquad g_j>0,
\]

where every real function \(g_j\) has finite Fourier support on the real six torus. Assume conformal balance and the anomaly equation with the allowed normalized trivial line bundle:

\[
d(\|\Omega\|_\omega\omega^2)=0,\qquad
i\partial\bar\partial\omega
=\alpha'\operatorname{Tr}R_\omega^2.
\]

Then all \(g_j\) are constant. The prescribed harmonic mean consequently selects the reference metric.

The coframe need not be adapted to a product decomposition of the lattice. No bound on the support, amplitudes, condition number, or curvature is imposed. The proof works at every real coupling; only the positive case is relevant to the research question.

## Laurent continuation

Choose real angular coordinates \(t_1,\ldots,t_6\) for the lattice and put \(Z_a=e^{it_a}\). Each \(g_j\) is a Laurent polynomial in \(Z_1,\ldots,Z_6\), with
\(\overline{(g_j)_k}=(g_j)_{-k}\). Both \(\partial\) and \(\bar\partial\) are constant linear combinations of Euler derivatives \(Z_a\partial_{Z_a}\).

In the constant diagonal frame, the Chern connection and curvature have diagonal entries

\[
\Gamma_j=g_j^{-1}\partial g_j,\qquad
R_j=\bar\partial\Gamma_j.
\]

The curvature coefficients are rational Laurent functions, while
\(i\partial\bar\partial\omega\) has Laurent-polynomial coefficients. Positivity on the real torus ensures that no \(g_j\) vanishes there. Clearing the denominators in the anomaly identity therefore gives a Laurent-polynomial identity. Fourier independence extends it to the complex torus \((\mathbb C^*)^6\).

## Generic ray

Fix a real vector \(N\in\mathbb R^6\) outside the finitely many hyperplanes where two exponents in one of the \(g_j\) have equal projection. Along

\[
Z_a=e^{\tau N_a},\qquad \tau\longrightarrow+\infty,
\]

each \(g_j\) has one unique leading monomial:

\[
g_j=c_j e^{\tau N\cdot k_j}
\left(1+O(e^{-\varepsilon_j\tau})\right),
\qquad c_j\ne0,\quad \varepsilon_j>0.
\]

For a constant \(g_j\), the error term can simply be omitted. Every fixed Euler derivative of the relative error has the same exponential decay, because the support is finite. Hence

\[
\Gamma_j=\partial\log Z^{k_j}
+O(e^{-\varepsilon_j\tau}),
\qquad
R_j=O(e^{-\varepsilon_j\tau}).
\tag{1}
\]

No logarithm branch is needed here: the first expression means the rational logarithmic derivative. The leading connection coefficient is a constant one-form, so its \(\bar\partial\) derivative is zero. The metrics may cease to be positive along this complex ray, but the rational identity is valid there, and their scalar coefficients are nonzero for all sufficiently large \(\tau\).

Thus every coefficient of \(\operatorname{Tr}R_\omega^2=\sum_jR_j^2\) decays exponentially along every such generic ray.

If \(i\partial\bar\partial\omega\) were nonzero, choose a nonzero coefficient in a fixed real exterior-form basis. It is a real trigonometric polynomial with zero constant coefficient. Its nonzero Fourier support is symmetric under \(k\mapsto-k\). One can therefore choose an open set of exposing directions with a unique leading exponent of strictly positive growth. Avoiding the finitely many exceptional hyperplanes for the \(g_j\) still leaves such a direction. Along that ray, this coefficient grows exponentially, contradicting (1) and the anomaly equation.

Consequently

\[
i\partial\bar\partial\omega=0.
\]

The compact conformally balanced pluriclosed identity in [global estimate](global-estimate.md) forces \(\partial\omega=0\). Conformal balance then makes \(\|\Omega\|_\omega\) constant, so \(\omega\) is Ricci-flat Kähler. A Ricci-flat Kähler metric on a complex torus is translation invariant, proving the proposition.

## Scope

This result is distinct from [finite Fourier logarithm rigidity](torus-search.md): finite support of \(g_j\) does not imply finite support of \(\log q_j\), and conversely. It also does not require a representation of the balanced matrix as fixed transverse rank-one ridge profiles.

The proof uses simultaneous diagonalization by a constant holomorphic frame. A general matrix Laurent metric can have nilpotent leading coefficients, for which its Chern connection and curvature need not approach constant and zero along the same ray. The [complex triangular remainder](complex-triangular.md) is therefore not excluded by this argument. Smooth diagonal coefficients with infinite Fourier support also remain outside it.
