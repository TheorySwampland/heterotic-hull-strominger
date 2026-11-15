# Compact approximate concentration and the source dependence of a bound

There is a compact scalar concentration family with bounded minimum, logarithmically diverging mean, and sources converging in every smooth norm. Its closed coefficient is semipositive. This rules out a mean estimate based only on those source norms, the minimum, and semipositivity across varying sources. It also gives approximate solutions for one fixed smooth source with residual exponentially small in the mean.

The limiting source is not real analytic and is not the source of an allowed bundle datum in the research question. The construction therefore supplies neither a compact counterexample nor a fixed-source exact branch. It identifies a concrete limitation of a proposed global estimate and a difficulty for numerical certification. These are exploration derivations awaiting separate review.

## Compact background

Let

\[
S=(\mathbb R/2\pi\mathbb Z)^4,
\qquad z_j=x_j+iy_j,
\qquad \kappa=i\sum_{j=1}^2dz_j\wedge d\bar z_j,
\qquad D=i\partial\bar\partial.
\]

Choose an even smooth function \(\rho\) on the \(x\)-circle with the following properties: \(0\leq\rho\leq1\), it equals one near zero, it equals zero near \(\pm\pi\), and it is nonincreasing on \([0,\pi]\). It may be chosen with one decreasing transition. Put

\[
I=\int_{-\pi}^{\pi}\rho(x)\,dx,
\qquad c=\frac{2I}{2\pi-I}>0,
\qquad b(x)=2\rho(x)-c(1-\rho(x)).
\]

Then \(b\leq2\), \(b=2\) near zero, \(b=-c\) near \(\pm\pi\), and \(\int b=0\). Define the even periodic function \(\chi\) by

\[
\chi''=b,\qquad \chi(0)=\chi'(0)=0.
\]

For completeness, the zero mean and evenness of \(b\) give \(\chi'(\pi)=0\), so the integrations extend smoothly across the periodic endpoint. Since \(b\) changes sign only once on \((0,\pi)\), its primitive \(\chi'\) is strictly positive there: it increases while \(b>0\), and then decreases to zero. Thus \(\chi\geq0\), with its only zero at the origin of the circle, and

\[
\chi(x)=x^2\quad\text{near zero},
\qquad \chi''\leq2\quad\text{everywhere}.
\]

Set

\[
w(x_1,x_2)=\chi(x_1)+\chi(x_2),
\qquad v_\varepsilon=\frac1{w+\varepsilon},
\qquad 0<\varepsilon\leq\varepsilon_0.
\tag{1}
\]

The zero set of \(w\) is the totally real two torus \(L=\{x_1=x_2=0\}\). Each \(v_\varepsilon\) is smooth and positive on compact \(S\).

## Semipositive closed coefficient

Write \(E_j=i\,dz_j\wedge d\bar z_j\). Since the functions depend only on the real coordinates,

\[
Dw=\frac{\chi''(x_1)}4E_1+
\frac{\chi''(x_2)}4E_2.
\]

Consequently

\[
B:=\kappa-2Dw
=\left(1-\frac{\chi''(x_1)}2\right)E_1
+\left(1-\frac{\chi''(x_2)}2\right)E_2
\geq0.
\tag{2}
\]

It is closed, belongs to \([\kappa]\), and is independent of \(\varepsilon\). On a fixed open tube \(U\) around \(L\), one has \(w=x_1^2+x_2^2\) and \(B=0\). In particular, the class condition \(\int_S B^2=\int_S\kappa^2>0\) is compatible with an open degeneracy region.

Define the source of each member by

\[
\psi_\varepsilon=Dv_\varepsilon\wedge B.
\tag{3}
\]

The reciprocal identity from [reciprocal limit](reciprocal-limit.md) gives the exact scalar equation

\[
Dv_\varepsilon\wedge\kappa
+2(D\log v_\varepsilon)^2
=\psi_\varepsilon.
\tag{4}
\]

Also \(\int_S\psi_\varepsilon=0\), by Stokes' theorem and \(dB=0\). Thus the sources satisfy the usual integral compatibility condition exactly.

## Smooth convergence of the source

On \(U\), equation (3) gives \(\psi_\varepsilon=0\) identically, although \(v_\varepsilon\) diverges along \(L\). Choose a smaller tube \(U'\Subset U\). On the compact complement of \(U'\), the function \(w\) has a positive lower bound.

There, all coefficients of

\[
Dv_\varepsilon
=-(w+\varepsilon)^{-2}Dw
+2(w+\varepsilon)^{-3}i\partial w\wedge\bar\partial w
\]

are smooth in both the point and \(\varepsilon\), including \(\varepsilon=0\). Define

\[
\psi_0=
\begin{cases}
0&\text{on }U,\\
D(w^{-1})\wedge B&\text{away from }L.
\end{cases}
\]

The definitions agree on the overlap because \(B=0\) there. Hence \(\psi_0\) is globally smooth. Taylor expansion in the parameter on the complement of \(U'\), together with exact vanishing in \(U\), proves that for every fixed integer \(k\geq0\),

\[
\boxed{\quad
\|\psi_\varepsilon-\psi_0\|_{C^k(S,\kappa)}
\leq C_k\varepsilon.
\quad}
\tag{5}
\]

In particular, \(\int_S\psi_0=0\), and the entire source family is precompact in \(C^\infty\).

The limit is not identically zero. At \(x_1=x_2=\pi\), let \(W=\max_Sw>0\). One has \(dw=0\), \(Dw=-c\kappa/4\), and

\[
\psi_0
=\frac{c}{4W^2}\left(1+\frac c2\right)\kappa^2>0.
\]

Since \(\psi_0\) vanishes on an open tube but not everywhere, it is not real analytic on connected \(S\). Uniform bounds in every fixed \(C^k\) norm here do not amount to a uniform analytic-radius bound.

## Diverging mean and bounded minimum

The minimum of \(v_\varepsilon\) equals \((W+\varepsilon)^{-1}\), so it stays between two positive constants. On a smaller normal disk contained in \(U\),

\[
\int_{x_1^2+x_2^2<R^2}
\frac{dx_1dx_2}{\varepsilon+x_1^2+x_2^2}
=\pi\log\frac{\varepsilon+R^2}{\varepsilon}.
\]

The rest of the integral contributes a bounded term. Thus the normalized mean is

\[
M_\varepsilon:=\langle v_\varepsilon\rangle
=C\log(1/\varepsilon)+O(1),
\qquad C>0.
\tag{6}
\]

For the specified \(2\pi\)-periodic flat coordinates, \(C=1/(4\pi)\). The value follows because the two tangential periods cancel in the normalized average, leaving \(\pi/(2\pi)^2\) as the coefficient of the normal logarithm.

Consequently there is no uniform upper bound for \(\langle v\rangle\) across source families that assumes only fixed \(S,\kappa\), bounded \(\|\psi\|_{C^k}\) for each prescribed \(k\), upper and lower bounds on \(\min v\), and \(B\geq0\). All those conditions hold in (1)–(4), while (6) diverges. Strict uniform positivity \(B\geq\delta\kappa\) would exclude the construction, consistently with the earlier conditional result.

This is a limitation on a proposed uniform estimate, not a disproof of an estimate with more sensitive dependence on the exact fixed source or its analytic structure.

## Exponentially accurate approximate solution for one smooth source

For the fixed smooth source \(\psi_0\), let

\[
\mathcal F_{\psi_0}(v)
=Dv\wedge\kappa+2(D\log v)^2-\psi_0.
\]

Equations (4)–(6) imply

\[
\|\mathcal F_{\psi_0}(v_\varepsilon)\|_{C^k}
\leq C_k\varepsilon
\leq C_k'\exp(-M_\varepsilon/C).
\tag{7}
\]

These are compact approximate solutions for a single fixed smooth source with bounded minimum and arbitrarily large mean. The residual is exponentially small in that mean even though no exact fixed-source branch has been constructed.

Restoring the product normalization by \(\alpha'_\varepsilon=M_\varepsilon^{-1}\) and \(f_\varepsilon=\alpha'_\varepsilon v_\varepsilon\), one has \(\langle f_\varepsilon\rangle=1\) and

\[
\left\|Df_\varepsilon\wedge\kappa
+2\alpha'_\varepsilon(D\log f_\varepsilon)^2
-\alpha'_\varepsilon\psi_0\right\|_{C^k}
\leq C_k\alpha'_\varepsilon
\exp\!\left(-\frac1{C\alpha'_\varepsilon}\right).
\tag{8}
\]

A small residual, even in strong fixed-background norms, therefore does not by itself certify a nearby exact remote branch. An inverse estimate for the changing-type linearization, or another existence mechanism, is essential.

## Why the weighted test loses coercivity

Testing the closed-coefficient equation by a function of \(v\) yields Dirichlet terms weighted by \(B\). In the present family those terms vanish exactly in \(U\), which is where the inverse mass diverges. A class identity for \(B\) cannot recover that lost local weight: its positive topological integral is carried by the exterior.

Tests using a fixed Poisson potential for \(\psi_\varepsilon\) also cannot give a norm-only estimate of the excluded kind, because those potentials converge smoothly after fixing their means, while (6) still diverges. Such a test would need a new hypothesis or information about the exact source not contained in the stated bounded norms.

## Limitation for the research datum

The permitted bundle on a flat compact torus has zero curvature, so its geometric source is zero. Neither \(\psi_\varepsilon\) nor \(\psi_0\) in this construction is that source. On a K3 product, the geometric source is real analytic, whereas \(\psi_0\) is not. Moreover (7) is approximate rather than exact for the fixed source.

Thus the construction does not negate the research proposition. It narrows the affirmative route: a successful general compactness argument must use more than smooth source bounds and semipositivity of the closed coefficient. It also narrows the negative route: one must solve the fixed-source correction problem, with a geometric analytic source, instead of promoting an exponentially small residual to existence.
