# Rigidity of the skew balanced sector

Every positive solution in the torus ansatz with coefficients depending only on the real coordinates, whose balanced coefficient matrix has constant real part, is a constant metric for every positive coupling. Thus the missing imaginary skew polarization does not produce a seed by itself; a nonflat seed in the enlarged search would need a varying real part as well. This is an exploration derivation awaiting separate review, not a resolution of the unrestricted proposition.

## Convention and family

Use periodic real coordinates \(z_j=x_j+iy_j\) on a product complex three torus. All coefficients below depend only on \(x\). Write

\[
\omega=i\sum_{j,k}G_{j\bar k}\,dz_j\wedge d\bar z_k,
\qquad
H=\sqrt{\det G}\,G^{-1}.
\]

The matrix \(H\) is the coefficient matrix of one half of the flat Hodge dual of \(\|\Omega\|_\omega\omega^2\), after fixing an irrelevant positive constant in \(\Omega\). Conformal balance is equivalent to the complex divergence equation for \(H\). For real-coordinate-dependent Hermitian matrices, its real and imaginary parts are independent divergence equations.

Let \(C(b)\) denote the usual real cross-product matrix, so

\[
C(b)v=b\times v,
\qquad C(b)_{jk}=-\epsilon_{jk\ell}b_\ell.
\]

First take

\[
H=I+iC(b),\qquad b:T_x^3\longrightarrow\mathbb R^3.
\]

Its eigenvalues are \(1,1+|b|,1-|b|\). Thus positivity is exactly \(|b|<1\). The cofactor identity gives

\[
d:=1-|b|^2,
\qquad
G=\operatorname{adj}H=I-bb^t-iC(b),
\qquad
G^{-1}=d^{-1}(I+iC(b)).
\tag{1}
\]

Balance becomes \(\operatorname{curl}b=0\). Hence

\[
b=b_0+\nabla\phi
\tag{2}
\]

for a constant vector \(b_0\) and a smooth periodic real function \(\phi\). No zero-mean condition on \(b\) is needed. The torus bundle reduction in [explicit branch](explicit-branch.md) gives the trivial normalized line bundle, so the gauge curvature vanishes.

## Physical tangent connection and its vertical Chern–Simons form

The placement of the complex indices matters here. For the displayed convention \(G_{j\bar k}\), the Chern connection matrix acting on column vectors in the holomorphic tangent frame is

\[
A=(\partial G\,G^{-1})^t.
\tag{3}
\]

Indeed \(\partial G_{j\bar k}=A^p{}_jG_{p\bar k}\). Its curvature is \(R=dA+A\wedge A=\bar\partial A\). The alternative matrix \(G^{-1}\partial G\) agrees with (3) when \(G\) is real symmetric but not for a general complex Hermitian \(G\); silently retaining it would reverse the cubic trace used below.

In this global frame define

\[
\operatorname{CS}(A)
=\operatorname{Tr}\left(A\wedge dA+\frac23A\wedge A\wedge A\right),
\qquad
d\operatorname{CS}(A)=\operatorname{Tr}R^2.
\tag{4}
\]

Let \(G_a=\partial_{x_a}G\) and \(M_a=(G_aG^{-1})^t\). On the imaginary fiber,

\[
A\big|_{T_y^3}=\frac i2\sum_a M_a\,dy_a,
\qquad dA\big|_{T_y^3}=0,
\]

because the coefficients are independent of \(y\). Therefore

\[
\operatorname{CS}(A)\big|_{T_y^3}
=-\frac i4\operatorname{Tr}\bigl(M_1[M_2,M_3]\bigr)
\,dy_1\wedge dy_2\wedge dy_3.
\tag{5}
\]

To evaluate the target-space density, put \(L_a=G^{-1}\partial_{b_a}G\). Rotation covariance permits evaluation at \(b=(0,0,t)\), where \(d=1-t^2\). Direct matrix multiplication gives

\[
L_1=
\begin{pmatrix}
0&0&0\\0&0&i\\-t/d&-i/d&0
\end{pmatrix},
\quad
L_2=
\begin{pmatrix}
0&0&-i\\0&0&0\\i/d&-t/d&0
\end{pmatrix},
\]

\[
L_3=\frac1d
\begin{pmatrix}
-t&i&0\\-i&-t&0\\0&0&-2t
\end{pmatrix}.
\]

Consequently

\[
\operatorname{Tr}\bigl(L_1[L_2,L_3]\bigr)
=-2i\frac{1+t^2}{(1-t^2)^2}.
\]

The density is rotation invariant, so define

\[
K(b)=\frac{1+|b|^2}{(1-|b|^2)^2}>0.
\tag{6}
\]

Transposing three matrices reverses their alternating trace. Similarity by \(G\) leaves it unchanged. Thus, for the connection (3),

\[
\operatorname{Tr}\bigl(M_1[M_2,M_3]\bigr)
=2iK(b)\det(D_xb).
\]

Here the determinant appears because the alternating trilinear target expression is pulled back by \(x\mapsto b(x)\). Inserting this in (5) gives

\[
\boxed{
\operatorname{CS}(A)\big|_{T_y^3}
=\frac12K(b)\det(D^2\phi)\,dy_1\wedge dy_2\wedge dy_3.
}
\tag{7}
\]

## A necessary scalar equation from the full anomaly

Use \(d^c=\frac i2(\bar\partial-\partial)\), so \(dd^c=i\partial\bar\partial\). Formula (1) gives the purely vertical part of \(\omega\):

\[
\omega\big|_{T_y^3}
=-2\left(b_1dy_2\wedge dy_3+b_2dy_3\wedge dy_1+b_3dy_1\wedge dy_2\right).
\]

Since \(d^c\) differentiates an \(x\)-dependent coefficient as \(\frac12\sum_a(\partial_{x_a})dy_a\),

\[
d^c\omega\big|_{T_y^3}
=-\operatorname{div}b\,dy_1\wedge dy_2\wedge dy_3
=-\Delta\phi\,dy_1\wedge dy_2\wedge dy_3.
\tag{8}
\]

The full anomaly equation, together with (4), says that \(d^c\omega-\alpha'\operatorname{CS}(A)\) is closed. Integrating that three-form over the imaginary torus gives a function on the connected real torus whose differential vanishes. Equations (7) and (8) therefore imply

\[
\Delta\phi+\frac{\alpha'}2K(b_0+\nabla\phi)\det(D^2\phi)=c
\tag{9}
\]

for a real constant \(c\). Only a necessary component of the full form equation is being used. A scalar solution would not automatically solve the other anomaly components, but an obstruction to (9) excludes a solution of the full system.

The constant is zero. The first term has zero integral by periodicity. For the second, the three-form

\[
K(b)\,db_1\wedge db_2\wedge db_3
\]

is exact on the unit ball, which contains the image of \(b\). For example, a primitive is

\[
\left(\int_0^{b_1}K(t,b_2,b_3)\,dt\right)db_2\wedge db_3.
\]

Its pullback has coefficient \(K(b)\det(D_xb)=K(b)\det(D^2\phi)\). Its integral over the real torus vanishes by Stokes' theorem. Thus (9) becomes

\[
\boxed{
\Delta\phi+\frac{\alpha'}2K(b_0+\nabla\phi)\det(D^2\phi)=0.
}
\tag{10}
\]

## Global rigidity

At a global minimum of \(\phi\), its real Hessian \(S=D^2\phi\) is positive semidefinite. Since \(\alpha'>0\) and \(K>0\), both terms in (10) are nonnegative. Their sum can vanish only if \(\operatorname{Tr}S=0\), hence \(S=0\).

For a smooth given solution, use \(\det S=\frac13\operatorname{cof}(S):S\) to write (10) as the linear equation with frozen coefficients

\[
\left(I+\frac{\alpha'}6K(b)\operatorname{cof}(D^2\phi)\right):D^2\phi=0.
\]

At each minimum point its coefficient matrix is \(I\), so it is uniformly positive on a small neighborhood. The strong minimum principle makes \(\phi\) constant on that neighborhood. The global minimum set is therefore nonempty, closed, and open. Connectedness gives \(\phi\) constant everywhere.

It follows that \(b=b_0\), and both \(H\) and \(G\) are constant. The fixed corrected Aeppli class then selects the flat reference. No global ellipticity, curvature bound, or small-coupling assumption entered this argument.

## Constant positive real part

The conclusion extends to

\[
H=Q+iC(b),
\qquad Q\text{ a constant real symmetric positive matrix},
\]

with \(H>0\) and conformal balance. A real linear holomorphic coordinate change \(z'=Az\), \(\det A>0\), transforms the balanced coefficient by

\[
H'=(\det A)^{-1}AHA^t.
\]

Choose \(A=\sqrt{\det Q}\,Q^{-1/2}\). Then \(\det A=\det Q\) and the real part of \(H'\) is \(I\). The cross-product identity

\[
AC(b)A^t=(\det A)C(A^{-t}b)
\]

shows that \(b'=A^{-t}b\). Since \(x'=Ax\), the gradient decomposition is preserved:

\[
b'=A^{-t}b_0+\nabla_{x'}\phi.
\]

The periods become a different real lattice; the preceding proof uses only periodicity and connectedness, so it applies unchanged. Thus every positive solution with constant real part of its balanced matrix is constant for every \(\alpha'>0\).

## Remaining complex sector

The theorem excludes the pure imaginary extension and every constant real background supporting it. It does not exclude a complex Hermitian balanced matrix with simultaneously varying real and imaginary parts. Such mixed variation is the remaining enlarged numerical search space.

The general projected scalar equation, its mixed Chern–Simons term, and a local obstruction to extending this minimum argument are derived in [mixed torus](mixed-torus.md). In particular, the variable real part contributes a term with no established sign; it cannot be omitted from the constant-real-part proof.
