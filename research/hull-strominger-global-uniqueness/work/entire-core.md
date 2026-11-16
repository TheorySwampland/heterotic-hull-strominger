# Entire source-free core rigidity

Date: 2026-11-15. In the two-real-variable scalar model, a globally positive reciprocal with a positive lower bound and semipositive closed coefficient has only two possible entire source-free profiles: a constant or the canonical quadratic opening. The proof uses a logarithmic cutoff and the equality case of a degenerate divergence equation. It requires neither analyticity nor an a priori derivative bound. It classifies a possible rescaled limit; it does not prove that arbitrary concentrating solutions have such a limit. The derivation awaits separate review.

## Statement

Let \(W\in C^3(\mathbb R^2)\), assume \(W\ge b_*>0\), and put

\[
v=W^{-1},\qquad B=I-\frac12D^2W.
\]

Suppose

\[
B\ge0,\qquad \Delta v+\det D^2\log v=0
\quad\text{on }\mathbb R^2.
\tag{1}
\]

**Proposition.** Either \(W\) is a positive constant, or there are \(a\in\mathbb R^2\) and \(b\ge b_*\) such that

\[
\boxed{\qquad W(x)=|x-a|^2+b.\qquad}
\tag{2}
\]

In the nonconstant case \(B\equiv0\). Consequently, strict positivity of \(B\) at even one point rules out a nonconstant profile under these entire-domain hypotheses. Strict positivity on a bounded tube does not have this consequence.

## Growth supplied by semiconcavity

The inequality \(D^2W\le2I\) gives, for all \(x,h\),

\[
W(x+h)\le W(x)+\nabla W(x)\cdot h+|h|^2.
\]

Taking \(h=-\nabla W(x)/2\) and using the positive lower bound yields

\[
|\nabla W|^2\le4(W-b_*).
\tag{3}
\]

The same semiconcavity inequality with base point zero gives

\[
W(x)\le W(0)+\nabla W(0)\cdot x+|x|^2
\le C(1+|x|^2).
\]

Thus \(|\nabla W(x)|\le C(1+|x|)\). Let \(A=\operatorname{cof}B\). In real dimension two, \(A\ge0\) and \(\operatorname{tr}A=\operatorname{tr}B\). The divergence theorem gives, for \(R\ge1\),

\[
\begin{aligned}
\int_{B_R}\operatorname{tr}A\,dx
&=2\pi R^2-\frac12\int_{\partial B_R}\partial_nW\,d\ell\\
&\le C R^2.
\end{aligned}
\tag{4}
\]

No pointwise upper bound on \(A\), or lower bound on its eigenvalues, was used.

## Vanishing weighted energy

The exact identity in [analytic scalar](analytic-scalar.md) rewrites (1) as

\[
\operatorname{div}(A\nabla v)=0.
\tag{5}
\]

The columns of \(A\) are divergence free because \(B\) is a constant matrix minus a Hessian. This identity remains valid when \(B\) is singular.

For a compactly supported Lipschitz cutoff \(\chi\), testing (5) with \(\chi^2v\) and applying Cauchy–Schwarz in the semidefinite form \(A\) gives

\[
\int\chi^2\nabla v^TA\nabla v
\le4\int v^2\nabla\chi^TA\nabla\chi.
\tag{6}
\]

Use the logarithmic cutoff equal to one on \(|x|\le1\), zero on \(|x|\ge R\), and

\[
\chi_R(x)=1-\frac{\log|x|}{\log R}
\quad(1<|x|<R).
\]

Since \(v\le b_*^{-1}\), equations (4) and (6) imply

\[
\int\chi_R^2\nabla v^TA\nabla v
\le\frac{C}{(\log R)^2}
\int_{1<|x|<R}\frac{\operatorname{tr}A}{|x|^2}\,dx
\le\frac{C}{\log R}.
\tag{7}
\]

For the last estimate, decompose the annulus into dyadic rings and use (4) on each containing disk. Lipschitz cutoffs are justified by approximation in (6). Letting \(R\to\infty\) and using nonnegativity proves

\[
\nabla v^TA\nabla v=0,
\qquad A\nabla W=0
\quad\text{everywhere}.
\tag{8}
\]

The second conclusion uses positivity of \(W\) and the equality case for a semipositive matrix.

## Equality classification

Work on the regular set \(\mathcal R=\{\nabla W\ne0\}\). Write \(p=\nabla W\), \(n=p/|p|\), and choose a unit vector \(e\perp n\). In the \((n,e)\) frame, (8) says \(B_{ee}=0\). Semipositivity then forces \(B_{ne}=0\). Hence

\[
B e=0,\qquad D^2W\,e=2e.
\tag{9}
\]

Consider the center map

\[
C(x)=x-\frac12\nabla W(x),\qquad DC=B.
\]

Equation (9) makes \(C\) constant along each local regular level arc of \(W\). Since \(W\) is a submersion there, locally

\[
C=\gamma(W),\qquad B=\gamma'(W)\otimes\nabla W.
\tag{10}
\]

Symmetry of \(B\) requires \(\gamma'(W)\) to be parallel to \(p\). But \(\gamma'(W)\) is fixed on a level arc, whereas the direction of \(p\) varies along that arc: its tangential derivative is \(D^2W e=2e\), a nonzero vector orthogonal to \(p\). Thus \(\gamma'(W)=0\), proving

\[
B=0,\qquad D^2W=2I
\quad\text{on }\mathcal R.
\tag{11}
\]

If \(\mathcal R\) is empty, \(W\) is constant. Otherwise choose a connected component \(V\). Equation (11) gives \(W=|x-a|^2+b\) on \(V\). Any finite boundary point of \(V\) must be critical: a regular boundary point would have a connected regular neighborhood meeting \(V\), and therefore belong to the same component. By continuity of the gradient, such a boundary point must equal \(a\). Thus \(\partial V\subset\{a\}\). Connectedness of \(\mathbb R^2\setminus\{a\}\) forces \(V=\mathbb R^2\setminus\{a\}\), and continuity extends the quadratic formula to \(a\). Its minimum is \(b\ge b_*\), proving (2).

## Conditional rescaled-core consequence

In the flat two-real-coordinate equation, suppose positive reciprocals \(w_j\) satisfy

\[
\Delta(w_j^{-1})+\det D^2\log(w_j^{-1})=4\sigma_j,
\qquad I-\frac12D^2w_j\ge0.
\]

Let \(x_j\) be minimum points with \(\varepsilon_j=w_j(x_j)\to0\), and define

\[
W_j(X)=\varepsilon_j^{-1}w_j(x_j+\sqrt{\varepsilon_j}X).
\]

Assume the scaled domains exhaust \(\mathbb R^2\), that \(W_j\to W\) in \(C^3_{\mathrm{loc}}\), and that the sources are uniformly bounded on those scaled compact sets before multiplication by \(\varepsilon_j^2\). The rescaled equation is

\[
\Delta_X(W_j^{-1})+\det D_X^2\log(W_j^{-1})
=4\varepsilon_j^2\sigma_j(x_j+\sqrt{\varepsilon_j}X).
\]

The limit satisfies (1), \(W\ge1\), \(W(0)=1\), and \(\nabla W(0)=0\). Therefore

\[
\boxed{\qquad W\equiv1\quad\text{or}\quad W=1+|X|^2.\qquad}
\tag{12}
\]

Any nonconstant limit is the canonical quadratic core. This conclusion permits opening and translation before centering and scaling; it excludes other entire nonconstant profiles in this semipositive, tangentially inactive limit class.

The convergence assumption, the negligible tangential dependence required to reach this two-variable model, and the semipositivity of the closed coefficient are substantive. They are not proved for arbitrary solutions of the research problem. The result does not supply compact matching or rule out the already constructed local concentrating tubes, whose rescaled closed coefficient tends to zero.
