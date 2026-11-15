# Nonlinear principal geometry and the inverse boundary

Date: 2026-11-15. The reciprocal ansatz preserves a smooth noncharacteristic sonic hypersurface under the appropriate coefficient control. It does not preserve the common inner/outer interface used by the current right inverse in the smooth-normal, analytic-tangential function class. Tangential dependence creates imaginary Hermitian coefficients, separating the full sonic surface from the normal hyperbolic region. This separation occurs for an explicit arbitrarily small admissible perturbation and cannot be removed by coordinate changes preserving that function class for arbitrary functions.

An additional divergence-free complex-Hessian-cofactor model shows that a simple sonic surface and a smooth principal frame do not by themselves give finite-Sobolev Cauchy propagation in the fixed regularity splitting. These are rigorous obstructions to automatic stability of the existing inverse construction. They are not nonexistence results for every nonlinear fixed-source tube or every possible right inverse.

The new derivations await separate review. Detailed proofs are in [nonlinear-sonic-principal.md](nonlinear-sonic-principal.md), [tangential-sonic-geometry.md](tangential-sonic-geometry.md), and [tangential-sonic-splitting.md](tangential-sonic-splitting.md). No coefficient-perturbed tame inverse is claimed in this batch.

## Exact principal matrix

On flat complex dimension two, put
\[
q=\varepsilon+|x|^2,\qquad
u=q^2H,\qquad w=qe^u,\qquad v=w^{-1}.
\]
With \(\kappa=i\sum dz_j\wedge d\bar z_j\), the scalar equation is
\[
Dv\wedge\kappa+2(D\log v)^2
=\sigma\,\frac{\kappa^2}{2}.
\]
Write \(\operatorname{Hess}_{\mathbb C}\) for the matrix \((\partial_{z_j}\partial_{\bar z_k})\). For a variation of \(w\), its principal matrix is
\[
w^{-2}\operatorname{adj}C_w,
\qquad
C_w=4w\operatorname{Hess}_{\mathbb C}\log w-I.
\tag{1}
\]
For the actual variation \(\delta H=h\), the principal part of four times the source variation is the realification of
\[
\boxed{\quad
G_H
=A_\varepsilon+q(1-e^{-u})I
+4q^2\operatorname{adj}(\operatorname{Hess}_{\mathbb C}u),
\qquad
A_\varepsilon=(\varepsilon-3|x|^2)I+4xx^\top.
\quad}
\tag{2}
\]
The adjugate is linear for two-by-two matrices, which makes (2) exact. In particular, its apparent singularities have canceled. The alternative matrix
\(K=w\operatorname{adj}C_w=e^{2u}G_H\) has the same signature, kernel, and sonic set.

For real \(H\), the imaginary off-diagonal entry has the exact formula
\[
\operatorname{Im}(G_H)_{12}
=-4q^3(x_1H_{y_2}-x_2H_{y_1})
-q^4(H_{x_1y_2}-H_{x_2y_1}).
\tag{3}
\]
Thus tangential dependence affects the principal normal/tangential splitting, not only lower-order terms or the source.

## Geometric stability that does hold

On a fixed scaled annulus \(x=\sqrt\varepsilon X\) around \(|X|=1/\sqrt3\), a uniform bound on the real \(C^3\) norm of \(H\) gives
\[
G_H-A_\varepsilon=O_M(\varepsilon^3),
\qquad
\varepsilon^{-1}G_H-A_1=O_M(\varepsilon^2)
\]
with the needed first scaled-coordinate derivatives. The radial zero of \(\det C_w\) therefore remains simple. The actual sonic hypersurface is a graph
\[
r_s(\theta,y,\varepsilon)
=\sqrt{\varepsilon/3}+O_M(\varepsilon^{5/2}),
\tag{4}
\]
and its conormal remains positive for the principal quadratic form. This is the relevant noncharacteristic condition. Tangency of a null vector defined using the fixed background metric is not necessary for it.

A smooth nonorthogonal principal frame can consequently be chosen locally with two uniformly positive directions and two directions carrying the common sonic factor. Schematically its principal symbol has the form
\[
aV_0^2+bV_1^2+s\,(Z_1^2+Z_2^2),\qquad a,b>0,
\tag{5}
\]
after fixing the sign of a sonic defining function \(s\). This is a frame statement, not an assertion that the frame is induced by coordinates preserving the original normal/tangential regularity class.

Control of one coefficient derivative is material. Arbitrarily small \(C^2\) perturbations of \(H\) can have large third derivatives and make the sonic hypersurface characteristic. An explicit analytic cubic multiplied by a narrow Gaussian realizes this in [nonlinear-sonic-principal.md](nonlinear-sonic-principal.md). Uniform smooth families with the stated scaled \(C^1\) coefficient control avoid that particular failure.

## Actual splitting within the reciprocal ansatz

For a Hermitian matrix \(G=U+iV\), \(U=\operatorname{Re}G\), let \(v=\operatorname{Im}G_{12}\). Then
\[
\boxed{\qquad \det U=\det G+v^2.\qquad}
\tag{6}
\]
The restriction of the real principal symbol to normal covectors is exactly \(U\). At a full sonic point where \(G\) is positive semidefinite of complex rank one, \(v\ne0\) makes \(U\) strictly positive. Hence the normal equation is still elliptic there and on a collar across the full sonic surface.

Take the fixed periodic perturbation
\[
H=\tau\sin y_2.
\]
On \(y_2=0\) and \(x=(r,0)\), equation (2) becomes exactly
\[
G_H=
\begin{pmatrix}
q&-4i\tau q^3r\\
4i\tau q^3r&\varepsilon-3r^2
\end{pmatrix}.
\tag{7}
\]
The full sonic radius is the unique positive solution of
\[
\varepsilon-3r_s^2
=16\tau^2(\varepsilon+r_s^2)^5r_s^2,
\tag{8}
\]
whereas the normal block becomes singular only at
\(r_b=\sqrt{\varepsilon/3}>r_s\). Between these radii, the full matrix is indefinite but the normal block is positive definite. The gap is
\[
r_b-r_s\asymp\tau^2\varepsilon^{11/2}
\]
for fixed small nonzero \(\tau\). Any nonzero gap matters for arbitrary high normal frequency; its small size does not imply a finite-Sobolev propagation estimate.

This effect is generic when the limiting core depends on \(y\). If \(H_0(y)=H(0,y,0)\), then on bounded scaled normal sets equation (3) gives
\[
\operatorname{Im}(G_H)_{12}
=-4\varepsilon^{7/2}Q^3
\bigl(X_1\partial_{y_2}H_0-X_2\partial_{y_1}H_0\bigr)
+O(\varepsilon^4),\qquad Q=1+|X|^2.
\tag{9}
\]
If \(\nabla_yH_0\ne0\), the leading coefficient is nonzero in all but the two aligned normal directions. Along the corresponding full sonic points, (6) forces strict normal ellipticity for small positive parameter.

For a prescribed smooth source, this core value is not freely adjustable. The reciprocal is \(w=q+q^3h\), with \(h=H+O(q^2)\). The pole-cancellation identity in [analytic Lagrangian concentration](analytic-lagrangian.md), applied to the flat \(Dq=\kappa/2\), gives at \(x=0,\varepsilon=0\)
\[
\boxed{\qquad \sigma(0,y,0)=3H_0(y).\qquad}
\tag{9a}
\]
Indeed all terms containing \(q\) or \(dq\) vanish there, leaving \(6h(\kappa/2)^2=(3h)\kappa^2/2\). This is a limiting source identity; the inverse metric variable \(v\) itself is singular at that parameter.

Consequently, for any normalized smooth reciprocal family solving a prescribed source whose restriction to the flat core varies tangentially, the leading imaginary coefficient in (9) is forced at points where that restriction has nonzero gradient. It cannot be removed by changing higher reciprocal jets while retaining the same source. This strengthens the ansatz example to a necessary feature of that class of flat-model solutions; transferring the detailed sonic calculation to a curved K3 background remains separate work.

## Why the current coordinate repair fails

The present base inverse acts on functions smooth in \(x\) and analytic in \(y\). A coordinate change preserving this class for every function in it must have normal component \(X=\Phi(x)\) independent of \(y\). Otherwise, compose a changing normal component with the smooth nonanalytic flat function
\[
g(s)=0\ (s\le0),\qquad g(s)=e^{-1/s^2}\ (s>0).
\]
Its pullback becomes nonanalytic along a tangential curve. This gives a direct local proof of the restriction.

For such class-preserving coordinates, the new normal covectors span the old normal cotangent space, and the normal principal block changes by congruence. Its strict positivity at the full sonic surface is therefore invariant. No class-preserving change can turn the interface in (7) into the common degenerate-normal interface required by the existing coercive-core and normal-hyperbolic-exterior construction.

A general smooth frame or a coordinate change mixing normal and tangential variables can align the degenerate directions. It changes the regularity question: arbitrary normal-smooth data need not remain tangentially analytic. A small mixing coefficient does not repair this issue for the whole function class. Additional normal analyticity, or a new variable-direction regularity scale with quantitative estimates, would be required.

## Cofactor structure does not give the missing estimate

There is an explicit countermodel with the relevant algebraic structure. In coordinates \(z_1=t+iy_1\), \(z_2=s+iy_2\), set
\[
G_\delta(t)=
\begin{pmatrix}1&i\delta\\-i\delta&\delta^2-t\end{pmatrix}.
\tag{10}
\]
It is the adjugate of the complex Hessian of
\[
2\delta^2t^2-\frac23t^3+2s^2-4\delta t y_2.
\]
Its realification is divergence free, \(\det G_\delta=-t\) is simple, and it is arbitrarily close in every fixed smooth norm to the unperturbed matrix. Its principal operator even has the smooth frame expression
\[
(\partial_t+\delta\partial_{y_2})^2
+(\partial_{y_1}-\delta\partial_s)^2
-t(\partial_s^2+\partial_{y_2}^2).
\]
Nevertheless, on the zero tangential Fourier mode, periodic normal Cauchy data at \(t=0\) with zero displacement and velocity coefficients \(e^{-\sqrt n}\) satisfy
\[
u_n''=n^2(\delta^2-t)u_n,
\qquad
u_n(t)\ge e^{-\sqrt n}
\frac{\sinh(n\delta t/\sqrt2)}{n\delta/\sqrt2}
\quad (0<t\le\delta^2/2).
\tag{11}
\]
The coefficients do not define a distribution at positive time. Thus smooth-normal, analytic-tangential Cauchy propagation fails despite cofactor divergence freedom, a simple full sonic determinant, and a sonic principal frame. Periodicity and tangential mode preservation are explicit hypotheses of this countermodel.

The countermodel establishes failure of that structural implication. The admissible example (7) establishes that the underlying interface mismatch really occurs in the nonlinear reciprocal ansatz. They do not together constitute a nonexistence theorem for every boundary selection or every nonlinear solution. Relative form inequalities also need separate control; [tangential-kernel-rotation.md](tangential-kernel-rotation.md) shows why cofactor identities alone do not supply them.

## Remaining nonlinear requirement

The nonlinear ansatz preserves the full sonic geometry but does not preserve the regularity splitting required by the current right inverse. Consequently the base right-inverse estimates cannot be promoted to a nonlinear tame inverse by smallness, sonic flattening, or cofactor identities alone.

An actual continuation now needs a construction that handles the intervening normal elliptic region with a justified regularity class, or an adapted function space whose coordinate changes and analytic losses are controlled. It must also supply the earlier missing uniform parameter estimates and coefficient-dependent right inverses. None of these has been proved here. This batch identifies a concrete structural obstacle to the proposed perturbative step rather than asserting a Nash–Moser conclusion.
