# Obstruction to a perturbative large-constant exterior

Date: 2026-11-15. The exact curved tube cannot be matched, even to first order, to an exterior that remains a small relative perturbation of its large boundary value while its closed coefficient stays uniformly comparable to the Kähler form. A boundary barrier proves the derivative mismatch without assuming uniform derivatives of that coefficient. The linear Poisson exterior illustrates the incompatible scale explicitly. A separate boundary-flux calculation quantifies the coefficient degeneration that any matching alternative must accommodate.

This is a bounded local transmission result, awaiting separate review. It does not exclude a nonperturbative exterior or an exterior whose ellipticity degenerates with the tube radius. The inner family is the one in [curved-fixed-source-tube.md](curved-fixed-source-tube.md); the fixed curvature source and its energy bound are those of [geometric-bundle.md](geometric-bundle.md).

## Inner Cauchy scale

Let \(r=\sqrt{w_0}\), \(D w_0=\kappa/2\), and \(\Sigma_R=\{r=R\}\). Consider a sequence \(R\downarrow0\), with positive core parameters satisfying \(\varepsilon=o(R^2)\). Put
\[
q_R=R^2+\varepsilon,
\qquad C_R=q_R^{-1}\asymp R^{-2}.
\]
The uniformly bounded weighted two-jet of the exact inner correction gives
\[
v_{\rm in}|_{\Sigma_R}=C_R+g_R,
\qquad
\|g_R\|_{C^2_{\rm scaled}(\Sigma_R)}\le CR^2,
\tag{1}
\]
where scaled first and second tangential derivatives are multiplied by \(R\) and \(R^2\). In particular a local extension of \(g_R\) across a collar has supremum \(O(R^2)\) and second derivatives \(O(1)\).

Let \(\nu\) be the \(g=\kappa(\cdot,J\cdot)\)-unit normal pointing out of the tube. Since \(|dr|_g=1/\sqrt2+O(R)\),
\[
\partial_\nu v_{\rm in}
=-\frac{\sqrt2 R}{q_R^2}(1+O(R))+O(R)
=-\sqrt2 R^{-3}(1+o(1)).
\tag{2}
\]
This statement uses \(C_R=(R^2+\varepsilon)^{-1}\), avoiding any extra assumption such as \(\varepsilon=O(R^6)\) that would be needed to replace the boundary value itself by \(R^{-2}+O(R^2)\).

## Precise exterior obstruction

Suppose an exact exterior solution is defined on a collar of \(\Sigma_R\) of width comparable to \(R\), has the prescribed source, and satisfies
\[
v_R=C_R+u_R>0,
\qquad u_R|_{\Sigma_R}=g_R,
\qquad M_R:=\|u_R\|_{L^\infty(\text{collar})}=o(R^{-2}).
\tag{3}
\]
Assume its closed coefficient obeys
\[
\lambda\kappa\le B_R:=\kappa-2D(v_R^{-1})\le\Lambda\kappa
\tag{4}
\]
throughout that collar, for fixed \(0<\lambda\le\Lambda<\infty\), independent of \(R\). Assume sufficient classical regularity to evaluate the equation and the boundary normal derivative. No uniform coefficient derivative bound is imposed.

The closed-coefficient equation is exactly
\[
Dv_R\wedge B_R=\sigma\,dV_\kappa.
\tag{5}
\]
For the given solution, this is a linear uniformly elliptic equation for \(u_R\), with its coefficient \(B_R\) regarded as fixed. In holomorphic real coordinates it has no zeroth-order term. Condition (4) gives ellipticity constants controlled solely by \(\lambda,\Lambda\) and the fixed background geometry.

The boundary Lipschitz barrier yields
\[
\boxed{\qquad
|\partial_\nu u_R|
\le C\left(\frac{M_R}{R}+R\right)
=o(R^{-3})
\quad\text{on }\Sigma_R.
\qquad}
\tag{6}
\]
Consequently (2) and (6) cannot agree. Even \(C^1\) matching is impossible under (3)–(4).

Here is a direct proof of the uniform boundary estimate. Subtract an extension of \(g_R\) from (1). The resulting function has zero boundary data and bounded forcing, with supremum at most \(M_R+CR^2\). The shrinking tube has a uniform tangent-ball geometry after scaling by \(R\): at each boundary point there is a ball of radius \(s=cR\) lying inside the removed tube and tangent to the boundary. In the annulus centered at that ball, use
\[
\phi(x)=1-\left(\frac{s}{|x-z|}\right)^m,
\qquad s\le|x-z|\le2s.
\]
Choose the fixed integer \(m\) large enough in terms of the ellipticity ratio. Its radial Hessian gives \(L\phi\le-c_1s^{-2}\), while \(\phi=0\) at the inner sphere and \(\phi\ge c_2>0\) at the outer sphere. A multiple of \(\phi\) with coefficient \(C(M_R+R^2)\) bounds both signs of the zero-boundary solution by the maximum principle. Differentiating at the tangent point gives (6). The construction requires only ellipticity and the scaled boundary geometry, not Hölder bounds on the coefficients.

Equivalently, retaining uniform ellipticity and imposing the inner normal derivative forces
\[
\|v_R-C_R\|_{L^\infty(\text{collar})}
\ge cR^{-2}
\tag{7}
\]
for small \(R\). Thus an exterior with that ellipticity must develop a correction comparable to the full boundary height within an \(O(R)\) collar. This is a nonperturbative requirement.

## Linear exterior comparison

The ordinary Dirichlet Poisson problem gives a concrete perturbative scale. The geometric source has zero integral on the compact surface. Hence there is a fixed smooth function \(p\) satisfying
\[
Dp\wedge\kappa=\sigma\,dV_\kappa.
\]
On \(S\setminus U_R\), solve the linear problem for \(u_R\) with boundary value \(g_R\). Then \(u_R-p\) is harmonic, with uniformly bounded boundary values. The maximum principle gives
\[
\|u_R\|_\infty\le C,
\qquad
|\partial_\nu u_R|\le C/R.
\tag{8}
\]
This normal derivative is two powers of \(R\) smaller than (2). No sharp capacity asymptotic is needed for the mismatch. The zero-mean hypothesis is used to produce the fixed compact Poisson potential; without it, the small-hole inverse can have additional capacity growth.

Equation (8) concerns the linear exterior. It is not an unproved uniform construction of a nonlinear large-constant branch on shrinking domains. Any nonlinear branch satisfying the explicit perturbative and ellipticity assumptions (3)–(4), however, is already excluded by (6).

## Quantitative boundary coefficient requirement

There is a second necessary scale, independent of the preceding amplitude assumption. Suppose a global positive solution with \(B>0\) exists and has a regular level hypersurface \(\widehat\Sigma_R\) near the inner interface, with core-scale value and normal derivative. The exact inner expansion supplies such levels as graphs differing from a radius-\(R\) circle bundle by \(O(R^5)\), after choosing the level value appropriately. Orient them out of the inner region. Then
\[
-\int_{\widehat\Sigma_R}d^cv\wedge\kappa
=\frac{2\pi R^2}{q_R^2}\operatorname{Area}_g(L)(1+o(1)),
\qquad d^c=\tfrac i2(\bar\partial-\partial).
\tag{9}
\]
This follows either from the normal coordinate calculation or from
\(\int d^cv\wedge\kappa=\tfrac12\int\partial_\nu v\,dA\).

On a regular \(v\)-level, the normal derivative has one sign. If \(B\ge b_R\kappa\) there, positivity of \((1,1)\)-forms gives
\[
-\int_{\widehat\Sigma_R}d^cv\wedge B
\ge b_R\left(-\int_{\widehat\Sigma_R}d^cv\wedge\kappa\right).
\]
For the fixed geometric source, each of the tangent and gauge curvature energies is \(Q=192\pi^2\). The source integral over the exterior is therefore at most \(Q\). Stokes' theorem now yields the quantitative necessity
\[
\boxed{\qquad
b_R\le
\frac{Q}{2\pi\operatorname{Area}_g(L)}
\frac{q_R^2}{R^2}(1+o(1))
=\frac{96\pi}{\operatorname{Area}_g(L)}R^2(1+o(1)).
\qquad}
\tag{10}
\]
In particular a uniformly positive coefficient cannot persist on a level carrying the inner derivative scale as \(R\to0\).

The known local source gives a stronger averaged target. Define the flux-weighted boundary coefficient
\[
\overline b_R
=\frac{-\int_{\widehat\Sigma_R}d^cv\wedge B}
{-\int_{\widehat\Sigma_R}d^cv\wedge\kappa}.
\]
If the level bounds the exact tube region, its source integral is
\(2\pi R^2\int_L\sigma|_L\,dA_g+o(R^2)\). Therefore
\[
\overline b_R
=-q_R^2\frac{\int_L\sigma|_L\,dA_g}
{\operatorname{Area}_g(L)}+o(R^4).
\tag{11}
\]
Thus the transmission coefficient has averaged size \(R^4\), consistent with the constructed \(B_{\rm in}\), rather than the order-one coefficient of a standard large-constant exterior. These bounds quantify the boundary degeneration; they do not exclude an exterior designed to retain it.

The remaining possibilities are a genuinely nonperturbative exterior, an exterior with degenerating ellipticity at the interface, or another transmission construction. No such construction is supplied here, and no global nonexistence claim follows from this bounded pass.
