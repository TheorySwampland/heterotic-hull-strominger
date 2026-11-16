# A compact meromorphic reciprocal obstruction

Date: 2026-11-15. A reciprocal satisfying the local smooth-source cancellation at a nonnegative real zero cannot extend as a scalar meromorphic function to a compact complex two-torus. This excludes a class of elliptic-function constructions that is different from the entire-periodic class excluded in [analytic scalar](analytic-scalar.md). Ordinary real analyticity, including the finite-tube construction in [analytic limit](analytic-limit.md), does not supply this compact meromorphic extension. The fixed analytic-source concentration problem remains open. The argument below is an exploration derivation awaiting separate review.

## Hypothesis

Use the flat two-real-coordinate equation

\[
\mathcal F(v)=\Delta v+\det D^2\log v=4\sigma,
\qquad v=1/w,
\]

or equivalently

\[
N(w)=4\sigma w^3,
\quad
N(w)=w(\det D^2w-\Delta w)+2|\nabla w|^2
-\nabla w^T\operatorname{cof}(D^2w)\nabla w.
\tag{1}
\]

Let

\[
A=\mathbb C^2/\Lambda
\]

be a compact complex torus, with a full rank-four real lattice \(\Lambda\). Suppose a real coordinate neighborhood of a point \(p\) is the physical slice in its local affine coordinates \(X,Y\). These affine coordinates specify the flat differential expression (1). Assume:

* \(W\) is a nonzero scalar meromorphic function on \(A\), holomorphic on a complex neighborhood of \(p\).
* Its restriction \(w\) to the physical slice is real and nonnegative, with \(w(p)=0\), and is not the zero germ.
* Equation (1) holds near \(p\) for a smooth real source \(\sigma\).

No global continuation or analyticity of \(\sigma\) is assumed. If the original real torus is embedded in \(A\), the hypotheses only ask for the stated regularity near one physical zero. They allow poles and indeterminacy points elsewhere on \(A\).

**Proposition.** No such \(W\) exists.

## Local input

Translate \(p\) to the origin and write

\[
\zeta=X+iY,\qquad \eta=X-iY.
\]

The local zero and residue results in [analytic scalar, divisor residue](analytic-scalar.md#divisor-residue) give

\[
W=\frac{\zeta\eta}{b(\zeta,\eta)},\qquad b(0,0)=1,
\tag{2}
\]

where \(b\) is a nonvanishing holomorphic germ. In particular, the zero has the normalized quadratic term \(X^2+Y^2\), and the two local zero-divisor branches are the affine complex lines \(\eta=0\) and \(\zeta=0\). The same residue calculation gives, for some \(a\in\mathbb C\),

\[
\left.\partial_\eta W\right|_{\eta=0}
=g_a(\zeta),\qquad
g_a(\zeta)=
\begin{cases}
\dfrac{1-e^{-2a\zeta}}{2a},&a\ne0,\\[6pt]
\zeta,&a=0.
\end{cases}
\tag{3}
\]

Only this established local input is used. In particular, the source need not satisfy any equation away from the original neighborhood.

## Closure of the zero line

Let \(Z\) be the support of the effective zero divisor of \(W\). This is a closed analytic subset of \(A\) of complex dimension one. Consider the holomorphic group homomorphism

\[
\iota:\mathbb C\longrightarrow A,\qquad
\zeta\longmapsto[(\zeta,0)],
\tag{4}
\]

using the affine \((\zeta,\eta)\) coordinates on the universal cover. Equation (2) says that \(\iota^{-1}(Z)\) contains an open neighborhood of zero. The preimage is a closed analytic subset of \(\mathbb C\), so the identity theorem gives

\[
\iota(\mathbb C)\subset Z.
\tag{5}
\]

This statement concerns the zero divisor, not pointwise evaluation at a possible indeterminacy point of \(W\), so intersections with its polar divisor do not interrupt the continuation.

Let \(K\) be the closure of the subgroup \(\iota(\mathbb C)\) in the compact real torus underlying \(A\). It is a connected compact real Lie subgroup. Its tangent space contains the two-real-dimensional complex line tangent to \(\iota\), so \(\dim_{\mathbb R}K\ge2\). By (5), \(K\subset Z\). A complex curve has real dimension two, including its singular locus, hence \(\dim_{\mathbb R}K\le2\). Therefore \(K\) has real dimension exactly two, and its tangent space is the original complex line.

The differential of \(\iota:\mathbb C\to K\) is now an isomorphism of real tangent spaces. Its image is an open subgroup of connected \(K\), hence equals \(K\). Thus the line is already closed:

\[
D:=\iota(\mathbb C)=K\simeq\mathbb C/\Lambda_D,
\tag{6}
\]

where \(\Lambda_D\) is a rank-two lattice. The complex tangent space is translation invariant, so \(D\) is a smooth elliptic subtorus of \(A\).

## Transverse derivative

The constant vector field \(\partial_\eta\) descends to a global holomorphic vector field on \(A\), transverse to \(D\). In particular, the normal bundle has a global translation-invariant trivialization; no factor of automorphy occurs in the derivative below.

The zero divisor of \(W\) has generic multiplicity one along \(D\), as is already visible on the branch \(\eta=0\) in (2) away from its crossing with \(\zeta=0\). Differentiating transversely lowers that generic order from one to zero. Consequently \(\partial_\eta W\) has no polar component along \(D\), and its restriction defines a meromorphic function

\[
f:=\left.(\partial_\eta W)\right|_D
\quad\text{on }D.
\tag{7}
\]

Initially, isolated poles at intersections with other divisors are permitted. The pullback \(\widetilde f=f\circ\iota\) is a meromorphic, \(\Lambda_D\)-periodic function on \(\mathbb C\). Equation (3) identifies it with the entire function \(g_a\) on a neighborhood of zero. The one-variable meromorphic identity theorem therefore gives

\[
\widetilde f=g_a
\quad\text{on all of }\mathbb C.
\tag{8}
\]

In particular, every putative pole of \(f\) is removable. Hence \(f\) is holomorphic on the compact elliptic curve \(D\), and must be constant. But (3) gives \(g_a'(0)=1\). This contradiction proves the proposition.

Equivalently, when \(a\ne0\), the period group of \(g_a\) is the rank-one group \((\pi i/a)\mathbb Z\); when \(a=0\), it has no nonzero period. Neither can contain \(\Lambda_D\).

## Scope

The proposition excludes an exact reciprocal limit with the stated local zero whenever its complexification is a meromorphic scalar function on a compact complex two-torus. It allows arbitrary polar divisors elsewhere, so compact meromorphic continuation is genuinely different from entire continuation. Constructions from elliptic functions descending to such a torus must fail at least one of these hypotheses.

It does not exclude a family merely because every positive-parameter reciprocal happens to have some meromorphic compactification. To apply the proposition to a concentrating family, one must first obtain a nonzero reciprocal limit with the required analytic regularity and a meromorphic extension to one fixed compact torus. Neither that compactness nor a uniform bound on poles has been proved for the original PDE.

Two further escapes remain:

* On the noncompact complexification \((\mathbb C^*)^2\), the isotropic zero line can be a noncompact closed curve. The compact elliptic-curve step fails, and intersections with polar divisors can obstruct the earlier entire-function argument. This note does not exclude that case.
* A real-analytic reciprocal may extend only to a finite tube around the physical torus. The finite-tube reciprocal in [analytic limit](analytic-limit.md) has no contradiction with this proposition. A meromorphic section of a nontrivial line bundle is also outside the scalar-function hypothesis unless its chosen trivialization makes it a global meromorphic function.

No smooth positive concentrating branch for one fixed analytic source is constructed or excluded in this generality. Realization by an allowed fixed K3 curvature-difference source remains an additional requirement beyond this flat model.
