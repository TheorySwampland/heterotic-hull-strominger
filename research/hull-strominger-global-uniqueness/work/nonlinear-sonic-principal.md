# Nonlinear principal symbol and sonic stability

Date: 2026-11-15. For the reciprocal ansatz \(w=q\exp(q^2H)\), the nonlinear scalar equation has a simple explicit Hermitian principal matrix. Its sonic hypersurface remains noncharacteristic under an appropriate weighted \(C^3\) bound on \(H\), and then admits a local Tricomi-type principal frame. Small \(C^2\) norm alone does not suffice: an analytic perturbation with a small two-jet norm can produce a characteristic sonic point. Even in the stable \(C^3\) regime, the frame need not preserve the mixed function class used by the existing inverse. These are principal-geometry statements; they do not supply the missing nonlinear tame inverse. This is an exploration derivation awaiting separate review.

## Principal matrix

Work on flat \(\mathbb C^2\), with \(z_j=x_j+i y_j\), \(D=i\partial\bar\partial\), and \(\kappa=i\sum_jdz_j\wedge d\bar z_j\). Let \(v=w^{-1}\), and write
\[
\mathscr S(w)\,\frac{\kappa^2}{2}
=Dv\wedge\kappa+2(D\log v)^2.
\tag{1}
\]
Set \(B=i\partial w\wedge\bar\partial w\). The reciprocal identities give
\[
Dv=-w^{-2}Dw+2w^{-3}B,
\qquad
\mathscr S(w)\,\frac{\kappa^2}{2}
=Dv\wedge(\kappa-2Dw).
\tag{2}
\]
For a variation \(\phi=\delta w\),
\[
\delta\left[\mathscr S(w)\frac{\kappa^2}{2}\right]
=D(-w^{-2}\phi)\wedge(\kappa-2Dw)
-2Dv\wedge D\phi.
\]
Its second-order part is
\[
D\phi\wedge w^{-2}
\left(4Dw-\kappa-4w^{-1}B\right)
=D\phi\wedge w^{-2}\left(4wD\log w-\kappa\right).
\tag{3}
\]
Consequently, with complex Hessians in the flat \(\kappa\)-frame, define
\[
\boxed{\qquad T_w=4w\,\operatorname{Hess}_{\mathbb C}(\log w)-I.\qquad}
\tag{4}
\]
The principal matrix of \(D\mathscr S_w\), acting on \(\delta w\), is
\[
w^{-2}\operatorname{cof}T_w.
\tag{5}
\]
Here \(\operatorname{cof}\) denotes the Hermitian adjugate, characterized by
\(\delta\det T=\operatorname{tr}((\operatorname{cof}T)\delta T)\).
For a real covector \(\xi=(\xi_x,\xi_y)\), put \(\alpha=\xi_x-i\xi_y\). Up to the conventional Fourier sign, the principal quadratic form is
\[
\mathfrak p_w(\xi)=
\frac1{4w^2}\alpha^*(\operatorname{cof}T_w)\alpha.
\tag{6}
\]
Each Hermitian eigenvalue is therefore repeated twice in the real principal form.

Now take
\[
q=\varepsilon+|x|^2,\qquad
w=q e^\varphi,\qquad \varphi=q^2H.
\]
Since \(\operatorname{Hess}_{\mathbb C}q=I/2\) and \(\partial q=(x_1,x_2)\),
\[
\boxed{\quad
T_w=e^\varphi\left[
2I-\frac{4xx^T}{q}+4q\operatorname{Hess}_{\mathbb C}\varphi
\right]-I.
\quad}
\tag{7}
\]
For variations in \(H\), \(\delta w=wq^2\delta H\). Thus the corresponding Hermitian principal matrix, with the normalization matching the four-times source operator, is
\[
K_w=\frac{q^2}{w}\operatorname{cof}T_w.
\tag{8}
\]
At \(H=0\),
\[
T_0=I-\frac{4xx^T}{q},\qquad
K_0=(\varepsilon-3|x|^2)I+4xx^T.
\tag{9}
\]
This recovers the full linearized matrix in [tangential linearization](tangential-linear.md).

## The correct noncharacteristic condition

Near the base sonic cylinder, one eigenvalue of \(T_w\) is close to one. A defining function for the sonic hypersurface is therefore
\[
s=\det T_w.
\tag{10}
\]
Use this Hermitian determinant, rather than the determinant of the real principal matrix, which vanishes quadratically because of the double eigenvalues.

Let \(S\) denote the real principal tensor associated to \(\operatorname{cof}T_w\), with its irrelevant positive scalar removed. The coordinate-invariant condition needed for a noncharacteristic moving sonic boundary is
\[
\boxed{\qquad S(ds,ds)>0\quad\text{on }s=0.\qquad}
\tag{11}
\]
At \(H=0\), the real null plane is spanned by the normal angular and tangential angular directions; the range is spanned by the normal radial and tangential radial directions. The sonic normal is radial, so (11) holds.

The cotangent radical of a contravariant principal tensor is intrinsic. Raising it with the background Kähler metric gives a geometric real null plane, whose tangency to a hypersurface is also geometric once that metric is fixed. However, tangency of this particular metric-raised plane is stronger than (11), and its failure does not prevent the following nonorthogonal principal frame construction.

Assume (11). The vector field
\[
V=\frac{S^\sharp ds}{S(ds,ds)}
\]
satisfies \(Vs=1\). Flowing coordinates on one level surface along \(V\) gives local coordinates \((s,z)\) with no normal cross terms in the principal tensor: \(S(ds,dz_j)=0\). The tangential block has rank one and is positive semidefinite at \(s=0\). Split off its positive line and take the remaining two-dimensional Schur complement. That complement vanishes at \(s=0\), so it is \(sG\) for a smooth symmetric matrix \(G\). It is nondegenerate at zero: the determinant of the full real principal tensor vanishes exactly to order two, because \(\det T_w=s\). Its sign on the elliptic side shows that \(G\) is positive definite after choosing the orientation \(s>0\) there.

After a smooth tangential frame change, the principal part has the local form
\[
a\,\partial_s^2+b\,Y^2+s(Z_1^2+Z_2^2),
\qquad a,b>0,
\tag{12}
\]
where \(Y,Z_1,Z_2\) are tangent to the level surfaces. This is a principal frame normal form. The fields need not commute, need not be coordinate derivatives, and are not asserted to preserve the original normal/tangential analytic classes.

## Weighted stability and the derivative threshold

On a scaled annulus \(|x|\asymp\sqrt\varepsilon\), use local scaled spatial variables \((X,Y)=(x,y)/\sqrt\varepsilon\). From (7),
\[
\begin{aligned}
\|T_w-T_0\|_{C^1_{\mathrm{scaled}}}
\leq C\bigl(&\varepsilon^2\|H\|+
\varepsilon^{5/2}\|DH\|+
\varepsilon^3\|D^2H\|\\
&+\varepsilon^{7/2}\|D^3H\|\bigr),
\end{aligned}
\tag{13}
\]
provided the same quantity is sufficiently small. All norms on the right are physical spatial norms on a fixed surrounding tube. This estimate follows by differentiating \(q^2H\): each derivative falling on \(q\) costs the corresponding power of \(\sqrt\varepsilon\), and a scaled derivative adds a factor \(\sqrt\varepsilon\).

The base scaled determinant is
\[
s_0(X)=\frac{1-3|X|^2}{1+|X|^2},
\]
whose radial derivative is nonzero at \(|X|=1/\sqrt3\). Smallness in (13), the implicit function theorem, and continuity of the normal quadratic form therefore preserve a smooth sonic graph and (11). For a family uniformly bounded in physical \(C^3\), the graph satisfies
\[
r=\sqrt{\varepsilon/3}
+O\!\left(\varepsilon^{5/2}\|H\|_{C^3}\right).
\tag{14}
\]
The interior remains elliptic, and the exterior real signature is \((2,2)\). This is a uniform small-core geometric statement for bounded \(C^3\) families as \(\varepsilon\downarrow0\).

There is no analogous stability theorem based only on small \(C^2\) norm of \(H\). Fix \(\varepsilon>0\), let
\[
r_0=\sqrt{\varepsilon/3},\qquad q_0=4r_0^2,
\qquad p=(x_1,x_2)=(r_0,0),
\]
and take \(H\) independent of \(y\), with its two-jet zero at \(p\). Then \(T_w(p)=\operatorname{diag}(0,1)\), while
\[
s_{x_1}(p)=-\frac3{2r_0}+q_0^3H_{111}(p),
\qquad
s_{x_2}(p)=q_0^3H_{112}(p).
\tag{15}
\]
Prescribe
\[
H_{111}(p)=\frac3{2r_0q_0^3},\qquad
H_{112}(p)=q_0^{-3}.
\tag{16}
\]
Then \(ds(p)=dx_2\), so the sonic hypersurface is smooth at \(p\), but
\[
S(ds,ds)(p)=0.
\]
It is a genuinely characteristic sonic point. These jets are realized by the entire real-analytic function
\[
H_\delta(x)=
\left(\frac{A\xi_1^3}{6}+\frac{B\xi_1^2\xi_2}{2}\right)
e^{-(\xi_1^2+\xi_2^2)/\delta^2},
\qquad \xi=x-p,
\tag{17}
\]
where \(A,B\) are the values in (16). On a fixed real neighborhood,
\(\|H_\delta\|_{C^2}\leq C(|A|+|B|)\delta\to0\), while the required third jets remain unchanged. Thus control of the principal coefficients in \(C^0\) is insufficient; sonic noncharacteristicness needs their first derivatives, hence the weighted third derivatives of \(H\).

## A smooth geometric frame does not preserve the existing inverse class

The mismatch and the coordinate-class restriction in this section are developed further in [tangential sonic splitting](tangential-sonic-splitting.md), including an explicit smooth-Cauchy countermodel. The related frame issue is recorded in [tangential kernel rotation](tangential-kernel-rotation.md).

There is a second distinction even when (13) holds. Write the Hermitian matrix in (8) as \(K=U+iV\), where \(U\) is real symmetric and \(V\) is real skew. In complex dimension two,
\[
\det U=\det K+(\operatorname{Im}K_{12})^2.
\tag{18}
\]
At a full sonic point with positive trace and nonzero imaginary off-diagonal entry, the full real principal tensor has rank two, but the normal \(x\)-covector block \(U\) is positive definite. Thus the endpoint of the full elliptic region need not coincide with the beginning of a hyperbolic radial evolution in the original normal variables.

The structured ansatz itself permits this mismatch. For
\[
H=\tau\sin y_2,
\]
on the slice \(y_2=0\), one has exactly
\[
\operatorname{Re}K=(\varepsilon-3|x|^2)I+4xx^T,
\qquad
\operatorname{Im}K_{12}=-4\tau q^3x_1.
\tag{19}
\]
At \(x=(r,0)\), the full sonic equation is therefore
\[
\varepsilon-3r^2=16\tau^2q^5r^2>0
\tag{20}
\]
when \(\tau r\ne0\). The normal block is still positive definite there, and remains so until \(r=\sqrt{\varepsilon/3}\). This occurs for arbitrarily small \(\tau\), within the weighted stable regime. It is compatible with the general noncharacteristic frame construction (12).

For the mixed class consisting of functions smooth in \(x\) and analytic in \(y\), a coordinate change preserving the class for every function must have its new normal coordinates independent of the old tangential variables. Otherwise, composing a smooth nonanalytic normal function with a normal coordinate that varies nontrivially in a tangential direction produces a nonanalytic tangential function. Such class-preserving changes transform the normal principal block by congruence and cannot remove its positive definiteness in (20). The more general flow used to obtain (12) need not obey this restriction.

Consequently small structured \(H\) preserves a noncharacteristic sonic hypersurface in the weighted \(C^3\) regime, but does not automatically preserve the elliptic-core/radial-hyperbolic decomposition in the original partial analytic class. General tangential dependence also couples Fourier modes. A nonlinear iteration would need a variable-coefficient inverse compatible with these facts, with controlled derivative and analytic-radius losses; neither the frame normal form nor the constant-background inverse establishes such an estimate.
