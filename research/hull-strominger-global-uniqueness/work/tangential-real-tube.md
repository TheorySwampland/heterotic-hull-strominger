# Smooth tangential deformation on a fixed real normal tube

Date: 2026-11-15. The full flat linearized scalar equation admits a smooth family on one fixed real normal ball through parameter zero for every analytic periodic tangential source. The family realizes the normalized formal core expansion, even when that expansion has zero parameter radius. The construction uses a real inverse through the inner type-change circle, followed by a frequency cutoff. It does not impose a common complex normal extension domain.

This is a new exploration derivation awaiting separate review. The supporting estimates are proved in [tangential-low-frequency.md](tangential-low-frequency.md) and [tangential-real-inverse.md](tangential-real-inverse.md). The result concerns the flat linearized scalar model; no nonlinear deformation theorem or global Hull–Strominger conclusion follows from it.

## Fixed-domain statement

Let \(x=(x_1,x_2)\in\mathbb R^2\), \(y=(y_1,y_2)\in\mathbb T^2\), and
\[
q=\varepsilon+|x|^2,\qquad
A_\varepsilon=(\varepsilon-3|x|^2)I+4xx^\top.
\]
Consider
\[
\mathcal L_\varepsilon P
=12P+12x\cdot\partial_xP
+A_\varepsilon:(D_x^2P+D_y^2P).
\tag{1}
\]

**Theorem.** Suppose
\[
g(y)=\sum_{\xi\in\mathbb Z^2}g_\xi e^{i\xi\cdot y},
\qquad |g_\xi|\le M e^{-a|\xi|}
\tag{2}
\]
for some \(a,M>0\). There exist \(R>0\), \(\varepsilon_*>0\), and
\[
P\in C^\infty\bigl(B_R(\mathbb R^2)\times\mathbb T^2\times[0,\varepsilon_*]\bigr)
\tag{3}
\]
such that
\[
\mathcal L_\varepsilon P=g
\qquad (0\le\varepsilon\le\varepsilon_*).
\tag{4}
\]
The family remains holomorphic in a fixed smaller tangential strip. If \(g\) is real, \(P\) can be chosen real. Every normal and parameter Taylor coefficient at \(x=0,\varepsilon=0\) agrees with the unique normalized formal solution from [tangential-linear.md](tangential-linear.md).

Here smoothness at zero is one-sided smoothness on the closed parameter interval. The equation is asserted for nonnegative parameters; no assertion about solving it at negative parameters is needed. The normal ball is fixed, including across the moving circle \(|x|=\sqrt{\varepsilon/3}\).

In particular, for \(g(y_1)=\sum_{k\ge1}e^{-ak}\cos(ky_1)\), the core has the forced divergent parameter Taylor series established in [tangential-resonance.md](tangential-resonance.md), but is realized by an exact smooth solution on a fixed real ball.

## Mode reduction

For \(\xi\ne0\), put \(k=|\xi|\). Rotate the normal coordinates so the first axis is parallel to \(\xi\). Because
\[
A_\varepsilon(Ox)=O A_\varepsilon(x)O^\top
\]
for every orthogonal matrix \(O\), the mode equation is precisely
\[
\left[L_\varepsilon^x-k^2(\varepsilon+x_1^2-3x_2^2)\right]p=1.
\tag{5}
\]
All estimates below are independent of the direction of \(\xi\). The zero mode has response \(1/12\).

Choose once and for all constants
\[
0<d<D<\lambda_1
\]
inside the small scaled parameter interval supplied by the normalized analytic germ. Choose \(\chi\in C^\infty([0,\infty))\) with \(\chi=1\) on \([0,d]\), \(\chi=0\) on \([D,\infty)\), and \(0\le\chi\le1\).

Two exact mode solutions are used. The low-frequency solution \(J_k\) retains the normalized germ and is used only when \(k^2\varepsilon<D\). The high-frequency solution \(S_k\) is a different real solution, defined for every positive parameter. Their estimates have one exponential constant independent of derivative order.

## Normalized low-frequency solution

Set \(X=kx\), \(\lambda=k^2\varepsilon\). The normalized branch \(J(X,\lambda)\) is initially jointly analytic on a fixed normal neighborhood for \(0\le\lambda\le\lambda_1\). Choose a fixed scaled radius \(b\) inside that neighborhood and \(\lambda_1<b^2\). Its radial equation on \(\rho=|X|\ge b\) is strictly hyperbolic in the angular variable:
\[
J_{\rho\rho}+B J_\rho-c^2J_{\theta\theta}+VJ=f,
\]
where
\[
B=\frac1\rho+\frac{8\rho}{\rho^2+\lambda}>0,
\qquad
c^2=\frac4{\rho^2+\lambda}-\frac1{\rho^2}>0,
\qquad \partial_\rho c^2<0.
\]
These two signs give an energy estimate with one leading growth constant for all angular derivative orders. Parameter commutators have smaller parameter order and coefficients decaying in \(\rho\). The resulting estimate, including normal and parameter derivatives, is
\[
\sup_{|x|\le R,\ 0\le k^2\varepsilon\le\lambda_1}
|\partial_x^\alpha\partial_\varepsilon^nJ_k(x,\varepsilon)|
\le C_{\alpha,n}(1+k)^{N_{\alpha,n}}e^{C_L kR}.
\tag{6}
\]
Here \(J_k(x,\varepsilon)=J(kx,k^2\varepsilon)\). Increasing the derivative order changes the polynomial and prefactor, but not \(C_L\). This supplies continuation to every finite real normal radius and smooth dependence at \(\varepsilon=0\). See [the low-frequency proof](tangential-low-frequency.md) for the full induction.

## Real inverse through the type-change circle

The second solution is obtained after the exact conjugation
\[
P=q^{-3}H,\qquad
\mathcal L_\varepsilon(q^{-3}H)
=q^{-3}A_\varepsilon:(D_x^2H+D_y^2H).
\tag{7}
\]
For a Fourier mode, the equation for \(H\) has the divergence form
\[
\operatorname{div}_x(q^{-3}A_\varepsilon\nabla_xH)
-k^2q^{-3}(A_\varepsilon)_{11}H=1,
\tag{8}
\]
because \(\operatorname{div}_x(q^{-3}A_\varepsilon)=0\).

Inside \(r_c=\sqrt{\varepsilon/3}\), impose \(H=0\) on \(r=r_c\). The radial principal coefficient is positive, the angular coefficient is nonnegative, and the potential in the negative of (8) is nonnegative. After scaling \(x=\sqrt\varepsilon X\), \(H=\varepsilon^3h\), this is a problem on a fixed disk, with parameter \(\lambda=k^2\varepsilon\). Radial Poincaré gives coercivity on the completion in the weighted energy norm. Lax–Milgram therefore gives a unique weak Dirichlet solution.

The boundary degeneracy does not create a regularity gap in this construction. Rotation difference quotients commute with the principal part; they only differentiate the bounded trigonometric potential. Every angular energy norm is consequently polynomial in \(1+\lambda\). On a boundary annulus, the equation solves for \(h_{rr}\), whose coefficient is strictly positive. Repeated differentiation gives all normal derivatives and a smooth boundary flux, with polynomial parameter bounds. No step divides by the vanishing angular coefficient. Smooth parameter dependence follows first by differentiating the coercive resolvent and then using these same regularity estimates.

Outside the circle, use radial time \(t=\log(r/r_c)\). The angular wave coefficient is
\[
a(t)=\frac{3r^2-\varepsilon}{r^2+\varepsilon}\ge0,
\qquad a'(t)>0.
\]
The equation for \(H\) has the form
\[
H_{tt}-a(t)H_{\theta\theta}-b(t)H_t-k^2r^2U(t,\theta)H=F(t),
\tag{9}
\]
with bounded \(b,U\). Let
\[
M(t)=1+kr,\qquad
\mathsf B(t)=M(t)^2-a(t)\partial_\theta^2.
\]
For angular derivative order \(m\), use the energy
\[
E_m^2=\|\partial_\theta^mH\|_{L^2}^2
+\|\mathsf B^{-1/2}\partial_\theta^mH_t\|_{L^2}^2.
\tag{10}
\]
It stays nondegenerate at the initial sonic circle because \(M\ge1\). Differentiating \(\mathsf B^{-1}\) gives the favorable term
\[
-\langle\mathsf B^{-1}v,\mathsf B_t\mathsf B^{-1}v\rangle\le0,
\]
since both \(a'\) and \((M^2)'\) are nonnegative. The remaining principal terms cancel, while the potential costs at most \(C M E_m\), since \(k^2r^2/M\le M\). Angular commutators are triangular. Thus all fixed derivative orders share growth bounded by
\[
\exp\left(C\int_0^t(1+kr(s))\,ds\right)
=\left(\frac r{r_c}\right)^C e^{Ck(r-r_c)},
\tag{11}
\]
with only additional polynomial losses for higher derivatives. Fourier Galerkin approximation and these estimates give smooth exterior evolution. Its boundary data are the zero displacement and smooth flux from the interior problem. Solving for the radial second derivative shows that all jets agree across the circle.

Differentiated equations give the required parameter estimates. In scaled coordinates, the logarithmic derivative is
\[
\varepsilon\partial_\varepsilon
=\lambda\partial_\lambda-\frac12X\cdot\partial_X.
\]
The parameter commutators have lower parameter order and the same potential size, so they add polynomial losses without changing the exponential constant. The complete result from [the real-inverse proof](tangential-real-inverse.md) is an exact mode solution \(S_k\), smooth for positive parameter on a fixed real ball, satisfying
\[
\sup_{|x|\le R}
|\partial_x^\alpha\partial_\varepsilon^nS_k(x,\varepsilon)|
\le C_{\alpha,n}\varepsilon^{-N_{\alpha,n}}
(1+k)^{N_{\alpha,n}}e^{C_H kR},
\quad 0<\varepsilon\le\varepsilon_*.
\tag{12}
\]
The constant \(C_H\) is independent of derivative order. The source amplitude scales all these bounds linearly.

## Exact frequency gluing

Rotate \(J_k,S_k\) for each nonzero Fourier vector as in (5), and denote the resulting normal functions by \(J_\xi,S_\xi\). Define, for \(\varepsilon>0\),
\[
\begin{aligned}
P(x,y,\varepsilon)=\frac{g_0}{12}
+\sum_{\xi\ne0}g_\xi e^{i\xi\cdot y}
\bigl[&\chi(|\xi|^2\varepsilon)J_\xi(x,\varepsilon)\\
&+(1-\chi(|\xi|^2\varepsilon))S_\xi(x,\varepsilon)\bigr].
\end{aligned}
\tag{13}
\]
Both mode functions solve the same forced equation. The cutoff depends only on the parameter, and (1) has no parameter derivative. Thus (13) solves (4) exactly wherever the series and its spatial derivatives converge.

Choose a smaller tangential strip width \(a'>0\) and a fixed normal radius \(R>0\) such that
\[
a'+\max(C_L,C_H)R<a.
\tag{14}
\]
Equations (6) and (12) then imply absolute convergence of every differentiated Fourier series on compact positive parameter intervals. They also prove holomorphy in \(|\operatorname{Im}y|<a'\).

The low-frequency part extends smoothly to zero on the entire fixed ball by dominated convergence: every mixed derivative is bounded by a summable polynomial in \(|\xi|\) times
\(e^{-[a-a'-C_LR]|\xi|}\). Its derivatives at zero are exactly those of the normalized mode functions, since the cutoff is constant near zero for each fixed mode.

For the high-frequency part and every mixed derivative, the support satisfies
\[
|\xi|\ge\sqrt{d/\varepsilon}.
\]
Using (12), the exponential Fourier decay, and the elementary two-dimensional lattice tail estimate gives
\[
\sup_{|x|\le R,\ |\operatorname{Im}y|\le a'}
|\partial_x^\alpha\partial_y^\gamma\partial_\varepsilon^nP_{\rm high}|
\le C\varepsilon^{-N}e^{-c/\sqrt\varepsilon}.
\tag{15}
\]
This is flat at zero for every derivative order, uniformly on the fixed normal ball. Set the high-frequency part equal to zero at zero. It is then jointly smooth there and changes none of the normalized formal jets.

The zero-parameter equation follows by continuity from (4). Reality follows by taking conjugate paired modes; the operator and both mode constructions have real coefficients. This proves the theorem.

## Consequence for the local geometric route

The mixed-type circle is not a linear obstruction to a smooth fixed-real-domain tube for analytic tangential forcing. Nor do the positive complex-domain resonances obstruct such a family: the real inverse is not required to extend holomorphically through a fixed complex normal polydisc.

The constructed family can be viewed as a smooth realization of the normalized formal reciprocal variation \(\delta w=q^3P\). Its boundedness on smaller fixed real compact sets permits a uniformly small first-order variation of the positive unit in \(w=q(1+\tau q^2P)\). This observation concerns a linear variation only. Establishing a nonlinear fixed-source family still requires an argument that controls the derivative losses and nonlinear corrections; the present construction does not supply that argument.
