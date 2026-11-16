# Prescribed analytic source on a compact singular tube

Date: 2026-11-15. Every real-analytic source admits an exact singular reciprocal germ on one fixed neighborhood of a compact real-analytic Lagrangian surface in a real-analytic Kähler surface. The canonical quadratic reciprocal can be corrected by an analytic term divisible by its cube. The normal indicial operator has no resonance; a normal-degree Nagumo norm proves convergence despite tangential derivatives. The resulting germs glue uniquely around the whole surface. This is a theorem at zero core parameter, not an exact positive-parameter family or a compact solution of the research problem. The derivation awaits separate review.

## Statement

Let \((S,J,\kappa)\) be a real-analytic Kähler surface, let \(L\subset S\) be a compact embedded real-analytic Lagrangian, and let \(\psi\) be a real-analytic real \((2,2)\)-form near \(L\). Write

\[
D=i\partial\bar\partial,\qquad dV_\kappa=\frac{\kappa^2}{2},
\qquad \psi=\sigma\,dV_\kappa.
\]

Let \(q\) be the canonical analytic potential germ from [compact tube](compact-tube.md):

\[
Dq=\frac12\kappa,\qquad q|_L=dq|_L=0,
\qquad q\geq0,
\]

with a nondegenerate quadratic normal zero.

**Theorem.** On a sufficiently small fixed neighborhood \(U\) of \(L\), there is a unique real-analytic germ \(h\) such that

\[
W=q+q^3h,
\qquad
D(W^{-1})\wedge\kappa+2(D\log W)^2=\psi
\quad\text{on }U\setminus L.
\tag{1}
\]

The corrected reciprocal is positive off \(L\), has the same quadratic normal zero, and satisfies

\[
\boxed{\quad h|_L=\frac13\sigma|_L.\quad}
\tag{2}
\]

Uniqueness is within the prescribed analytic normalization \(W-q\in q^3\mathcal O\), where \(\mathcal O\) denotes real-analytic function germs along \(L\). It is not a uniqueness theorem for all singular reciprocal profiles.

If \(\sigma<0\) everywhere on \(L\), then after shrinking \(U\),

\[
\kappa-2DW\geq c q^2\kappa>0
\quad\text{on }U\setminus L
\tag{3}
\]

for some \(c>0\). No sign of the source is needed for existence of the germ itself.

## Exact cancellation of apparent poles

It is convenient to solve for an analytic function \(H\) using the equivalent ansatz

\[
W=q e^{q^2H},\qquad
W^{-1}=q^{-1}e^{-q^2H}.
\tag{4}
\]

The passage between \(H\) and \(h\) in (1) is analytic:

\[
h=\frac{e^{q^2H}-1}{q^2},\qquad
H=\frac{\log(1+q^2h)}{q^2}.
\]

Both quotients have removable analytic extensions at \(q=0\), after restricting the neighborhood as needed. Define

\[
E(q,H)=\frac{e^{-q^2H}-1+q^2H}{q^4}
=\frac12H^2+O(q^2H^3),
\qquad P_q=i\partial q\wedge\bar\partial q.
\]

Then

\[
W^{-1}=q^{-1}-qH+q^3E(q,H),
\qquad \log(W^{-1})=-\log q-q^2H.
\]

The pure profile \(q^{-1}\) has zero source because \(Dq=\kappa/2\). Expanding the remaining terms gives the exact nonsingular equation

\[
\mathscr L_qH+\mathscr N_q(H)=4\sigma,
\tag{5}
\]

where

\[
\begin{aligned}
\frac{dV_\kappa}{4}\mathscr L_qH
={}&q\kappa\wedge DH-4P_q\wedge DH
+\frac32H\kappa^2\\
&+3\kappa\wedge i\left(\partial q\wedge\bar\partial H
+\partial H\wedge\bar\partial q\right),
\end{aligned}
\tag{6}
\]

\[
\frac{dV_\kappa}{4}\mathscr N_q(H)
=D(q^3E(q,H))\wedge\kappa
+2\bigl(D(q^2H)\bigr)^2.
\tag{7}
\]

For example, the linear terms before cancellation are

\[
-D(qH)\wedge\kappa+4D\log q\wedge D(q^2H).
\]

Using \(D\log q=q^{-1}Dq-q^{-2}P_q\), the potentially singular terms cancel pairwise; the remaining products containing \(P_q^2\) or \(P_q\wedge\partial q\) vanish. Substitution of \(Dq=\kappa/2\) gives (6). Thus (5) is analytic across the complexified divisor \(q=0\); it is not merely an equation on the real punctured tube.

## Curved normal indicial operator

Take analytic coordinates \(y=(y_1,y_2)\) on a patch of \(L\), and an analytic orthonormal frame of its normal bundle. Analytic metric-normal tubular coordinates, with the normal vectors scaled by \(\sqrt2\), make the quadratic part of \(q\) equal to \(x_1^2+x_2^2\). The fiberwise analytic Morse lemma then changes the normal coordinates by \(x\mapsto x+O(|x|^2)\), keeping \(y\) fixed, so that

\[
q=x_1^2+x_2^2
\tag{8}
\]

holds exactly. The first jet of the tubular coordinates is preserved: along \(L\), the normal Riemannian metric is \(2I\), its normal–tangent block is zero, and \(J\) exchanges the normal and tangent planes.

In these coordinates, (6) has the form

\[
\mathscr L_q=L_N+\mathcal P,
\qquad
L_N=12+12x\cdot\partial_x
-3|x|^2\Delta_x+4xx^T:D_x^2.
\tag{9}
\]

The frozen normal coefficients are independent of \(y\): the Lagrangian normal geometry and \(Dq=\kappa/2\) give exactly the flat normal operator. Tangential derivatives are not part of its indicial operator. The analytic remainder has the following sufficient normal orders:

| Derivative in \(\mathcal P\) | Minimum normal coefficient degree |
| --- | --- |
| \(\partial_x^2\) | \(3\) |
| \(\partial_x\partial_y\) | \(2\) |
| \(\partial_y^2\) | \(2\) |
| \(\partial_x\) | \(2\) |
| \(\partial_y\) | \(1\) |
| Identity | \(1\) |

Several entries vanish to higher order; the zeroth-order coefficient in (6), for instance, is exactly \(12\). To see the displayed orders, \(q\) has degree two and \(dq\) degree one. Every second-order coefficient in (6) is therefore quadratic in the normal ideal. Its normal–normal quadratic part is the one in (9), and variation of the metric adds one normal factor. The normal drift has leading term \(12x\); the remaining first-order terms gain a factor from the vanishing gradient or from a second-order coefficient. Mixed and tangential second derivatives retain at least their two normal factors. The analytic coordinate change does not introduce a lower-order coefficient because it preserves the orthogonal normal first jet.

In particular, a real mixed Hessian term \(\partial_{x_i}\partial_{y_j}H\) can arise from \(DH\) in (6), but its coefficient is always multiplied by either \(q\) or a product of two first derivatives of \(q\). The complex structure and the inverse metric contribute only bounded analytic coefficients in the adapted chart. Thus its coefficient has normal degree at least two, exactly the order needed to pay for one normal and one tangential derivative. The same reasoning applies to \(\partial_y^2H\). Derivatives of the coordinate change contribute first-order terms multiplied by these quadratic coefficients; they do not create a degree-one mixed Hessian term.

Complexify the real variables and put \(\zeta=x_1+ix_2\), \(\eta=x_1-ix_2\). Then

\[
L_N(\zeta^a\eta^b)
=\lambda_{ab}\zeta^a\eta^b,
\qquad
\lambda_{ab}=4(a^2-ab+b^2+2a+2b+3).
\tag{10}
\]

For normal degree \(n=a+b\) and angular index \(m=a-b\),

\[
\lambda_{ab}=n^2+8n+12+3m^2\geq(n+1)^2.
\]

There is no normal analytic resonance, including at degree zero.

## Convergent analytic solution

The precise functional argument is given in [singular majorant](singular-majorant.md). Its applicability here includes the nonlinear order, which can be checked directly from (7). A term in \(D(q^3E)\) with a total of \(d\) derivatives falling on factors of \(H\) has a coefficient of normal degree at least \(4+d\). A term in \((D(q^2H))^2\) has the same property: each factor contributes at least two normal degrees in addition to the derivatives falling on its \(H\). No individual factor of \(H\) is differentiated more than twice. Higher terms in the analytic expansion of \(E\) only add normal factors. Division by the nonvanishing analytic volume density preserves these bounds.

For clarity, the norm uses a fixed tangential complex polydisc \(Y\), its boundary-distance function \(d(y)\leq1\), and

\[
N_n(g)=\sup_Y|g(y)|d(y)^n,
\qquad
\|H\|_{j,\tau}
=\sum_{a,b}(1+a+b)^j\tau^{a+b}N_{a+b}(H_{ab}),
\quad j=0,2.
\]

Nagumo's elementary Cauchy estimate gives \(N_{n+1}(\partial_y g)\leq e(n+1)N_n(g)\). Thus a tangential derivative is paid for by an additional normal degree. The coefficient table yields

\[
\|\mathcal PH\|_{0,\tau}\leq C\tau\|H\|_{2,\tau},
\qquad
\|L_N^{-1}\|_{0\to2}\leq1.
\]

The nonlinear degree calculation gives, on every fixed bounded \(\|H\|_{2,\tau}\) ball,

\[
\|\mathscr N_q(H)-\mathscr N_q(\widetilde H)\|_{0,\tau}
\leq C_B\tau^4\|H-\widetilde H\|_{2,\tau}.
\]

For sufficiently small \(\tau\), the fixed-point map

\[
H\longmapsto L_N^{-1}
\left(4\sigma-\mathcal PH-\mathscr N_q(H)\right)
\]

is a contraction on a ball containing its inhomogeneous term. Its solution is holomorphic on \(|\zeta|,|\eta|<\tau d(y)\), which contains a fixed product neighborhood over a smaller tangential polydisc. This proves joint analyticity in all four spatial variables, with no restriction on the analytic source beyond shrinking the neighborhood.

At degree zero, (5) is \(12H|_L=4\sigma|_L\), proving (2). Reality follows from conjugation and uniqueness. The passage from (4) to (1) preserves the core value of the unknown.

## Uniqueness and gluing

Every term of \(\mathcal P\) raises normal degree, and the nonlinear term raises it by at least four relative to the degrees of its unknown factors. Thus the degree-\(n\) coefficient of \(H\) is determined by (10) from the source and lower-degree coefficients. Two analytic normalized solutions have the same entire normal Taylor expansion and coincide as germs along the patch.

The equation, the canonical potential \(q\), and the divisibility condition \(W-q\in q^3\mathcal O\) are intrinsic. Therefore local solutions in overlapping adapted charts agree. They glue around the whole compact \(L\), without a global choice of normal frame. Compactness then gives one common sufficiently small neighborhood \(U\). The boundary trace on that tube is determined by the source; it has not been made freely adjustable for exterior matching.

Also

\[
W^{-1}-q^{-1}=-qH+q^3E(q,H)
\]

extends analytically across \(L\). Thus the singular inverse has exactly the same leading logarithmic mass divergence as the canonical source-free inverse.

## Sign and positive regularization

Suppose \(\sigma|_L<0\). Compactness and (2) make \(H\) uniformly negative on a smaller tube. In the form \(W=q+q^3h\), the leading terms are

\[
D(q^3h)=3q^2hDq+6qhP_q
+3q^2i(\partial q\wedge\bar\partial h+\partial h\wedge\bar\partial q)
+q^3Dh.
\]

The first two terms are negative definite off \(L\), with the first bounded above by a negative multiple of \(q^2\kappa\). The other terms have norm at most \(Cq^2(|x|+q)\). Since \(\kappa-2DW=-2D(q^3h)\), this proves (3).

There is an explicit smooth positive regularization useful for approximation:

\[
W_\varepsilon=(q+\varepsilon)
\exp\bigl((q+\varepsilon)^2H\bigr),
\qquad \varepsilon>0.
\tag{11}
\]

Because \(D(q+\varepsilon)=\kappa/2\), the same cancellation formulas (6)–(7), with \(q\) replaced by \(q+\varepsilon\), define its source \(\psi_\varepsilon\) analytically across the moving complex divisor. On a common smaller complex neighborhood,

\[
\boxed{\quad \psi_\varepsilon-\psi=O(\varepsilon)\quad}
\tag{12}
\]

in an analytic supremum norm, and hence in every fixed smaller-domain smooth norm. This is an exact equation for the varying source \(\psi_\varepsilon\), not an exact positive-parameter family for the fixed \(\psi\).

For negative source along \(L\), the same sign estimate uniformly gives

\[
\kappa-2DW_\varepsilon\geq c(q+\varepsilon)^2\kappa>0
\]

for sufficiently small positive \(\varepsilon\) on a fixed real tube. Its inverse has

\[
\int_UW_\varepsilon^{-1}dV_\kappa
=2\pi\operatorname{Area}_\kappa(L)\log(1/\varepsilon)+O(1),
\]

because its difference from \((q+\varepsilon)^{-1}\) is uniformly bounded and analytic. Positivity and this mass calculation do not upgrade the residual in (12) to exact fixed-source solvability.

## Application and remaining issue

The actual geometric source and Lagrangian constructed in [geometric core](geometric-core.md) satisfy the hypotheses, including strict negativity along the chosen compact surface. The theorem therefore supplies an exact prescribed-geometric-source singular reciprocal on an open tube, strengthening a finite jet or a source restriction only on \(L\).

The inverse still diverges on \(L\) and is not an admissible smooth metric. The regularizations (11) change the source. The flat positive-parameter result in [nonlinear fixed-source tube](nonlinear-fixed-source-tube.md) addresses a different step and does not automatically supply a curved fixed-source regularization here. Matching an exterior on the compact K3, maintaining the exact harmonic normalization and the same fixed datum, also remain unsolved.

The result is specifically a convergent zero-parameter singular core theorem. No compact counterexample or unrestricted uniqueness conclusion follows.
