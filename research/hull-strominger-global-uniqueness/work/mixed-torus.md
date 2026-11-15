# Mixed real and imaginary torus coupling

For metrics depending on the three real torus coordinates, fiber integration of the full Chern anomaly gives a scalar necessary equation coupling the real and imaginary parts of the balanced matrix. The pure imaginary family has a positive determinant term, but variable real coefficients introduce a term of indefinite sign. This explains why the pure-sector minimum principle cannot be transferred directly to the full numerical search. It is a necessary reduction, not a construction of a solution; the calculations await separate review.

## Balanced matrix and metric convention

On a product complex three torus, write \(z_j=x_j+iy_j\) and consider a positive Hermitian matrix \(H(x)\), independent of \(y\). Use

\[
H=S+iC(b),\qquad C(b)v=b\times v,
\]

where \(S\) is real symmetric and \(b\) is real. Conformal balance is the divergence condition on \(H\). Its real and imaginary parts are

\[
\sum_i\partial_i S_{ij}=0,
\qquad \operatorname{curl}b=0.
\]

Thus \(b=b_0+\nabla\phi\), where \(b_0\) is constant and \(\phi\) is a smooth periodic real function. The corresponding metric matrix in

\[
\omega=iG_{j\bar k}\,dz_j\wedge d\bar z_k
\]

is

\[
G=\operatorname{adj}H
=\operatorname{adj}S-bb^T-iC(Sb).
\tag{1}
\]

The identity follows by diagonalizing the real symmetric matrix \(S\) with a real orthogonal change of basis and expanding its cofactors. It is a polynomial identity and does not require \(S\) and \(C(b)\) to commute.

With this differential-form convention, the Hermitian matrix for the tangent metric in a bar-first column-vector pairing is \(h=G^T\). Its Chern connection is \(A=h^{-1}\partial h\). This transpose matters for complex off-diagonal coefficients; the earlier real-symmetric search could not distinguish it.

## Fiber integral of the anomaly equation

Let \(D=dd^c=i\partial\bar\partial\), with \(d^c=\frac i2(\bar\partial-\partial)\). Equation (1) shows that the coefficient of \(dy_1\wedge dy_2\wedge dy_3\) in \(d^c\omega\) is

\[
-\operatorname{div}(Sb).
\]

Indeed the purely \(dy\)-part of \(\omega\) is

\[
-2\bigl((Sb)_1dy_2dy_3+(Sb)_2dy_3dy_1+(Sb)_3dy_1dy_2\bigr),
\]

and \(d^c\) differentiates an \(x\)-dependent coefficient by \(\frac12\sum_i\partial_i\,dy_i\).

The global holomorphic tangent frame on the torus gives the Chern–Simons identity

\[
\operatorname{Tr}R^2=d\,\operatorname{CS}(A),
\qquad
\operatorname{CS}(A)=\operatorname{Tr}\left(A\wedge dA+\frac23A^3\right).
\]

On a fixed \(y\)-fiber, \(A=\frac i2h^{-1}h_jdy_j\) and \(d_yA=0\). Therefore its fiber coefficient is

\[
-\frac i{12}\,[\operatorname{Tr}(h^{-1}d_xh)^3]_{123}
=\frac i{12}\,[\operatorname{Tr}(G^{-1}d_xG)^3]_{123}.
\]

The last sign comes from reversing three one-form factors under matrix transposition. Define the real scalar

\[
\rho(G)=\frac i{12}
[\operatorname{Tr}(G^{-1}d_xG)^3]_{123}.
\tag{2}
\]

The trace three-form is purely imaginary on the positive Hermitian cone. Fiber integration of \(D\omega=\alpha'\operatorname{Tr}R^2\) now gives

\[
d_x\bigl(\operatorname{div}(Sb)+\alpha'\rho(G)\bigr)=0.
\]

The constant is zero. The divergence integrates to zero on the real torus. The three-form \(\operatorname{Tr}(G^{-1}dG)^3\) is closed: the Maurer–Cartan equation reduces its derivative to \(-\operatorname{Tr}(G^{-1}dG)^4=0\), the last equality following from graded cyclicity of the trace. The positive Hermitian cone is convex, so this closed form is exact there. Its pullback by the periodic map \(G\) has zero integral as well.

Consequently every solution in this real-coordinate-dependent family satisfies

\[
\boxed{
S:D^2\phi+\alpha'\rho(G)=0,
\qquad b=b_0+\nabla\phi.
}
\tag{3}
\]

Here \(D^2\phi\) denotes the ordinary real Hessian, distinct from \(D=i\partial\bar\partial\). This reduction uses only the fiber-integrated component of the anomaly equation. All other components remain necessary.

## Mixed term at a minimum

The coefficient in (3) need not have the favorable sign of the constant-real-part case. To see this explicitly, consider a point where

\[
S=I,\qquad b=0,\qquad
B_i=\partial_iS,\qquad c_i=\partial_i b.
\]

Let \(D_b\) be the matrix with columns \(c_i\). When \(b=\nabla\phi\), it is the real Hessian of \(\phi\). Differentiating (1) gives

\[
\partial_iG=P_i-iC(c_i),
\qquad P_i=(\operatorname{tr}B_i)I-B_i.
\]

For cyclic \((i,j,k)\), define \(v_{jk}\) by

\[
[B_j,B_k]=C(v_{jk}).
\]

Expanding the trace three-form, using \(\operatorname{Tr}(C(a)C(b))=-2a\cdot b\), yields

\[
[\operatorname{Tr}(G^{-1}dG)^3]_{123}
=6i\left(\sum_{\mathrm{cyc}}c_i\cdot v_{jk}-\det D_b\right).
\]

Hence at this point,

\[
\boxed{
\rho(G)=\frac12\left(\det D_b-
\sum_{\mathrm{cyc}}c_i\cdot v_{jk}\right).
}
\tag{4}
\]

The second term is linear in the imaginary-sector Hessian and quadratic in derivatives of the real matrix. Its sign is not fixed by conformal balance.

For a concrete compatible local choice, take

\[
(B_1)_{23}=(B_1)_{32}=a,\qquad
(B_2)_{13}=(B_2)_{31}=a,\qquad
(B_3)_{12}=(B_3)_{21}=a,
\]

with all other entries zero, and set \(D_b=tI\), \(t>0\). The affine matrix \(S(x)=I+\sum_i x_iB_i\) is divergence free exactly. With \(\phi=t|x|^2/2\), the matrix \(H=S+iC(\nabla\phi)\) is positive on a sufficiently small neighborhood of the origin and is conformally balanced. The origin is a strict minimum of \(\phi\). Equation (3) at that point is

\[
3t+\frac{\alpha'}2\bigl(t^3-3ta^2\bigr)=0.
\]

Choosing \(a^2=(t^2+6/\alpha')/3\) satisfies this necessary scalar equation despite the positive Hessian at the minimum.

This local example is not claimed to satisfy the full anomaly equation, or to extend periodically. It shows exactly where a proposed scalar minimum argument for variable \(S\) fails. The additional anomaly components would have to eliminate this mixed coupling before that argument could prove general torus rigidity.

## Consequence for the search

The all-coupling theorem for constant real part in [the skew-sector calculation](skew-sector.md) remains valid. Formula (4) identifies a mechanism absent from that theorem and from a pure imaginary-only trial: derivatives of the real balanced coefficients can interact with the imaginary Hessian with the opposite sign.

The full complex-Hermitian search must retain those mixed coefficients and all form components. The optimizer returning to the real-symmetric subspace is evidence about that numerical basin, not a proof that equation (3) forces the imaginary sector to vanish.
