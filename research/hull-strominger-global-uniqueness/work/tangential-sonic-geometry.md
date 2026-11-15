# Principal geometry of the normalized nonlinear scalar equation

Date: 2026-11-15. The nonlinear reciprocal ansatz retains a small smooth perturbation of the flat principal matrix, and its full Hermitian type-change set remains a transverse radial graph for small positive parameter. It does not retain the tangency of the principal kernel to that graph. An exact third-jet example below disproves this tangency invariant without moving the principal matrix at the chosen point.

This is a new exploration derivation awaiting separate review. The kernel statement uses the fixed background Kähler metric to identify the principal Hermitian endomorphism with a real endomorphism. It is a structural statement, not a nonexistence theorem or an obstruction to every possible adapted-coordinate inverse. The distinct splitting between the full sonic set and the normal-block sonic set is addressed in [tangential-sonic-splitting.md](tangential-sonic-splitting.md).

## Exact scalar principal matrix

On flat \(\mathbb C^2\), let
\[
z_j=x_j+iy_j,\qquad
\kappa=i\sum_jdz_j\wedge d\bar z_j,
\qquad D=i\partial\bar\partial.
\]
Write \(\mathsf H f=(f_{j\bar k})\), with \(\partial_{z_j}=(\partial_{x_j}-i\partial_{y_j})/2\). The scalar equation
\[
Dv\wedge\kappa+2(D\log v)^2
=\sigma\,\frac{\kappa^2}{2}
\tag{1}
\]
is exactly
\[
\sigma=\operatorname{tr}(\mathsf H v)
+4\det(\mathsf H\log v).
\tag{2}
\]

Put \(v=w^{-1}\), \(W=\mathsf H w\), and \(p=\partial w\). Since the complex dimension is two, the rank-one determinant formula gives
\[
w^3\sigma
=w\bigl(4\det W-\operatorname{tr}W\bigr)
+2|p|^2-4p^*\operatorname{adj}(W)p.
\tag{3}
\]
Here \(\operatorname{adj}\) denotes the matrix adjugate; in dimension two it is a linear map on matrices.

For a variation \(\delta w=\psi\), the part of \(\delta\sigma\) containing second derivatives of \(\psi\) is
\[
\delta\sigma_{\mathrm{principal}}
=w^{-3}\operatorname{tr}\bigl(K_w\mathsf H\psi\bigr),
\tag{4}
\]
where
\[
\begin{aligned}
B_w&=4wW-4pp^*-wI
    =4w^2\mathsf H\log w-wI,\\
C_w&=4w\mathsf H\log w-I,\\
K_w&=\operatorname{adj}(B_w)=w\operatorname{adj}(C_w).
\end{aligned}
\tag{5}
\]
Equivalently, the Hermitian principal coefficient in (4) is \(w^{-2}\operatorname{adj}(C_w)\). The factor \(w\) in \(C_w\) is essential.

For a Hermitian matrix \(K=U+iV\), with \(U\) real symmetric and \(V\) real skew symmetric, define
\[
\mathfrak R(K)=
\begin{pmatrix}U&V\\-V&U\end{pmatrix}
\tag{6}
\]
in the order \((x_1,x_2,y_1,y_2)\). Then
\[
4\operatorname{tr}(K\mathsf H\psi)
=\mathfrak R(K):D^2_{x,y}\psi.
\tag{7}
\]
Thus an imaginary off-diagonal coefficient introduces real mixed normal–tangential second derivatives. Its omission would change the characteristic geometry.

For the unperturbed reciprocal \(w=q=|x|^2+\varepsilon\),
\[
B_q=qI-4xx^\top,
\qquad
K_q=A_\varepsilon
=(\varepsilon-3|x|^2)I+4xx^\top.
\tag{8}
\]
This recovers the full flat linearization in [tangential-linear.md](tangential-linear.md).

## Smooth normalized symbol

Now set
\[
w=q e^u,\qquad u=q^2H,
\tag{9}
\]
where \(H\) is real and smooth in the real variables, with the prescribed tangential analyticity when needed. A variation \(\delta H=h\) has \(\delta w=wq^2h\). Hence the principal part of the variation of four times the scalar source is
\[
4\delta\sigma_{\mathrm{principal}}
=\mathfrak R(G_H):D^2_{x,y}h,
\qquad G_H=e^{-2u}K_w.
\tag{10}
\]
The matrix \(G_H\) has the exact expression
\[
\boxed{\quad
G_H=A_\varepsilon
+q(1-e^{-u})I+4q^2\operatorname{adj}(\mathsf H u).
\quad}
\tag{11}
\]
In particular, this normalized principal matrix is smooth even at \(q=0\); no division by \(q\) occurs in (11).

The Hessian in this formula is
\[
\mathsf H u
=q^2\mathsf H H
+H(qI+2xx^\top)
+2q\bigl(x(\bar\partial H)^\top+(\partial H)x^\top\bigr).
\tag{12}
\]
For \(\varepsilon\ge0\), \(|x|\le\sqrt q\). On a fixed real neighborhood where \(H\) and its indicated derivatives are bounded, (11)–(12) therefore imply
\[
\|G_H-A_\varepsilon\|
\le C\left(q^3|H|+q^{7/2}|\nabla H|+q^4|D^2H|\right),
\tag{13}
\]
provided \(q^2|H|\) is bounded. In the annulus \(|x|\asymp\sqrt\varepsilon\), a uniform \(C^3\) bound \(M\) gives
\[
G_H-A_\varepsilon=O(Mq^3),\qquad
\partial_x(G_H-A_\varepsilon)=O(Mq^{5/2}),
\qquad
\partial_y(G_H-A_\varepsilon)=O(Mq^3).
\tag{14}
\]
The constants may depend on a fixed bound for \(q^2|H|\). The corresponding dimensionless matrix satisfies
\[
C_w-C_q=O(Mq^2),\qquad
C_q=I-\frac{4xx^\top}{q}.
\tag{15}
\]

## Transverse full sonic graph

For every fixed \(\varepsilon>0\), \(G_H\), \(K_w\), and \(\operatorname{adj}(C_w)\) differ by positive scalar factors. Their Hermitian determinants therefore have the same zero set. Use
\[
F=\det C_w
\tag{16}
\]
as a defining function. The determinant of the real four-dimensional symbol is the square of the Hermitian determinant and is unsuitable as a transverse defining function.

At the unperturbed radius \(r_0=\sqrt{\varepsilon/3}\),
\[
F_0=\frac{\varepsilon-3r^2}{\varepsilon+r^2},\qquad
\partial_rF_0(r_0)=-\frac{3}{2r_0}.
\tag{17}
\]
On a fixed relative annulus about \(r_0\), estimates (14)–(15) give
\[
F-F_0=O(M\varepsilon^2),\qquad
\partial_r(F-F_0)=O(M\varepsilon^{3/2}).
\tag{18}
\]
Thus, when \(M\varepsilon^2\) is sufficiently small, the full sonic set is a unique smooth radial graph
\[
r=r_s(\theta,y,\varepsilon),\qquad
|r_s-r_0|\le CM\varepsilon^{5/2}.
\tag{19}
\]
This follows from strict radial monotonicity and the implicit function theorem, uniformly over compact tangential sets. The nonzero Hermitian eigenvalue of \(G_H\) remains comparable to \(q\); the other eigenvalue crosses zero transversely. The full real symbol has a two-dimensional kernel on the sonic graph.

Equation (19) proves persistence and transversality of the sonic set. It does not determine the orientation of its kernel or identify this full sonic set with the type-change set of a chosen normal-coordinate block.

## Exact failure of kernel tangency

Fix any \(r>0\), put \(\varepsilon=3r^2\), and consider
\[
p=(x_1,x_2,y_1,y_2)=(r,0,0,0),\qquad q(p)=4r^2.
\]
Choose the fixed analytic function
\[
H_\tau=\tau(x_1-r)^2\sin y_2,
\qquad
w=q\exp(q^2H_\tau).
\tag{20}
\]
For any chosen small \(r\), this is a smooth parameter-independent function \(H_\tau\); its size can be made arbitrarily small by reducing \(\tau\). At \(p\), all derivatives of \(H_\tau\) of order at most two vanish. Consequently, exactly for every \(\tau\),
\[
C_w(p)=\begin{pmatrix}0&0\\0&1\end{pmatrix},
\qquad
G_H(p)=\begin{pmatrix}q(p)&0\\0&0\end{pmatrix}.
\tag{21}
\]
Using the fixed flat background metric, the real principal kernel at \(p\) is therefore
\[
\ker\mathfrak R(G_H(p))
=\operatorname{span}\{\partial_{x_2},\partial_{y_2}\}.
\tag{22}
\]

The sonic hypersurface nevertheless tilts in the \(y_2\) direction. The only needed third derivative is
\[
\partial_{x_1}^2\partial_{y_2}H_\tau(p)=2\tau.
\]
Since \(\mathsf H u_{11}=(u_{x_1x_1}+u_{y_1y_1})/4\), this gives
\[
\partial_{y_2}(C_w)_{11}(p)=2\tau q(p)^3.
\]
Taking the derivative of the determinant at (21) yields the exact identities
\[
\boxed{\qquad
\partial_{y_2}F(p)=2\tau q(p)^3,\qquad
\partial_{x_1}F(p)=-\frac{3}{2r}.
\qquad}
\tag{23}
\]
The determinant-zero set is an actual smooth hypersurface through \(p\), but
\[
dF_p(\partial_{y_2})\ne0
\]
for \(\tau\ne0\). Thus the real kernel of the principal Hermitian endomorphism is not contained in the tangent space of the full sonic hypersurface.

This example concerns a structural property of the admissible ansatz, rather than a solution of a preassigned fixed-source nonlinear problem. It shows that an inverse theorem for a neighborhood of such ansatz functions cannot assume kernel tangency without an additional argument.

## Limit of the counterexample

The sonic hypersurface in (23) is still noncharacteristic as an initial hypersurface for the full second-order operator. Indeed, the real principal quadratic form of the normalized equation gives
\[
\mathfrak R(G_H(p))(dF_p,dF_p)
=q(p)\left(\frac{3}{2r}\right)^2=9>0.
\tag{24}
\]
The transverse kernel component does not make the conormal characteristic.

Moreover, the notion of a kernel tangent vector in (22) uses the fixed background metric. Under a coordinate change, the principal symbol is a quadratic form on covectors, while the metric also changes. A tilted scalar Tricomi surface can remain reducible to a useful form after flattening and completing the square. Accordingly, (23) disproves the proposed tangency invariant but does not prove failure of every adapted-coordinate normal form or every perturbed inverse.

What remains necessary is an argument controlling the transformed principal coefficients in the function class used for the iteration. The full sonic graph, the principal kernel, and the normal-block degeneracy must be tracked separately. The exact splitting example in [tangential-sonic-splitting.md](tangential-sonic-splitting.md) addresses the last distinction.
