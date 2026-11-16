# Analytic bridge from the nonlinear core to the exterior

Date: 2026-11-15. This note proves a conditional, uniform analytic continuation result on the bounded scaled annulus \(c\sqrt\varepsilon\leq r\leq\sqrt\varepsilon\). Its input is an actual inner solution whose Cauchy data have a uniform analytic norm and an angular strip wider than the finite elliptic continuation cost. Its output matches the analytic state used by the exterior evolution. A small analytic germ at the center alone does not provide the required input: an exact nonlinear example below shows that arbitrary small Cauchy data can fail at the sonic circle. This is an exploration derivation awaiting separate review.

## Exact equation and scaled state

Let
\[
w=q\exp(q^2H),\qquad q=\varepsilon+r^2,
\qquad f=4\sigma.
\]
The exact algebra in [normalized radial equation](nonlinear-normalized-radial.md) gives
\[
\mathcal L_\varepsilon H+4\mathcal R(H)=f,
\qquad
|\mathcal R(H)|\leq Cq^2J_q(H)^2,
\tag{1}
\]
where
\[
J_q(H)=|H|+\sqrt q\,|DH|+q|D^2H|.
\]
The coefficient of \(H_{rr}\) in the exact equation is
\[
a_r=q\left[2-e^{-q^2H}+4q^2H+4q^3H_{2\bar2}\right].
\tag{2}
\]
It does not depend on \(H_{rr}\). In particular, the equation is analytically solvable for \(H_{rr}\) whenever the weighted jet is small enough that \(|a_r/q-1|<1/2\).

Put
\[
r=\sqrt\varepsilon\,\rho,\qquad Q=1+\rho^2,
\qquad f_\varepsilon(\rho,\theta,y)
=f(\sqrt\varepsilon\rho\cos\theta,
\sqrt\varepsilon\rho\sin\theta,y).
\]
On a fixed annulus \(c\leq\rho\leq1\), with \(c>0\), the equation is
\[
\begin{aligned}
H_{\rho\rho}+B H_\rho+a H_{\theta\theta}
+\varepsilon G^{ij}(\rho,\theta)H_{y_iy_j}
+\frac{12}{Q}H
+\varepsilon^2\mathcal N_\varepsilon(H)
=\frac{f_\varepsilon}{Q},
\end{aligned}
\tag{3}
\]
where
\[
B=\frac1\rho+\frac{8\rho}{Q},\qquad
a=\frac{1-3\rho^2}{\rho^2Q},\qquad
G=\frac{(1-3\rho^2)I+4XX^T}{Q},
\quad X=\rho(\cos\theta,\sin\theta).
\tag{4}
\]
The matrix \(G\) is a bounded trigonometric polynomial in \(\theta\) on this annulus. The exact nonlinear term is analytic in the weighted jet
\[
H,\ H_\rho,\ H_\theta,\ \sqrt\varepsilon H_y,
\ H_{\rho\rho},\ H_{\rho\theta},\
\sqrt\varepsilon H_{\rho y},\ H_{\theta\theta},\
\sqrt\varepsilon H_{\theta y},\ \varepsilon H_{yy}.
\tag{5}
\]
It is affine in \(H_{\rho\rho}\), and its derivative with respect to a second-jet entry is bounded by a constant times the weighted jet size. The prefactor \(\varepsilon^2\) in (3) is exact; it is not an assertion that the physical unweighted Hessian of \(H\) is small.

Use the state
\[
Z=(H,H_\theta,\sqrt\varepsilon H_{y_1},
\sqrt\varepsilon H_{y_2}).
\tag{6}
\]
Its radial derivatives control the mixed radial jets in (5); its weighted tangential derivatives control the other second derivatives. The remaining derivative \(H_{\rho\rho}\) is solved algebraically from (3). No separately differentiated equation for \(H_\rho\) is needed.

## Analytic input and elliptic angular cost

Let
\[
\rho_0=1/\sqrt3,\qquad 0<c<\rho_0,
\qquad
\mathfrak B(c)=\int_c^{\rho_0}\sqrt{
\frac{1-3\rho^2}{\rho^2(1+\rho^2)}}\,d\rho.
\tag{7}
\]
The number \(\mathfrak B(c)\) is the angular analytic radius consumed by the elliptic part of the unperturbed radial Cauchy problem. As \(c\uparrow\rho_0\),
\[
\mathfrak B(c)
=\frac23\sqrt{\frac{9\sqrt3}{2}}\,(\rho_0-c)^{3/2}
+O((\rho_0-c)^{5/2}),
\tag{8}
\]

Assume Cauchy data at \(\rho=c\) are periodic in \((\theta,y)\), holomorphic in
\[
|\operatorname{Im}\theta|<s_0,
\qquad |\operatorname{Im}y|_2<b_0,
\qquad s_0>\mathfrak B(c),\quad b_0>0,
\tag{9}
\]
and have a uniform bound on the analytic state energy defined below. The source and its derivatives
\[
f_\varepsilon,\quad \partial_\theta f_\varepsilon,
\quad \sqrt\varepsilon\,\partial_{y_j}f_\varepsilon
\tag{10}
\]
are assumed bounded in the same strips by a constant \(S\), uniformly in small positive \(\varepsilon\). A source analytic on a fixed physical normal neighborhood and fixed tangential strip satisfies this after taking fixed strip margins and sufficiently small \(\varepsilon\).

These are substantive input assumptions. In particular, a local core germ does not by itself imply (9). An inner construction supplying \(s_0\gtrsim(\rho_0-c)^{1/2}\) satisfies the strict inequality in (9) when \(c\) is close enough to \(\rho_0\), by (8).

## Regularized analytic energy

Choose a fixed \(\mu>0\), independent of \(\varepsilon\), using the positive margin \(s_0-\mathfrak B(c)\). For Fourier indices \(m\in\mathbb Z\), \(k\in\mathbb Z^2\), set
\[
\beta(\rho)^2=|a(\rho)|+\mu^2,
\qquad
\omega_{m,k}(\rho)^2
=1+\beta(\rho)^2m^2+\varepsilon|k|^2.
\tag{11}
\]
For any component \(U\) of \(Z\), use the Fourier energy
\[
e_{m,k}(U)
=\left(|\partial_\rho\widehat U_{m,k}|^2
+\omega_{m,k}^2|\widehat U_{m,k}|^2\right)^{1/2},
\]
and sum it with weight \(e^{s|m|+b|k|}\) over the state components and all frequencies. Denote the resulting norm by \(E_{s,b}\), and write
\(D_\theta E\), \(D_yE\) for the same sums with one additional factor \(|m|\), \(|k|\), respectively. These are absolute Fourier norms, so multiplication obeys the usual convolution algebra estimate.

For the base angular equation \(U_{\rho\rho}+aU_{\theta\theta}=0\), direct differentiation of a single Fourier energy shows that its frequency-dependent growth rate is
\[
v_\mu(\rho)|m|,
\qquad
v_\mu(\rho)=
\frac{2a_+(\rho)+\mu^2}{2\sqrt{|a(\rho)|+\mu^2}}
\leq\sqrt{a_+(\rho)}+\frac\mu2.
\tag{12}
\]
The derivative of the energy weight contributes only a bounded zeroth-order constant \(C_{c,\mu}\); the absolute value in (11) is Lipschitz, which is sufficient for this almost-everywhere differential inequality. Thus
\[
\int_c^1v_\mu(\rho)\,d\rho
\leq\mathfrak B(c)+\frac\mu2(1-c).
\tag{13}
\]
In particular the hyperbolic portion of the angular equation does not consume a fixed positive angular strip as \(\mu\downarrow0\).

The base tangential term in (3) costs at most \(C\sqrt\varepsilon D_yE\). Indeed,
\[
\varepsilon|k|^2|\widehat U_{m,k}|
\leq\sqrt\varepsilon|k|\,e_{m,k}(U),
\]
and multiplication by \(G\) shifts the angular index by at most two. The analytic weights cost a fixed factor bounded in terms of \(s_0\). Lower-order base terms, and the commutator from the equation for \(H_\theta\), are bounded by \(C_{c,\mu,s_0}E\). In that commutator, \(\varepsilon H_{yy}\) is already part of the state energy through the components \(\sqrt\varepsilon H_y\).

## Nonlinear closure on the bounded annulus

Solve (3) for \(H_{\rho\rho}\) using (2). On a state-energy ball \(E\leq M\), with \(M\geq S+1\), the Fourier algebra and analytic composition estimates give
\[
\|\text{weighted second jet of }H\|_{s,b}
\leq C_{c,\mu}(E+S)
\tag{14}
\]
provided \(C_{c,\mu}\varepsilon^2M\) is sufficiently small. The reciprocal radial coefficient is obtained by a convergent geometric series in this same analytic algebra, so this estimate also controls complexified tangential variables.

Perform this algebraic inversion before any Fourier projection. Let \(J'\) denote the jet in (5) with \(H_{\rho\rho}\) omitted. The exact solved equation is
\[
\begin{aligned}
H_{\rho\rho}=\Phi_\varepsilon(J',f_\varepsilon)
={}&-BH_\rho-aH_{\theta\theta}
-\varepsilon G^{ij}H_{y_iy_j}-\frac{12}{Q}H
+\frac{f_\varepsilon}{Q}
+\mathscr R_\varepsilon(J',f_\varepsilon).
\end{aligned}
\]
The remainder \(\mathscr R_\varepsilon\) is an analytic function of the displayed jet and source. It includes the factor \(\varepsilon^2\); it has no dependence on an independently supplied radial second derivative. The energy controls \(J'\), namely weighted tangential derivatives of \(H\) through order two and of \(H_\rho\) through order one. The Fourier algebra therefore gives, on \(E\leq M\),
\[
\begin{aligned}
\|\mathscr R_\varepsilon\|_{s,b}
&\leq C M\varepsilon^2(E+S),\\
\|\partial_\theta\mathscr R_\varepsilon\|_{s,b}
&\leq C M\varepsilon^2(D_\theta E+E+S),\\
\|\sqrt\varepsilon\,\partial_{y_j}\mathscr R_\varepsilon\|_{s,b}
&\leq C M\varepsilon^2(\sqrt\varepsilon D_yE+E+S).
\end{aligned}
\]
Here the source terms use exactly the derivatives in (10). Explicit angular differentiation of the geometric coefficients accounts for the zeroth-order \(E\) term. Each derivative of the remainder costs at most one analytic radius derivative of the state energy. Constants may depend on \(c,\mu\) and the fixed margins; the smallness of \(\varepsilon^2M\) bounds the analytic exponential and reciprocal factors uniformly.

Apply \(\partial_\theta\) and \(\sqrt\varepsilon\partial_{y_j}\) to this solved equation to obtain the equations for (6). Their nonlinear forcing terms are precisely \(\partial_\theta\mathscr R_\varepsilon\) and \(\sqrt\varepsilon\partial_{y_j}\mathscr R_\varepsilon\), together with the already bounded base commutators and source derivatives. No radial derivative of a coefficient or of the remainder is used. Thus the analytic energy satisfies
\[
\begin{aligned}
E'\leq{}&C_0(E+S)+C_1\varepsilon^2M(E+S)\\
&+\left[s'+v_\mu+C_1\varepsilon^2M\right]D_\theta E\\
&+\left[b'+C_2\sqrt\varepsilon(1+\varepsilon^2M)\right]D_yE.
\end{aligned}
\tag{15}
\]
The constants depend on \(c,\mu,s_0\), fixed analytic margins, and the equation, but not on \(\varepsilon\) or on a Fourier truncation. Factors of \(\mu^{-1}\) have been incorporated into \(C_1\).

Let \(L=1-c\), and let \(M_0\) bound the initial state energy. First choose \(\mu\) so that
\[
\mu L/2<\tfrac14(s_0-\mathfrak B(c)).
\]
Next choose a fixed \(M\), for example a sufficiently large constant multiple of
\(e^{2C_0L}(M_0+S+1)\). Define decreasing radii by
\[
s(\rho)=s_0-\int_c^\rho v_\mu(t)\,dt
-C_1\varepsilon^2M(\rho-c),
\]
\[
b(\rho)=b_0-C_2\sqrt\varepsilon(1+\varepsilon^2M)(\rho-c).
\tag{16}
\]
For all sufficiently small \(\varepsilon>0\), independently of the particular member of the uniformly bounded data family,
\[
s(\rho)\geq\tfrac12(s_0-\mathfrak B(c))>0,
\qquad b(\rho)\geq b_0/2,
\qquad E(\rho)<M.
\tag{17}
\]
Indeed the last two lines of (15) become nonpositive, the remaining inequality closes by finite-interval Gronwall, and \(\varepsilon^2M\) is made small after \(M\) has been fixed. This also preserves the radial denominator bound in (2).

These estimates yield actual existence, not only a formal radius budget. After solving the exact equation for \(H_{\rho\rho}\), truncate the \((\theta,y)\) Fourier series and define
\[
\partial_\rho^2H_N
=P_N\Phi_\varepsilon(J'(H_N),f_\varepsilon),
\]
with projected Cauchy data. The right side contains only \(H_N\), \(\partial_\rho H_N\), and their tangential derivatives, so this is a finite-dimensional analytic ODE. The reciprocal radial coefficient has already been inverted inside \(\Phi_\varepsilon\); no projected radial second derivative is inserted into a separate coefficient formula. The Fourier projection is contractive in the analytic norms and commutes with \(\partial_\theta\) and \(\partial_y\). Consequently the differentiated nonlinear forcing is exactly \(P_N\partial_\theta\mathscr R_\varepsilon\) or \(P_N\sqrt\varepsilon\partial_{y_j}\mathscr R_\varepsilon\), and the same one-radius-derivative estimates prove (15)–(17) uniformly in \(N\). Compactness on strictly smaller positive strips gives a solution of the exact equation on the whole annulus. The solved equation supplies radial regularity, and the corresponding difference estimate gives uniqueness in these analytic strips. At each positive parameter, local analytic Cauchy–Kowalevski and uniqueness identify this solution with the spatial analytic continuation of its initial data.

**Bridge conclusion.** Uniformly bounded analytic Cauchy data satisfying \(s_0>\mathfrak B(c)\) extend, for all sufficiently small positive \(\varepsilon\), from \(r=c\sqrt\varepsilon\) to \(r=\sqrt\varepsilon\). The weighted second jet stays uniformly bounded. The physical tangential strip loses only \(O(\sqrt\varepsilon)\); the angular strip loses at most \(\mathfrak B(c)+\mu L/2+O(\varepsilon^2)\), with \(\mu\) chosen once from the initial margin. Moreover \(w/q=1+O(\varepsilon^2M)\) on this annulus. At its outer endpoint, the state (6) and its velocity agree with the exterior state \((H,H_\theta,rH_y)\), since \(r=\sqrt\varepsilon\) and \(\partial_{\log r}=\partial_\rho\) at \(\rho=1\).

No smooth dependence through \(\varepsilon=0\) is asserted by this bridge lemma. A fixed physical radius requires the separate exterior continuation estimate, and the input condition requires the separate inner Dirichlet construction.

## Why arbitrary small core Cauchy data do not suffice

For a nonzero constant source \(\sigma\), prescribe
\[
H=H_{x_1}=0\quad\text{on }x_1=0.
\]
There is a small analytic Cauchy germ near the center for every \(\varepsilon>0\). Along the initial surface, all tangential jets and first jets vanish. The only possible Hessian entry is \(H_{x_1x_1}\). In the exact remainder from (1), the exponential is one, the first-derivative terms vanish, and the complex Hessian has rank one, so its determinant contribution vanishes. Therefore the full nonlinear equation gives exactly
\[
(\varepsilon-3x_2^2)H_{x_1x_1}=4\sigma
\quad\text{on }x_1=0.
\tag{18}
\]
This branch cannot extend \(C^2\) to either sonic point \(x_2=\pm\sqrt{\varepsilon/3}\). The source can be arbitrarily small and has an infinite tangential analytic strip. Thus local analytic smallness and a fixed analytic source alone do not replace the inner compatibility construction required by the bridge lemma.
