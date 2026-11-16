# Contact characteristic obstruction

Date: 2026-11-15. The flat scalar equation has a closed two-form on its first-jet space whose characteristic flow reduces to a linear ordinary differential equation along straight lines, retaining the full prescribed source. That flow nevertheless fails to preserve the contact condition, even after an arbitrary nonzero scalar reparametrization. It therefore does not generate a family of solution graphs. This is a restriction on this particular proposed transformation, not on all contact transformations or compact analytic-source solutions. The calculation awaits separate review.

## Closed form

Consider

\[
\Delta v+\det D^2\log v=4\sigma(x,y),\qquad v=e^u>0,
\tag{1}
\]

on the flat real two-torus. On its first-jet space use coordinates
\((x,y,u,p,q)\), with contact form

\[
\vartheta=du-p\,dx-q\,dy.
\]

A jet graph has \(p=u_x,\ q=u_y\) and annihilates \(\vartheta\). Define

\[
\boxed{\quad
\Omega_\sigma
=dp\wedge dq+d(vp)\wedge dy
+dx\wedge d(vq)-4\sigma(x,y)\,dx\wedge dy.
\quad}
\tag{2}
\]

This form is closed. The first three terms are closed directly, while
\(d\sigma\wedge dx\wedge dy=0\) because the source depends only on the base variables. Pullback to the jet graph gives

\[
(j^1u)^*\Omega_\sigma
=\bigl(\det D^2u+\Delta e^u-4\sigma\bigr)\,dx\wedge dy.
\tag{3}
\]

Thus a solution graph simultaneously annihilates the contact form and (2). Preserving only (2) is insufficient.

## Characteristic flow

Direct contraction gives \(\iota_Z\Omega_\sigma=0\) for

\[
\boxed{\quad
Z=vp\,\partial_x+vq\,\partial_y
+(v^2+4\sigma)\partial_u
-v^2p\,\partial_p-v^2q\,\partial_q.
\quad}
\tag{4}
\]

Put

\[
D=\vartheta(Z)=v^2+4\sigma-v(p^2+q^2).
\tag{5}
\]

On an open region with \(D\ne0\), the form has rank four and (4) spans its kernel. Cartan's formula gives
\(\mathcal L_{fZ}\Omega_\sigma=0\) for every smooth scalar \(f\), since the form is closed and \(\iota_{fZ}\Omega_\sigma=0\).

The flow itself has a simple reduction where
\(\rho=(p^2+q^2)^{1/2}>0\). Both slope components satisfy the same scalar evolution, so

\[
n=(p,q)/\rho
\]

is constant along each characteristic. Its base projection is a straight line. Parametrize that projection by arclength \(s\), so that \(ds/d\tau=v\rho\) for the flow parameter \(\tau\). Then

\[
\frac{d\rho}{ds}=-v,\qquad
\frac{dv}{ds}=\frac{v^2+4\sigma(x_0+sn)}{\rho}.
\]

Consequently,

\[
\boxed{\quad
\frac{d^2}{ds^2}(\rho^2)
=-8\sigma(x_0+sn).
\quad}
\tag{6}
\]

No source Jacobian or spatial dependence has been dropped. Equation (6) describes the characteristic flow on jet space; reconstructing solution graphs still requires preservation of \(\vartheta\).

## Contact obstruction

A vector field \(Y\) is contact only if
\(\mathcal L_Y\vartheta=\lambda\vartheta\) for some scalar \(\lambda\). For (4),

\[
\begin{aligned}
\mathcal L_Z\vartheta={}&
(2v^2-v\rho^2)\,du
+(4\sigma_x+v^2p)\,dx
+(4\sigma_y+v^2q)\,dy\\
&-vp\,dp-vq\,dq.
\end{aligned}
\tag{7}
\]

The rescaled vector field satisfies

\[
\mathcal L_{fZ}\vartheta
=f\mathcal L_Z\vartheta+D\,df.
\tag{8}
\]

Suppose \(f\) is nonzero on an open jet region with \(D\ne0\), and (8) is a multiple of \(\vartheta\). The \(dp,dq\) coefficients imply

\[
\frac{f_p}{f}=\frac{vp}{D},\qquad
\frac{f_q}{f}=\frac{vq}{D}.
\]

Since \(D_p=-2vp\) and \(D_q=-2vq\), these integrate locally to

\[
f=C(x,y,u)|D|^{-1/2},
\tag{9}
\]

with \(C\ne0\). Write \(c=\log|C|\). Comparing the \(du\) coefficient first gives

\[
\frac{\lambda}{f}
=v^2-\frac12v\rho^2+D c_u.
\]

The \(dx,dy\) equations are therefore

\[
D c_x+2\sigma_x
+p\left(2v^2-\frac12v\rho^2+D c_u\right)=0,
\]

\[
D c_y+2\sigma_y
+q\left(2v^2-\frac12v\rho^2+D c_u\right)=0.
\tag{10}
\]

These are polynomial identities in the independently varying slopes \(p,q\). Their cubic coefficients force \(c_u=-1/2\); their quadratic coefficients force \(c_x=c_y=0\); their constant coefficients force \(\sigma_x=\sigma_y=0\). The remaining linear coefficient is

\[
\frac32v^2-2\sigma=0.
\tag{11}
\]

This cannot hold throughout an open interval of \(u\), since \(v=e^u\) and the fixed source is independent of \(u\). Hence no such nonzero scalar rescaling exists.

## Scope

On a solution, the full principal matrix in the variable \(u\) is \(D^2u+vI\), and the equation gives

\[
\det(D^2u+vI)=v^2+4\sigma-v|\nabla u|^2=D.
\]

Thus the open regions \(D\ne0\) in the obstruction include the elliptic and hyperbolic regions; the hypersurface \(D=0\) is the sonic set.

The closed form and linear characteristic equation are exact, but their kernel flow does not define a source-preserving contact transformation on any open jet region where \(D\ne0\). Flowing a solution graph along that line field therefore cannot be promoted to a new scalar solution merely from preservation of \(\Omega_\sigma\).

This does not exclude other contact maps, transformations involving additional variables, constructions confined to the degenerate set \(D=0\), or a separate contact reconstruction. No compact concentrating family for one fixed analytic source follows from this calculation. The compact fixed-source problem for reciprocals with only a finite complex extension, described in [analytic scalar](analytic-scalar.md), remains open.
