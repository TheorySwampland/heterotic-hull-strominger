# Reciprocal degeneration and a logarithmic mass profile

The reciprocal variable gives a closed coefficient form and a local degeneration with unbounded mass. It also restricts the geometry of a smooth reciprocal limit. These results concern the scalar product ansatz in [sourced scalar](sourced-scalar.md); they neither construct a compact extra branch nor settle the full research proposition. The calculations await separate review.

## Closed coefficient form

Let \((S,\kappa)\) be a compact Kähler surface and write

\[
D=i\partial\bar\partial=dd^c,
\qquad d^c=\frac i2(\bar\partial-\partial),
\qquad w=\frac1v,
\qquad P=i\partial w\wedge\bar\partial w.
\]

The scalar equation is

\[
Dv\wedge\kappa+2(D\log v)^2=\psi.
\tag{1}
\]

The identity

\[
Dv\wedge Dw=-(D\log v)^2
\]

puts it in the exact form

\[
\boxed{\quad Dv\wedge\widehat\kappa=\psi,
\qquad \widehat\kappa=\kappa-2Dw.\quad}
\tag{2}
\]

Unlike the principal form \(v\kappa+4D\log v\), the form \(\widehat\kappa\) is closed and belongs to the fixed de Rham class \([\kappa]\). Positivity of the unknown \(v\) does not imply positivity of \(\widehat\kappa\).

Equation (2) also gives

\[
\psi=-d\bigl(w^{-2}d^cw\wedge\widehat\kappa\bigr),
\]

and therefore, for every smooth real function \(F\) on the range of \(w\),

\[
\boxed{\quad
\int_S F(w)\psi
=\int_S F'(w)w^{-2}P\wedge\widehat\kappa.
\quad}
\tag{3}
\]

In particular,

\[
\int_Sw^q\psi
=q\int_Sw^{q-3}P\wedge\widehat\kappa.
\]

For every regular value \(t\), with the boundary oriented outward from \(\{w<t\}\),

\[
\int_{\{w<t\}}\psi
=-t^{-2}\int_{\{w=t\}}d^cw\wedge\widehat\kappa.
\tag{4}
\]

These are exact flux identities. They do not have a coercive sign for arbitrary solutions because \(\widehat\kappa\) may be indefinite. Its class fixes \(\int_S\widehat\kappa^2=\int_S\kappa^2>0\), which prevents it from vanishing everywhere but does not prevent a vanishing local patch.

## Degeneration of the closed coefficient

The upper contact argument in [sourced scalar](sourced-scalar.md) gives one more necessary condition on any additional solution of sufficiently large mean \(M\). There is a contact point with a member \(V_N\) of the standard family, where

\[
v\geq M-C_0,
\qquad D\log v<-\frac v4\kappa,
\qquad dv=dV_N,
\qquad |dV_N|_\kappa\leq C.
\]

At this point

\[
Dw=-v^{-1}D\log v+v^{-1}i\partial\log v\wedge\bar\partial\log v
>\frac14\kappa,
\qquad |\partial w|_\kappa=O(v^{-2}).
\tag{5}
\]

If \(\widehat\kappa\) is nonpositive in some direction there, then \(\lambda_{\min,\kappa}(\widehat\kappa)\leq0\). Otherwise let \(a,b\) be the eigenvalues of \(Dw\) relative to \(\kappa\). They lie in \((1/4,1/2)\). The polynomial reciprocal equation

\[
2(wDw-2P)\wedge(Dw-\kappa/2)=w^3\psi
\tag{6}
\]

and (5) imply

\[
4ab-a-b=O(v^{-2}).
\]

Put \(a=1/2-\delta_1\), \(b=1/2-\delta_2\), with \(0<\delta_i<1/4\). Then

\[
4ab-a-b=-(\delta_1+\delta_2)+4\delta_1\delta_2
\leq-\frac12(\delta_1+\delta_2).
\]

It follows that \(\delta_1+\delta_2=O(v^{-2})\). In the positive case both eigenvalues of \(\widehat\kappa\) therefore tend to zero at this contact point. In either case,

\[
\boxed{\quad
\lambda_{\min,\kappa}(\widehat\kappa)(p)
\leq\frac{C}{M^2}.
\quad}
\tag{7}
\]

Thus a fixed lower bound \(\widehat\kappa\geq\delta\kappa>0\) excludes additional solutions at sufficiently large mean without a separate derivative hypothesis. The equations have not supplied such a lower bound.

## A local profile with divergent mass

The radial profile in the earlier note has bounded mass on a fixed ball as its peak grows. A different source-free profile has logarithmically divergent mass.

On \(\mathbb C^2\), use \(z_j=x_j+iy_j\),

\[
\kappa=i\sum_{j=1}^2 dz_j\wedge d\bar z_j,
\qquad
w_\varepsilon=\varepsilon+x_1^2+x_2^2,
\qquad
v_\varepsilon=\frac1{w_\varepsilon},
\quad\varepsilon>0.
\tag{8}
\]

Here \(Dw_\varepsilon=\kappa/2\), so \(\widehat\kappa=0\) exactly. Equation (2) proves that (8) solves the full source-free scalar equation on this open noncompact space. Equivalently, the second factor in (6) vanishes. It is invariant under translations in \(y_1,y_2\), and those directions can be quotiented by a lattice to obtain a local tube around a totally real two torus.

On a fixed product of a disk in the \(x\) variables and a bounded set or torus in the \(y\) variables,

\[
\int v_\varepsilon\,\frac{\kappa^2}{2}
=C\log(1/\varepsilon)+O(1),
\qquad C>0.
\tag{9}
\]

Indeed its normal integral is

\[
\int_{x_1^2+x_2^2<R^2}
\frac{dx_1dx_2}{\varepsilon+x_1^2+x_2^2}
=\pi\log\frac{\varepsilon+R^2}{\varepsilon}.
\]

The principal form \(v\kappa+4D\log v\) has eigenvalues

\[
-\frac1{\varepsilon+r^2},
\qquad
\frac{3r^2-\varepsilon}{(\varepsilon+r^2)^2},
\qquad r^2=x_1^2+x_2^2.
\]

It changes type across \(r^2=\varepsilon/3\). This profile supplies both type change and the divergent local mean required by the small-coupling normalization. It remains a local model; the compact source-free problem is rigid.

## Curved local version

The mechanism \(Dw=\kappa/2\) is not restricted to a flat metric. Suppose \(\kappa\) is real analytic and \(L\) is a real analytic Lagrangian surface in a sufficiently small coordinate neighborhood. Choose a real analytic potential \(p\) with \(Dp=\kappa/2\).

The complex one-form \(2\partial p\) restricts to a closed form on \(L\), because \(d(2\partial p)=2iDp\) restricts to zero there. On a simply connected patch of \(L\), choose a primitive \(F_L\). Real analytic functions on a real analytic totally real submanifold extend holomorphically to a neighborhood, so extend \(F_L\) to a holomorphic function \(F\). Since \(dF\) and \(2\partial p\) agree on \(TL\), and both are complex linear, they agree as covectors at every point of \(L\).

After adjusting a constant,

\[
w=p-\operatorname{Re}F
\]

satisfies \(w=0\), \(dw=0\) on \(L\), and \(Dw=\kappa/2\) throughout the neighborhood. Its real Hessian vanishes on tangent and mixed directions along \(L\). Positivity of its Levi form makes the normal Hessian positive definite. After shrinking the neighborhood, \(w\geq0\) with a quadratic normal zero along \(L\).

Consequently \(v_\varepsilon=(w+\varepsilon)^{-1}\) is again an exact local source-free solution and has the logarithmic mass behavior (9). The subsequent [compact tube argument](compact-tube.md) proves that these normalized potentials glue uniquely around an entire compact real-analytic Lagrangian, with no monodromy obstruction, and computes the logarithmic mass coefficient. Matching a prescribed nonzero bundle source remains an additional problem.

## Quadratic zero of a reciprocal limit

Suppose a nonnegative \(C^2\) function \(w_0\) satisfies (6), with smooth \(\kappa,\psi\), and has a Morse–Bott zero. Its quadratic Taylor polynomial \(Q\) in a \(\kappa\)-unitary holomorphic coordinate frame must satisfy

\[
(Q\,DQ-2i\partial Q\wedge\bar\partial Q)
\wedge(DQ-\kappa_0/2)=0.
\tag{10}
\]

The right side of (6) is of order six, while (10) is the homogeneous term of degree two. Curvature and variation of \(\kappa\) do not alter that leading term.

A real codimension one zero is impossible: after a unitary rotation its nonzero quadratic form is \(Q=\lambda x_1^2\), \(\lambda>0\), and direct substitution in (10) is nonzero.

For a real codimension two zero, choose an orthonormal eigenbasis of its real normal Hessian and put it into the unitary normal form

\[
Q=\lambda x_1^2+\mu(cy_1+sx_2)^2,
\qquad \lambda,\mu>0,
\qquad c^2+s^2=1,\quad s\geq0.
\tag{11}
\]

The number \(|c|\) is the absolute Kähler angle cosine of the normal plane. The case \(s=0\) is a complex normal plane, equivalently a complex tangent plane to the zero set.

Let \(A=DQ\) denote its Hermitian coefficient matrix. Then

\[
A=\frac12
\begin{pmatrix}
\lambda+\mu c^2&-i\mu cs\\
i\mu cs&\mu s^2
\end{pmatrix},
\qquad
\operatorname{tr}A=\frac{\lambda+\mu}{2},
\qquad
\det A=\frac{\lambda\mu s^2}{4}.
\]

Comparing the coefficients of the two independent squared normal variables in (10) gives

\[
\frac{\lambda\mu s^2}{2}-\frac{\lambda+\mu}{4}
=\lambda\mu s^2-\lambda
=\lambda\mu s^2-\mu.
\]

Thus

\[
\boxed{\quad \lambda=\mu=s^{-2},\qquad s>0.\quad}
\tag{12}
\]

In particular, a nondegenerate reciprocal zero along a complex curve is impossible. A totally real codimension two zero is permitted, with a constrained quadratic coefficient. The Lagrangian case \(s=1\) is exactly (8).

For each flat quadratic form (11) satisfying (12), one has separately

\[
DQ\wedge(DQ-\kappa_0/2)=0,
\qquad
i\partial Q\wedge\bar\partial Q\wedge(DQ-\kappa_0/2)=0.
\]

Hence \(1/(Q+\varepsilon)\) is an exact source-free local solution for every \(\varepsilon>0\), not only a formal leading profile. Non-Lagrangian totally real normal planes give \(\widehat\kappa\neq0\), with an indefinite closed coefficient; their local inverse mass still diverges logarithmically.

## Conditional concentration geometry

Let additional solutions have means \(M_j\to\infty\), and suppose their reciprocals \(w_j\) converge in \(C^2\) to \(w_0\), whose zero set is a compact Morse–Bott submanifold, or a finite union of such components. The polynomial equation passes to the limit. The earlier bound \(\min v_j<C\) ensures that \(w_0\) is not identically zero.

If every zero component has real codimension at least three, then \(\int_S1/w_j\) is uniformly bounded, a contradiction. In a tubular coordinate chart, transverse Hessian positivity persists uniformly for \(w_j\). Minimizing along each normal fiber gives a center \(a_j\) and a bound

\[
w_j\geq c|x-a_j|^2.
\]

The integral of \(|x-a_j|^{-2}\) on a bounded normal ball is uniformly finite in real dimension at least three. Away from the zero set, \(w_j\) has a uniform positive lower bound.

Codimension one is excluded by (10), and a codimension two component must be totally real by (12). Therefore a controlled Morse–Bott reciprocal limit with unbounded mean necessarily contains a totally real codimension two zero component. This is a conditional description of concentration; existence of such a reciprocal limit is not established, and more singular zero sets or failure of reciprocal \(C^2\) compactness remain possible.

## Obstruction to additive compact regularization

The local profile cannot be globalized merely by replacing a fixed nonnegative function \(w\) on compact \(S\) by \(w+\varepsilon\). Suppose \(v_\varepsilon=(w+\varepsilon)^{-1}\) solved (1) with the same \(\psi\) for infinitely many positive \(\varepsilon\). At each point, (6) would be the polynomial identity

\[
2\bigl((w+\varepsilon)Dw-2P\bigr)
\wedge(Dw-\kappa/2)
=(w+\varepsilon)^3\psi.
\]

Its left side is affine in \(\varepsilon\), while its cubic coefficient on the right is \(\psi\). Thus \(\psi=0\). Every corresponding compact positive solution is then constant by the source-free minimum principle already established in [K3 product](k3-product.md), so \(w\) is constant too.

An actual compact branch would require a parameter-dependent exterior correction and matching across the type-changing region, for the single geometric source fixed by an allowed bundle. The local large-mass model removes the earlier finite-mass obstruction but does not supply that matching theorem.

The source of an allowed K3 product datum is real analytic. Consequently an exact open patch with \(\widehat\kappa=0\) cannot persist in a compact solution; the source-free leading model needs a correction even in that patch. A fixed nonzero radial analytic source still permits an exact local logarithmic-mass family. Both statements, and their distinction from the unresolved compact matching, are derived in [geometric source](geometric-source.md).
