# Helmholtz obstruction in the balanced variable

Changing from \(\omega\) to the linear balanced variable \(H\) gives an exact variational formulation of the zero-coupling equation, but the natural Chern correction is not integrable on that space. The obstruction persists on a two-parameter family that fixes both the balanced mean \(\langle H\rangle\) and the actual harmonic metric mean \(\langle G\rangle\). It therefore does not arise from confusing those two normalizations. The calculation rules out the direct corrected-gradient functional, not every possible integrating factor or alternative action. These are working deductions awaiting separate review.

## Linear balanced space and its natural one-form

Use a flat complex three torus with normalized volume \(dV_0\), and write

\[
\omega=iG_{j\bar k}\,dz_j\wedge d\bar z_k,
\qquad H=\sqrt{\det G}\,G^{-1}>0,
\qquad G=\operatorname{adj}H.
\]

The conformally balanced form is, up to the fixed normalization of \(\Omega\),

\[
\Psi=\|\Omega\|_\omega\omega^2=2*_0 H,
\]

where a Hermitian matrix on the right represents a real \((1,1)\)-form. Fixing the mean of \(H\), the tangent space consists of Hermitian fields \(K\) for which \(2*_0K\) is a closed real \((2,2)\)-form with zero harmonic part. This is a linear space. The flat Kähler \(\partial\bar\partial\)-lemma gives

\[
2*_0K=D\beta,\qquad D=i\partial\bar\partial,
\]

for a real \((1,1)\)-form \(\beta\).

Let \(P_G\) denote the coefficient matrix of the positive Bott–Chern potential \(\Pi_G\) from [positive potential](positive-potential.md), applied to the physical tangent metric \(h=G^T\). Thus

\[
D\Pi_G=\operatorname{Tr}R_\omega^2.
\]

The zero-coupling volume functional has a particularly simple gradient:

\[
\mathcal V(H)=\int_X\det H\,dV_0,
\qquad d\mathcal V_H(K)=\int_X\operatorname{Tr}(GK)\,dV_0.
\tag{1}
\]

The physical dilaton volume is a fixed factor of six times \(\mathcal V\) in these conventions. The direct candidate one-form for the full anomaly equation is therefore

\[
\Theta_H(K)=\int_X\operatorname{Tr}\bigl((G-\alpha'P_G)K\bigr)dV_0
=d\mathcal V_H(K)-\alpha'\eta_H(K),
\]

\[
\eta_H(K)=\int_X\operatorname{Tr}(P_GK)\,dV_0.
\tag{2}
\]

Indeed, for \(2*_0K=D\beta\),

\[
\Theta_H(K)
=\frac12\int_X(\omega-\alpha'\Pi_G)\wedge D\beta
=\frac12\int_XD(\omega-\alpha'\Pi_G)\wedge\beta.
\tag{3}
\]

Consequently, on the fixed-mean balanced affine space, vanishing of \(\Theta\) against every tangent vector is exactly the Chern anomaly equation with flat gauge bundle. At \(\alpha'=0\), it is genuinely the Euler–Lagrange equation of (1).

## Representative independence on this space

Suppose another potential differs by a real pluriclosed form \(a_G\), so \(Da_G=0\). For every allowed tangent vector,

\[
\int_X\operatorname{Tr}(a_GK)dV_0
=\frac12\int_Xa_G\wedge D\beta
=\frac12\int_XDa_G\wedge\beta=0.
\]

Thus the restricted one-form (2) is unchanged, even if the pluriclosed addition depends on \(G\). The canonical Green potential and the positive Cholesky representative give the same restricted one-form. A change of Bott–Chern representative cannot repair a nonclosure defect found below.

## A family fixing both relevant means

Use square elliptic coordinates \(z_j=x_j+iy_j\), with all real periods \(2\pi\). Define

\[
p=\cos x_2\cos x_3,\qquad
\ell=\cos(2x_3),
\]

and, for fixed \(0<\varepsilon<1\), consider the two-parameter family

\[
H(s,t)=\operatorname{diag}(q_1,q_2,1),
\qquad q_1=1+(\varepsilon+s)p,
\qquad q_2=1+t\ell.
\tag{4}
\]

For \(|\varepsilon+s|<1\), \(|t|<1\), it is positive. It is conformally balanced exactly: \(q_1\) is independent of \(z_1\), \(q_2\) is independent of \(z_2\), and the third entry is constant. Its metric matrix is

\[
G(s,t)=\operatorname{diag}(q_2,q_1,q_1q_2).
\]

The averages \(\langle p\rangle=\langle\ell\rangle=\langle p\ell\rangle=0\) show that

\[
\boxed{\qquad
\langle H(s,t)\rangle=I,
\qquad \langle G(s,t)\rangle=I
\qquad}
\tag{5}
\]

throughout the entire family. Thus it lies both in a fixed balanced affine space and in the nonlinear harmonic metric normalization required by the research problem. It is not asserted to satisfy anomaly.

## Exact failure of the Helmholtz symmetry

For a diagonal metric, the positive potential is

\[
\Pi_G=i\sum_{j=1}^3\partial\log g_j\wedge\bar\partial\log g_j.
\]

All coefficients in (4) are independent of \(x_1,y_1\), so \((P_G)_{1\bar1}=0\). The two tangent fields are

\[
K=\partial_sH=\operatorname{diag}(p,0,0),
\qquad L=\partial_tH=\operatorname{diag}(0,\ell,0).
\]

They commute as vector fields on the affine family. Therefore

\[
\eta(K)=0
\]

identically. On the other hand, if \(r=\varepsilon+s\), then the second-coordinate derivatives of \(\log g_2\) and \(\log g_3\) both equal the derivative of \(\log q_1\), while \(\log g_1\) has no such derivative. Since \(\partial_{z_2}=\frac12\partial_{x_2}\),

\[
(P_G)_{2\bar2}
=\frac12\left(\frac{r\,p_{x_2}}{1+rp}\right)^2,
\qquad
\eta(L)=\frac12\left\langle
\ell\left(\frac{r\,p_{x_2}}{1+rp}\right)^2
\right\rangle.
\]

This expression is independent of \(t\), but not of \(s\). At \(s=t=0\), the exterior derivative is

\[
\boxed{
d\eta_H(K,L)
=\varepsilon\left\langle
\frac{\ell\,p_{x_2}^2}{(1+\varepsilon p)^3}
\right\rangle
=\frac{\varepsilon}{8}+O(\varepsilon^3).
}
\tag{6}
\]

The leading average is \(\langle\sin^2x_2\rangle\langle\cos^2x_3\cos2x_3\rangle=(1/2)(1/4)=1/8\). The next, odd-in-\(p\), term vanishes by integration in \(x_2\).

In fact (6) is strictly positive for every \(0<\varepsilon<1\), not only sufficiently small \(\varepsilon\). The elementary identity

\[
\left\langle\frac{\sin^2x}{(1+a\cos x)^3}\right\rangle_x
=\frac1{2(1-a^2)^{3/2}}
\]

follows by integrating the derivative of \(\sin x/(1+a\cos x)^2\). Thus

\[
d\eta_H(K,L)
=\frac\varepsilon2
\left\langle
\frac{\cos^2x_3\cos2x_3}
{(1-\varepsilon^2\cos^2x_3)^{3/2}}
\right\rangle_{x_3}.
\tag{7}
\]

The distribution of \(T=\cos^2x_3\) is symmetric under \(T\mapsto1-T\). The function \(w(T)=T(1-\varepsilon^2T)^{-3/2}\) is strictly increasing. Hence

\[
\langle(2T-1)w(T)\rangle
=\frac12\langle(2T-1)(w(T)-w(1-T))\rangle>0,
\]

which proves the claim.

## Consequence for an action

The volume term in (1) is exact, so

\[
d\Theta_H(K,L)=-\alpha' d\eta_H(K,L)\ne0
\]

for every \(\alpha'>0\) and \(0<\varepsilon<1\). This is the failure of the required Helmholtz symmetry for the natural balanced-space correction. No functional has differential (2) on this balanced affine space, even locally near the displayed background. By (5), restricting this one-form further to the actual fixed harmonic metric normalization does not make it closed.

The backgrounds can approach the flat metric by taking \(\varepsilon\to0\), while the defect stays nonzero at every positive \(\varepsilon\). Small coupling or small curvature can make the defect small, but cannot make the corrected one-form exactly integrable.

This does not rule out an alternative multiplier, a different field-space metric, auxiliary fields, or a functional whose critical set agrees with the system through another mechanism. It does rule out using \(\int\det H\) plus a scalar potential for the direct curvature correction as an exact action on the linear balanced space. Neither the choice of positive Bott–Chern representative nor the distinction between the two mean constraints repairs this route.
