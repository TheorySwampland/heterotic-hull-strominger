# A compact reciprocal bound for the geometric source

Date: 2026-11-15. Positivity of the closed coefficient and an upper source bound give a global upper bound for a reciprocal with minimum zero, and a logarithmic oscillation bound for an arbitrary positive reciprocal. For actual positive scalar solutions whose mean is bounded below, the latter gives a uniform positive lower bound for the solution itself. The estimate applies through the change of type of the scalar equation. For a geometric curvature-difference source on a Ricci-flat K3, its constant depends only on the background metric and the lower mean bound, independently of the gauge connection. Compact continuation of the prescribed singular germ remains open. The derivation awaits separate review.

## Statement

Let \((S,\kappa)\) be a fixed connected compact Kähler surface, and set

\[
D=i\partial\bar\partial,\qquad dV_\kappa=\frac{\kappa^2}{2},
\qquad P_W=i\partial W\wedge\bar\partial W.
\]

Suppose that \(W\in C^2(S)\) satisfies

\[
W\geq0,\qquad \min_S W=0,\qquad
B:=\kappa-2DW\geq0.
\tag{1}
\]

Assume, on \(\{W>0\}\), that

\[
D(W^{-1})\wedge B=\sigma\,dV_\kappa,
\qquad \sigma\leq K.
\tag{2}
\]

**Proposition.** There is a constant \(C_\kappa\), independent of \(W\), \(\sigma\), and \(K\), such that

\[
\boxed{\quad
\sup_S W\leq C_\kappa\bigl[1+\log(1+K_+)\bigr],
\qquad K_+=\max(K,0).
\quad}
\tag{3}
\]

The logarithmic dependence is sufficient, with no sharpness assertion. The result uses neither a lower source bound nor a positive lower bound for \(B\). It requires no analyticity, prescribed zero set, or vanishing order. An absolute bound independent of the minimum requires normalization: arbitrarily large positive constants satisfy (2) with \(\sigma=0\). The positive-solution extension below instead keeps track of \(\min W\).

For the geometric datum of [the bundle construction](geometric-bundle.md),

\[
\sigma=|R_\kappa|^2-|F_h|^2\leq |R_\kappa|^2.
\tag{4}
\]

Consequently every compact singular reciprocal satisfying (1)–(2) obeys

\[
\sup_S W\leq C_\kappa.
\tag{5}
\]

Here the second constant absorbs the fixed curvature bound. It is independent of the chosen HYM bundle metric, even when its negative contribution to \(\sigma\) is large. This application uses the one-sided geometric energy identity; it does not require an estimate for \(|F_h|\).

## Exponential tail

The function \(\varphi=-2W\) is normalized \(\kappa\)-plurisubharmonic:

\[
\kappa+D\varphi=B\geq0,
\qquad \sup_S\varphi=0.
\]

Uniform exponential integrability gives constants \(a,C>0\), depending only on \(\kappa\), with

\[
\int_S e^{aW}\,dV_\kappa\leq C.
\tag{6}
\]

One primary formulation is Definition 1.2 and Proposition 1.4 of [Berman–Boucksom–Eyssidieux–Guedj–Zeriahi, *Kähler–Einstein metrics and the Kähler–Ricci flow on log Fano varieties*](https://www.math.univ-toulouse.fr/~guedj/fichierspdf/BBEGZ.pdf), printed pages 34–35. Their preliminary statement applies on compact Kähler spaces; smooth volume is a tame measure and has positive alpha invariant. Thus

\[
\operatorname{Vol}_\kappa\{W\geq t\}\leq C e^{-at}.
\tag{7}
\]

This controls the volume of a high peak. The equation controls its Hessian determinant on a contact set, which prevents the peak from occupying an arbitrarily small volume.

## Contact estimate

Write \(M=\max_S W\), and center a holomorphic coordinate ball \(B_r\subset\mathbb C^2\) at a maximizing point. Compactness supplies a uniform radius and comparison constants. Put

\[
\eta=D|z|^2,
\]

and choose a fixed \(\delta>0\) sufficiently small that

\[
\kappa-4\delta\eta\geq0
\quad\text{on }B_r.
\tag{8}
\]

Set \(U=-W+\delta|z|^2\). For every real slope \(\xi\in\mathbb R^4\) with \(|\xi|<\delta r/4\), the function \(U-\xi\cdot z\) takes its minimum in the interior of \(B_r\): its boundary value exceeds its value \(-M\) at the center. Let \(E\) be the lower contact set restricted to these slopes. At every point of \(E\),

\[
D^2_{\mathbb R}U\geq0,\qquad
W\geq M+\delta|z|^2-\xi\cdot z
\geq M-\frac{\delta r^2}{64}.
\tag{9}
\]

The gradient image \(\nabla U(E)\) contains the slope ball. The area formula therefore yields a fixed \(c_0>0\) such that

\[
c_0\leq\int_E\det_{\mathbb R}D^2_{\mathbb R}U\,dx.
\tag{10}
\]

This is the elementary contact-set argument in [Székelyhidi, *Fully non-linear elliptic equations on compact Hermitian manifolds*, Proposition 11](https://arxiv.org/pdf/1501.02762), printed page 10. It is used here as a geometric area estimate, without assuming ellipticity of (2).

If \(M\) exceeds a fixed constant, (9) puts \(E\) inside \(\{W>0\}\). Define

\[
A=DU=-DW+\delta\eta\geq0
\quad\text{on }E.
\]

Multiplying (2) by \(W^2\) gives

\[
\sigma W^2dV_\kappa
=-DW\wedge B+\frac{2}{W}P_W\wedge B.
\tag{11}
\]

The final term is nonnegative. Since \(B=\kappa-2\delta\eta+2A\),

\[
\begin{aligned}
-DW\wedge B
&=(A-\delta\eta)\wedge(\kappa-2\delta\eta+2A)\\
&=2A^2+A\wedge(\kappa-4\delta\eta)
-\delta\eta\wedge\kappa+2\delta^2\eta^2\\
&\geq2A^2-C\,dV_\kappa.
\end{aligned}
\tag{12}
\]

It follows that

\[
\det_{\mathbb C}(U_{i\bar j})
\leq C(1+K_+M^2)
\quad\text{on }E.
\tag{13}
\]

For a nonnegative real Hessian in complex dimension two,

\[
\det_{\mathbb R}D^2_{\mathbb R}U
\leq16\bigl[\det_{\mathbb C}(U_{i\bar j})\bigr]^2.
\tag{14}
\]

This is equation (47) in the same [Székelyhidi paper](https://arxiv.org/pdf/1501.02762), printed page 9. Combining (7), (9), (10), (13), and (14) gives

\[
c_0\leq C(1+K_+^2M^4)e^{-aM}.
\tag{15}
\]

The elementary bound \(1+M^4\leq C_a e^{aM/2}\) implies

\[
e^{aM/2}\leq C(1+K_+^2),
\]

which proves (3). If \(M\) was below the fixed threshold needed to avoid the zero set, the result already holds.

The constants can be chosen uniformly for a smoothly compact family of positive background Kähler metrics on a fixed complex surface. For the exponential estimate, if \(\kappa_s\leq C\kappa_{\mathrm{ref}}\), then \(-2W/C\) is normalized \(\kappa_{\mathrm{ref}}\)-plurisubharmonic. Uniform coordinate comparison supplies the remaining constants. A compact family of smooth Ricci-flat metrics also has a uniform upper bound in (4).

## Geometric moment condition

Now impose the additional hypotheses relevant to the singular matching problem. Let \(L\) be the compact analytic Lagrangian of [the fixed geometric core](geometric-core.md), assume \(W>0\) on \(S\setminus L\), and suppose near \(L\) that

\[
W=q+q^3h,\qquad Dq=\frac12\kappa,
\tag{16}
\]

as in [the prescribed singular-source theorem](singular-source.md). Assume \(B>0\) off \(L\). In terms of normal distance \(r\),

\[
W\asymp r^2,\qquad dW=O(r),\qquad B=O(r^4).
\tag{17}
\]

Take \(d^c=\frac i2(\bar\partial-\partial)\), so \(dd^c=D\). The inner boundary flux of \(d^c(W^{-1})\wedge B\) over a radius-\(r\) normal tube is \(O(r^2)\), and hence vanishes. Stokes' theorem on the complement of the tube gives, for every \(F\in C^1([0,M])\),

\[
\boxed{\quad
\int_S F(W)\,\psi
=\int_{S\setminus L}F'(W)W^{-2}P_W\wedge B,
\qquad \psi=\sigma dV_\kappa.
\quad}
\tag{18}
\]

Both sides are finite. In particular, every increasing \(F\) gives a nonnegative left-hand side. For the actual curvature-difference source, this says

\[
\int_S F(W)|F_h|^2\,dV_\kappa
\leq\int_S F(W)|R_\kappa|^2\,dV_\kappa.
\tag{19}
\]

Equivalently, for every nonempty regular level \(0<t<M\),

\[
\int_{\{W<t\}}\psi
=-t^{-2}\int_{\{W=t\}}d^cW\wedge B<0.
\tag{20}
\]

The level set is oriented as the outward boundary of \(\{W<t\}\). Its flux is positive because \(dW\ne0\) and \(B>0\). Thus every sublevel must contain more gauge curvature energy than tangent curvature energy. The negative source near the prescribed \(L\) is compatible with this condition; negativity there alone does not guarantee it for larger sublevels.

Taking \(F(t)=t\) in (18), using (5), and using the equal total energies \(Q=192\pi^2\) from [the geometric source](geometric-bundle.md), yields

\[
0<\int_{S\setminus L}i\partial\log W\wedge\bar\partial\log W\wedge B
=\int_S W\psi
\leq C_\kappa Q.
\tag{21}
\]

The strict inequality uses the nonconstant profile and positivity of \(B\) off \(L\). Because \(B\) degenerates at \(L\), this weighted energy bound does not control the divergent mass of \(W^{-1}\).

## Positive solution

The same argument applies to an actual positive solution without subtracting its minimum in the equation. Suppose \(W\in C^2(S)\) is strictly positive, \(B=\kappa-2DW\geq0\), and (2) holds everywhere. Set

\[
m=\min_S W,\qquad M=\max_S W,\qquad H=M-m.
\]

**Positive-solution estimate.** There is a background constant such that

\[
\boxed{\quad
H\leq C_\kappa\left[1+\log(1+K_+)+\log(1+m)\right].
\quad}
\tag{22}
\]

Indeed, \(\varphi=-2(W-m)\) is normalized \(\kappa\)-plurisubharmonic, so

\[
\int_S e^{a(W-m)}\,dV_\kappa\leq C.
\tag{23}
\]

Use \(U=-(W-m)+\delta|z|^2\) in the contact construction. Its derivatives and the contact estimate (9) are unchanged. The equation continues to involve \(W\), not \(W-m\); thus the determinant bound remains \(C(1+K_+M^2)\). The contact set is now always in the domain of the equation. Equations (10)–(14) and (23) give

\[
c_0\leq C(1+K_+^2M^4)e^{-aH}
\leq C(1+K_+^2)(1+m)^4(1+H)^4e^{-aH}.
\tag{24}
\]

Here \(M=m+H\leq(1+m)(1+H)\). Absorbing \((1+H)^4\) into \(C_a e^{aH/2}\) gives the more explicit estimate

\[
H\leq\frac2a\left[C_0+\log(1+K_+^2)+4\log(1+m)\right],
\tag{25}
\]

where \(a>0\) and \(C_0\geq0\) depend only on the background. This proves (22).

Now let \(v=W^{-1}>0\) solve the scalar anomaly equation

\[
\mathcal F_\kappa(v)
=Dv\wedge\bigl(\kappa-2D(v^{-1})\bigr)
=\sigma\,dV_\kappa,
\qquad \kappa-2D(v^{-1})\geq0.
\]

Write its volume mean as

\[
\overline v=\frac1{\operatorname{Vol}_\kappa(S)}
\int_S v\,dV_\kappa.
\]

Since \(v\leq m^{-1}\), one has \(m\leq\overline v^{-1}\). Therefore (22) yields the quantitative lower bound

\[
\boxed{\quad
\min_S v=\frac1M
\geq
\left\{\overline v^{-1}
+C_\kappa\left[1+\log(1+K_+)
+\log(1+\overline v^{-1})\right]\right\}^{-1}.
\quad}
\tag{26}
\]

For the geometric source (4), any branch with \(\overline v\geq a_0>0\) consequently satisfies

\[
\max_S(v^{-1})\leq C_{\kappa,a_0},
\qquad \min_S v\geq c_{\kappa,a_0}>0.
\tag{27}
\]

In particular, if \(\overline v_j\to\infty\), then

\[
\min_S(v_j^{-1})\leq\overline v_j^{-1}\longrightarrow0,
\qquad \max_S(v_j^{-1})\leq C_\kappa,
\qquad \min_S v_j\geq c_\kappa
\tag{28}
\]

for all sufficiently large \(j\). These estimates are uniform for the compact background families described after (15). They apply to positive scalar solutions satisfying the displayed closed-coefficient positivity condition; no assertion that this condition holds for every solution of the full Hull–Strominger system is needed.

For these positive solutions, the moment identity (18) follows directly by integration by parts on the compact surface, with no inner boundary. Thus a geometric branch with \(\overline v\geq a_0\) also has

\[
0\leq\int_S i\partial\log(v^{-1})\wedge\bar\partial\log(v^{-1})
\wedge\bigl(\kappa-2D(v^{-1})\bigr)
\leq C_{\kappa,a_0}Q.
\tag{29}
\]

Neither (28) nor (29) bounds \(\max v_j\), the mean itself, or the curvature. They do not establish a smooth reciprocal limit or classify a possible zero set. In particular, they remain compatible with the divergent scalar mass that motivates the singular-core construction.

## Remaining compact matching problem

For fixed \(\kappa\), \(\psi\), \(L\), and canonical \(q\), the normalization (16) determines a unique analytic germ by [the singular-source theorem](singular-source.md). If this germ extends to a globally real-analytic function on the connected surface, the extension is unique by the real-analytic identity theorem. This fixes any exterior finite part determined solely by that extension. It gives neither existence of the extension nor uniqueness among other singular normalizations.

The present bound controls its possible amplitude, while (19)–(20) constrain how its sublevels may distribute the two curvature energies. No contradiction with the fixed geometric datum has been obtained. These conditions also hold for suitable freely generated sources, so they are not a general nonexistence argument.

In particular, the contact proof does not supply higher derivative estimates or a continuation mechanism through the outer change of type. A compact extension of (16) satisfying the prescribed source and \(B>0\) off \(L\) is still missing. An exact positive-parameter family for that same compact datum is a separate problem. Although (27)–(28) give uniform reciprocal amplitude bounds for any such family with a positive lower mean bound, they do not construct the opening of the quadratic zero or determine its logarithmic mass and finite-part normalization.
