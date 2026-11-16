# Geometric condition at an outer transmission curve

Date: 2026-11-15. A reciprocal core with positive closed coefficient must encounter a further change of principal type before reaching the compact exterior. The change alone does not force a characteristic interface. If an outer matching curve is both sonic and characteristic, however, its Cauchy data satisfy the invariant boundary identities below. If it is also a reciprocal level curve, it must be a round circle. These conditions extend the radial outer-fold calculation without assuming a radial solution or source. They do not establish nonexistence of a general nonradial compact branch. The derivation awaits separate review.

The setting is the real two-variable flat model. This note does not identify a freely prescribed source with a K3 curvature difference, and does not duplicate the exterior Dirichlet-to-Neumann comparison.

## Full principal form and unavoidable type change

Write

\[
\Delta v+\det D^2u=4\sigma,
\qquad u=\log v=-\log w,
\qquad B=I-\tfrac12D^2w.
\tag{1}
\]

The full principal matrix for variations of \(u\) is

\[
M=vI+\operatorname{cof}(D^2u)
=\operatorname{cof}(D^2u+vI).
\]

It differs from the positive closed coefficient \(B\). In dimension two, the equation implies

\[
\det M=v^2+4\sigma-v|\nabla u|^2
=\frac{w-|\nabla w|^2+4\sigma w^3}{w^3}.
\tag{2}
\]

Suppose a reciprocal limit is smooth on the flat torus, positive away from finitely many isolated zeros, and has at one such zero

\[
w=r^2+O_{C^2}(r^6),\qquad B=O(r^4).
\tag{3}
\]

Here the remainder notation includes the corresponding differentiated orders. In its radial/tangential orthonormal frame,

\[
M=\frac1{r^2}
\begin{pmatrix}-1&0\\0&3\end{pmatrix}+O(r^2).
\tag{4}
\]

Thus the punctured core is hyperbolic. At a positive global maximum of \(w\), its gradient vanishes and \(D^2w\leq0\), so

\[
D^2u+vI=w^{-1}(I-D^2w)>0,
\qquad M>0.
\tag{5}
\]

Every path from a sufficiently small punctured core to this positive elliptic region therefore meets \(\det M=0\). This proves a second geometric degeneracy, distinct from the zero of the reciprocal. The zero set need not be a smooth curve, and its normal need not be a null direction of \(M\). Neither a smooth outer fold nor radial characteristic alignment follows from continuity.

There is a related foliation obstruction. Suppose a smooth family of transverse normals extends from a small nearly circular core boundary to a boundary contained in the positive elliptic region. Its quadratic principal coefficient starts negative by (4) and ends positive by (5), so it must vanish somewhere. A continuation cannot keep that entire chosen radial-type foliation noncharacteristic. A zero of this directional coefficient can lie in a hyperbolic region, so this statement must not be confused with \(\det M=0\).

## Flux and the finite logarithmic energy

The exact divergence representation from [analytic scalar](analytic-scalar.md) is

\[
4\sigma=\operatorname{div}J,
\qquad J=\operatorname{cof}B\,\nabla v.
\tag{6}
\]

Under (3), \(\nabla v=O(r^{-3})\) and \(J=O(r)\). Hence the flux through a shrinking core circle tends to zero. For every smooth domain \(\Omega\) whose outer boundary avoids the zeros, the divergence theorem gives

\[
4\int_\Omega\sigma\,dx
=\int_{\partial\Omega}J\cdot n\,d\ell,
\tag{7}
\]

with no atomic core contribution. This also holds directly for each smooth positive member of a family.

The logarithmic energy is finite:

\[
\int_{T^2}\frac1v\,
\nabla v^T\operatorname{cof}B\,\nabla v\,dx
=-4\int_{T^2}\sigma\log v\,dx.
\tag{8}
\]

Both integrands are locally integrable under (3) and bounded \(\sigma\), and the omitted inner boundary term is \(O(r^2|\log r|)\). If \(B\geq0\), its left side is nonnegative. By contrast, if \(B\) is comparable to \(r^4I\), the unweighted energy \(\int\nabla v^T\operatorname{cof}B\nabla v\) generally diverges logarithmically. Testing by \(v\) instead of \(\log v\) cannot silently discard this divergence.

## General sonic characteristic boundary

Let \(\Gamma\) be a smooth closed boundary curve, with outward unit normal \(n\), unit tangent \(t\), arclength \(\ell\), and signed curvature \(k\) defined by

\[
\partial_\ell n=kt,\qquad \partial_\ell t=-kn.
\]

Call the curve characteristic if \(n^TMn=0\), and sonic if \(\det M=0\). If both hold pointwise, symmetry of \(M\) gives \(Mn=0\). In the frame \((n,t)\), this says

\[
D^2u(t,t)=-v,\qquad D^2u(n,t)=0.
\tag{9}
\]

Writing \(a=\partial_nu\), the equivalent boundary Cauchy-data equations are

\[
u_{\ell\ell}+ka=-e^u,
\qquad a_\ell=ku_\ell.
\tag{10}
\]

Equivalently, using the global parallel frame of the flat torus,

\[
\frac{d}{d\ell}\nabla u=-v\,t.
\]

Since the gradient returns to its initial value around a closed curve, this gives the vector period condition

\[
\boxed{\qquad \int_\Gamma v\,d\gamma=0.\qquad}
\tag{11}
\]

Here \(d\gamma=t\,d\ell\) is the globally defined tangent-valued one-form, so (11) makes sense even before choosing a lift of the curve. Equation (2) also fixes the source trace:

\[
\boxed{\qquad |\nabla u|^2=v+\frac{4\sigma}{v}
\quad\text{on }\Gamma.\qquad}
\tag{12}
\]

The nonlinear flux has a particularly simple form on this interface. Since

\[
D^2w(t,t)=1+w u_\ell^2,
\qquad D^2w(n,t)=w a u_\ell,
\]

substitution into \(J=\operatorname{cof}B\nabla v\) gives

\[
\boxed{\qquad J\cdot n=\tfrac12\partial_n v.\qquad}
\tag{13}
\]

Thus an entirely sonic characteristic outer boundary satisfies the global transmission identity

\[
\boxed{\qquad
8\int_\Omega\sigma\,dx
=\int_{\partial\Omega}\partial_n v\,d\ell.
\qquad}
\tag{14}
\]

These are necessary conditions for a particular geometry of matching interface. A sonic interface that is noncharacteristic is not covered by (9)–(14).

## A regular reciprocal level curve

There is a sharper condition when \(\Gamma=\{w=c\}\) bounds a sublevel domain, with \(c>0\) regular. Put

\[
g=|\nabla w|>0,\qquad
A=\partial_ng,\qquad b=\partial_\ell g,\qquad d=gk.
\]

The Hessian and full principal normal coefficient are

\[
D^2w=
\begin{pmatrix}A&b\\b&d\end{pmatrix},
\qquad n^TMn=\frac{1-d}{c}.
\tag{15}
\]

The exact scalar equation restricted to this level is

\[
4c^3\sigma=c(d-1)A-cb^2-cd+(2-d)g^2.
\tag{16}
\]

Therefore a characteristic level, \(d=gk=1\), loses the undetermined normal Hessian and must satisfy

\[
\boxed{\qquad
4c^3\sigma=g^2-c\bigl(1+(\partial_\ell g)^2\bigr).
\qquad}
\tag{17}
\]

On the same curve,

\[
M=
\begin{pmatrix}
0&b/c\\
b/c&(1-A)/c+g^2/c^2
\end{pmatrix},
\qquad \det M=-\frac{b^2}{c^2}.
\tag{18}
\]

Consequently a noncircular characteristic reciprocal level is hyperbolic wherever \(\partial_\ell g\ne0\). It is not an everywhere sonic fold merely because its normal principal coefficient vanishes.

If the entire connected level component is also sonic, (18) forces \(g\) constant, hence \(k=1/g\) constant and positive. Its lift to the Euclidean plane is a round circle; closure makes it contractible. Its radius is \(g\), and (17) gives the constant trace

\[
\sigma|_\Gamma=\frac{g^2-c}{4c^3}.
\tag{19}
\]

Thus a genuinely nonradial sonic matching curve cannot simultaneously remain a characteristic reciprocal level. This is a restriction on the interface, not a proof that the solution is radial on either side. Independently, if \(\sigma\) is constant along a closed characteristic level, applying (17) at a maximum and minimum of \(g\) forces those extrema to agree, with the same circle conclusion.

## A source budget for characteristic sublevels

For any regular reciprocal sublevel, the exact flux is

\[
J\cdot n=-\frac{g}{c^2}\left(1-\frac{gk}{2}\right).
\tag{20}
\]

If \(B>0\) on its boundary, (7) implies

\[
\int_{\{w<c\}}\sigma\,dx<0
\tag{21}
\]

for every nonempty proper regular sublevel. The same conclusion holds for a connected component separately. This is a source-distribution restriction relative to the unknown reciprocal, not just the total integral condition.

If the entire boundary of a connected sublevel \(\Omega\) is characteristic, (20) becomes

\[
\int_\Omega\sigma\,dx
=-\frac1{8c^2}\int_{\partial\Omega}g\,d\ell.
\tag{22}
\]

Here \(k=1/g>0\). Gauss–Bonnet on the flat torus gives \(2\pi\chi(\Omega)=\int_{\partial\Omega}k\,d\ell>0\), so the proper connected domain is a disk and its boundary has total curvature \(2\pi\). Multiplying (17) by \(k\), integrating, and using (22) gives

\[
\boxed{\quad
\int_{\partial\Omega}\sigma k\,d\ell
+\frac2c\int_\Omega\sigma\,dx
=-\frac1{4c^2}
\left(2\pi+\int_{\partial\Omega}
(\partial_\ell g)^2k\,d\ell\right).
\quad}
\tag{23}
\]

This identity combines the local characteristic trace and global source flux. In particular, if \(m=\|\sigma_-\|_\infty\) and \(\mathcal A=\operatorname{Area}(T^2)\), then every such characteristic sublevel must satisfy

\[
\boxed{\qquad 4m\bigl(\pi c^2+\mathcal A c\bigr)\geq\pi.\qquad}
\tag{24}
\]

Indeed the left side of (23) is bounded below by \(-2\pi m-2\mathcal A m/c\), whereas its right side is at most \(-\pi/(2c^2)\). Thus for one bounded fixed source, an entirely characteristic sublevel boundary cannot approach the zero reciprocal value. A source-free region cannot contain such a complete matching domain. No analyticity assumption is needed for these conclusions.

## Scope

The outer principal-type change is unavoidable under the stated core and compactness hypotheses. Characteristic alignment of an outer sonic curve is an additional hypothesis; an arbitrary nonradial continuation can meet a noncharacteristic sonic set instead. Even with characteristic alignment, a nonconstant reciprocal trace can evade the round-circle restriction while still having to satisfy (10)–(14).

The identities do not bound the logarithmically diverging inverse mass, and the positive lower bound on a characteristic boundary's reciprocal value is compatible with the previously constructed smooth radial branch. They provide exact transmission tests for proposed compact analytic constructions, rather than an unconditional exclusion or a solved global matching problem.
