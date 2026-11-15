# General normal source and the remaining inverse estimate

Date: 2026-11-15. The fixed-real-domain linear construction extends to sources that are smooth in the normal variables and analytic in the periodic tangential variables. Normal analyticity is not needed: a cutoff in the combined normal and tangential Fourier frequency controls the normalized low branch, while the complementary real inverse is summed using rapid normal Fourier decay.

The resulting right inverse is continuous in the corresponding smooth normal topology and realizes the forced parameter jet at zero. A stronger uniform finite-loss estimate for the complete inverse is not proved. There is also a rigorous obstruction to any ordinary isotropic finite-loss estimate that counts one parameter derivative as one spatial derivative. The right inverse for the nonlinear, nonradial principal operator remains a separate problem.

This is a new exploration derivation awaiting separate review. The main supporting notes are [the plane-wave low estimate](tangential-plane-wave-low.md), [the general-source high estimate](tangential-source-estimate.md), [the exterior estimate and perturbation condition](tangential-exterior-tame.md), and [the formal jet obstruction](tangential-jet-loss.md). The normal-analytic special case, with a single analytic input norm, is recorded in [tangential-analytic-source.md](tangential-analytic-source.md).

## Source class and fixed-domain result

The operator is
\[
\mathcal L_\varepsilon
=12+12x\cdot\partial_x
+A_\varepsilon:(D_x^2+D_y^2),
\qquad
A_\varepsilon=(\varepsilon-3|x|^2)I+4xx^\top,
\tag{1}
\]
with \(x\in\mathbb R^2\), \(y\in\mathbb T^2\), and \(\varepsilon\ge0\).

Take a source \(f(x,y,\varepsilon)\) smooth in \((x,\varepsilon)\) on a normal neighborhood and the closed parameter interval, with values holomorphic in a fixed tangential strip. Multiply by a fixed smooth normal cutoff equal to one on the ball where the equation is required. Denote this compactly supported normal extension by the same letter and write
\[
f(x,y,\varepsilon)
=\sum_{\xi\in\mathbb Z^2}\int_{\mathbb R^2}
\widehat f(\eta,\xi,\varepsilon)
e^{i\eta\cdot x+i\xi\cdot y}\,d\eta.
\tag{2}
\]
The Fourier-transform normalization is absorbed into \(\widehat f\). Put
\[
K=(1+|\eta|^2+|\xi|^2)^{1/2},\qquad
\|f\|_{s,a}
=\sum_\xi e^{a|\xi|}\int K^s|\widehat f(\eta,\xi)|\,d\eta.
\tag{3}
\]
Assume \(\sup_{0\le\varepsilon\le\varepsilon_*}\|\partial_\varepsilon^jf\|_{s,a}<\infty\) for all nonnegative integers \(j,s\), for some \(a>0\). Smooth compact normal dependence and tangential holomorphy with uniform smooth-normal bounds imply this condition after decreasing the tangential strip once.

**Proposition.** For sufficiently small fixed \(R>0\) and \(\varepsilon_*>0\), there is a linear choice
\[
P=\mathscr R f
\in C^\infty\bigl(\overline B_R\times\mathbb T^2\times[0,\varepsilon_*]\bigr)
\]
satisfying
\[
\mathcal L_\varepsilon P=f
\quad\text{on }B_R,\qquad 0\le\varepsilon\le\varepsilon_*.
\tag{4}
\]
The output remains holomorphic in any fixed smaller tangential strip allowed by the estimates below. Every normal and parameter Taylor coefficient at \(x=0,\varepsilon=0\) is the forced formal coefficient. Real input has a real output.

The map is continuous in the Fréchet topology defined by (3) and the output smooth seminorms. More precisely, for every \(\alpha,\gamma,n\) there is a finite input index \(s_{\alpha,\gamma,n}\) such that
\[
\sup_{\varepsilon,x,\ |\operatorname{Im}y|\le a'}
|\partial_x^\alpha\partial_y^\gamma\partial_\varepsilon^n\mathscr Rf|
\le C_{\alpha,\gamma,n}
\sum_{j=0}^n\sup_\varepsilon
\|\partial_\varepsilon^jf\|_{s_{\alpha,\gamma,n},a}.
\tag{5}
\]
No bound of the form \(s_{\alpha,\gamma,n}\le |\alpha|+|\gamma|+2n+d\), with one fixed \(d\), is asserted for the complete inverse.

## Normal plane wave and fixed low-frequency loss

For each \((\eta,\xi)\), rotate the normal coordinates so \(\xi\) points along the first axis; the coefficients are rotationally covariant. Set
\[
X=Kx,\qquad \lambda=K^2\varepsilon,\qquad
\beta=\eta/K,\qquad \nu=|\xi|^2/K^2.
\]
Then \(|\beta|\le1\), \(0\le\nu\le1\), and the scaled normal source is \(e^{i\beta\cdot X}\). The normalized analytic germ is uniform on these compact parameter sets for \(0\le\lambda\le\lambda_1\), where \(\lambda_1>0\) is fixed and small.

The improved low-frequency estimate is
\[
\boxed{\quad
\sup_{|x|\le R}
|\partial_x^\alpha\partial_\varepsilon^nJ_{\eta,\xi}(x,\varepsilon)|
\le C_{\alpha,n,R}
K^{|\alpha|+2n+2}e^{C_L|\xi|R},
\quad K^2\varepsilon\le\lambda_1.
\quad}
\tag{6}
\]
Both the additional polynomial degree two and the exponential constant \(C_L\) are independent of derivative order. Normal frequency does not enter the exponential.

The estimate follows from a weighted angular equation. In scaled polar coordinates, put \(Q=\rho^2+\lambda\) and
\[
W_{j,n}=\rho^{-j}\partial_\theta^j\partial_\lambda^np,
\qquad
m_j^2=\frac{j^2}{\rho^2}+\frac{8j+12}{Q}+\nu.
\]
The angular speed and \(m_j^2\) decrease in \(\rho\), while radial damping is positive. The energy growth rate is \(C\sqrt\nu\), independent of \(j,n\). Angular commutators carry \(\rho^{-\ell}\), and each parameter commutator has compensating decay. The induction gives
\[
E_{j,n}(\rho)\le C_{j,n}(1+\rho)e^{C\sqrt\nu\rho},
\]
and all Cartesian and parameter derivatives are bounded by \(C_{\alpha,n}(1+\rho)^2e^{C\sqrt\nu\rho}\). Rescaling gives (6). The complete equation and derivative recovery are in [tangential-plane-wave-low.md](tangential-plane-wave-low.md).

Choose \(0<d<D<\lambda_1\) and a smooth cutoff \(\chi\), equal to one on \([0,d]\) and zero on \([D,\infty)\). Differentiation of \(\chi(K^2\varepsilon)\) preserves the exponent in (6). Thus the low-frequency part satisfies the explicit estimate
\[
\sup_{\varepsilon,x,\ |\operatorname{Im}y|\le a'}
|\partial_x^\alpha\partial_y^\gamma\partial_\varepsilon^nP_{\rm low}|
\le C_{\alpha,\gamma,n}
\sum_{j=0}^n\sup_\varepsilon
\|\partial_\varepsilon^jf\|_{|\alpha|+|\gamma|+2n+2,a},
\tag{7}
\]
provided \(a'+C_LR<a\). This is a fixed loss of two in the Fourier Wiener scale with parameter derivative weight two.

## High frequency and smooth matching

Let \(S_{\eta,\xi}\) be the real inverse applied to the normal plane wave \(e^{i\eta\cdot x}\) in tangential mode \(\xi\). The source-dependent estimates of the next section imply, for every fixed mixed derivative, finite exponents \(A,B\) such that
\[
\sup_{|x|\le R}
|\partial_x^\alpha\partial_\varepsilon^nS_{\eta,\xi}(x,\varepsilon)|
\le C\varepsilon^{-A}K^B e^{6|\xi|R}.
\tag{8}
\]
The exponents can depend on \(\alpha,n\); the exponential constant does not. This is sufficient for smooth existence, even without a uniform finite-loss bound.

Define the exact right inverse for positive parameter by
\[
\begin{aligned}
\mathscr Rf
=\sum_\xi\int\widehat f(\eta,\xi,\varepsilon)e^{i\xi\cdot y}
\bigl[&\chi(K^2\varepsilon)J_{\eta,\xi}(x,\varepsilon)\\
&+(1-\chi(K^2\varepsilon))S_{\eta,\xi}(x,\varepsilon)\bigr]\,d\eta.
\end{aligned}
\tag{9}
\]
Both normal mode functions have the same source \(e^{i\eta\cdot x}\), so (9) solves (4). Parameter cutoffs preserve exactness because the equation has no parameter derivative.

Fix \(a'>0\) and \(R>0\) so that
\[
a'+\max(C_L,6)R<a.
\tag{10}
\]
The low part and all its derivatives extend continuously to zero by (7) and dominated convergence. For each fixed frequency, its cutoff is identically one near zero. Its Taylor coefficients are therefore the normalized coefficients integrated against the source Fourier transform.

Every derivative of the high part is supported where \(K^2\varepsilon\ge d\). After absorbing all cutoff and tangential derivative factors into \(B\), use
\[
\varepsilon^{-A}\le d^{-A}K^{2A},\qquad
K^{-2L}\le d^{-L}\varepsilon^L
\quad\text{on this support}.
\]
For every integer \(L\ge0\), equation (8) gives
\[
\sup_{x,\ |\operatorname{Im}y|\le a'}
|\partial_x^\alpha\partial_y^\gamma\partial_\varepsilon^nP_{\rm high}|
\le C_L\varepsilon^L
\sum_{j=0}^n\sup_\varepsilon
\|\partial_\varepsilon^jf\|_{B+2A+2L,a}.
\tag{11}
\]
Thus the high part is flat at zero in every output seminorm. Smooth normal Fourier decay, rather than exponential normal Fourier decay, suffices. Setting this part equal to zero at zero proves the proposition and (5). Equation (4) at zero follows by continuity. The construction is linear once the normal extension and cutoff are fixed.

## What the high inverse loses

The chosen high inverse solves a coercive weighted Dirichlet problem inside the sonic circle and propagates its boundary flux outward. For arbitrary normal source \(f_\xi(x)\), set
\[
\kappa_{\varepsilon,\xi}=(\varepsilon^{-1}+|\xi|^2)^{1/2},
\qquad
\|u\|_{H^m_\kappa}^2
=\sum_{|\alpha|\le m}\kappa^{-2|\alpha|}\|\partial_x^\alpha u\|_{L^2(B_R)}^2.
\]
The proved estimate is
\[
\boxed{\quad
\|S_{\varepsilon,\xi}f_\xi\|_{H^m_\kappa}
\le C_m\varepsilon^{-N_m}e^{6|\xi|R}
\|f_\xi\|_{H^{m+2}_\kappa}.
\quad}
\tag{12}
\]
The normal Sobolev loss is the fixed integer two. There is no extra power of the tangential frequency depending on \(m\) outside the displayed semiclassical norms. The powers \(N_m\) of \(\varepsilon^{-1}\), however, have not been made uniform in \(m\).

The inner estimate uses the nonnegative potential \(V=A_{11}\) and
\[
|\partial_\theta V|^2\le\frac{16}{3}V.
\]
This makes the first angular commutator cost only \(\sqrt{1+\lambda}\), while higher angular commutators are absorbed by semiclassical derivative weights. A trace estimate costs two source derivatives; all normal boundary derivatives follow by solving for the radial second derivative, whose coefficient does not vanish. See [tangential-source-estimate.md](tangential-source-estimate.md).

At fixed positive parameter, (12) also gives the analytic tangential-scale bound
\[
\|Sf\|_{a-6R,m,\varepsilon}
\le C_m\varepsilon^{-N_m}\|f\|_{a,m+2,\varepsilon},
\qquad
\|f\|_{a,m,\varepsilon}
=\sum_\xi e^{a|\xi|}\|f_\xi\|_{H^m_{\kappa_{\varepsilon,\xi}}}.
\tag{13}
\]
Parameter differentiation has also been estimated in scaled variables. If \(Z=\lambda\partial_\lambda\), \(M_0=\sqrt{1+\lambda}\), and \(L\) is the scaled outer radius, then
\[
\|Z^nh\|_{H^m_{M_0}(B_L)}
\le C_{mn}(1+L)^{N_{mn}}(1+\lambda)^{n/2}
e^{6\sqrt\lambda L}
\sum_{j=0}^n\|Z^jf\|_{H^{m+2}_{M_0}(B_L)}.
\tag{14}
\]
The additional parameter-frequency degree depends on \(n\), not on \(m\). Conversion to physical parameter derivatives includes the dilation of the source and the powers of \(\varepsilon^{-1}\); these cannot be omitted. Equations (12)–(14) justify (8), but do not prove a fixed finite parabolic loss for the complete cutoff inverse uniformly through zero.

## Unavoidable parameter derivative count

An ordinary isotropic tame estimate is impossible for any right-inverse selection that is jointly smooth through zero. For the source \(e^{iky_1}\), formal uniqueness forces
\[
\partial_\varepsilon^nP(0,y,0)
=n!c_n k^{2n}e^{iky_1},\qquad c_n>0.
\tag{15}
\]
If an estimate of the form
\[
\|\mathscr Rf\|_{C^s_{x,y,\varepsilon}}
\le C_s\|f\|_{C^{s+d}_{x,y,\varepsilon}}
\]
held with one finite \(d\), choose \(s>d\) and the displayed source. The left side is at least a fixed positive multiple of \(k^{2s}\), while the right side is \(O(k^{s+d})\), a contradiction as \(k\to\infty\). Scaling the source down preserves the contradiction, so restricting to a small low-order source neighborhood does not repair the estimate. Counting \(\partial_\varepsilon\) as order two avoids this particular obstruction; it does not prove the corresponding estimate.

The canonical analytic selection has another, narrower limitation. For a normal-only source \(\cos(Nx_1)\), its core is
\[
\frac{8I_2(N\sqrt\varepsilon)}{(N\sqrt\varepsilon)^4}
-\frac1{N^2\varepsilon},
\]
with removable value \(1/12\) at zero. It grows exponentially in \(N\sqrt\varepsilon\). Therefore that canonical selection has no fixed finite-normal-derivative estimate at a fixed positive parameter. This does not exclude alternative smooth selections: the combined-frequency cutoff in (9) switches away before the large argument is reached. The exact recurrence and the scope of both obstructions are in [tangential-jet-loss.md](tangential-jet-loss.md).

## Principal perturbation and nonlinear boundary

The later [nonlinear principal analysis](nonlinear-inverse-boundary.md) derives an admissible reciprocal perturbation for which the full sonic surface and the normal-block sonic surface separate. It shows why the current mixed regularity class cannot repair that mismatch by ordinary coordinate flattening. The base inverse below remains valid; its automatic nonlinear extension is not justified.

The normal-smooth source class now survives application of the base inverse; the earlier need for a fixed normal analytic input domain has been removed. Three further issues remain before a nonlinear correction theorem follows.

* The full cutoff inverse has the Fréchet estimate (5), but a uniform finite-loss estimate in a specified parabolic or weighted scale is not proved. The high part still uses order-dependent powers of \(\varepsilon^{-1}\).
* The tangential analytic estimate consumes a fixed width \(6R\), or \(C_LR\) for the low branch. This is not an estimate with an arbitrarily small radius loss and a displayed power of that loss. Repeated iteration on one fixed analytic strip is therefore not justified by the current bounds.
* Only the base radial principal operator has the full inverse constructed here. A Newton or Nash–Moser argument would require compatible right inverses for its coefficient perturbations, with controlled dependence on those coefficients.

There are explicit sufficient exterior structure conditions, but they are not consequences of generic coefficient smallness. For
\[
\mathscr A=-\partial_\theta(a(t,\theta)\partial_\theta),
\qquad B=M^2+\mathscr A,
\]
the weak energy survives if \(a\ge0\) and \(B_t\ge-\gamma B\) as forms. A common simple-zero factorization \(a=t\alpha\), \(\alpha>0\), together with relative angular derivative bounds controls principal commutators. Mixed normal-angular terms require the corresponding form inequality
\(B_t+2[\mathscr C,B]\ge-\gamma B\), with \(\mathscr C=c\partial_\theta+c_\theta/2\). An inner coercive problem and a compatible sonic surface are also required.

The need for structure is real. The arbitrarily small perturbation
\[
u_{tt}-t u_{\theta\theta}=0
\quad\longmapsto\quad
u_{tt}-(t-\delta)u_{\theta\theta}=0
\]
creates an elliptic interval adjacent to the original initial surface. Smooth initial velocity with Fourier coefficients \(e^{-\sqrt n}\) produces coefficients growing at least like \(e^{-\sqrt n}\sinh(cn t)/n\) there, which do not define a distribution for positive time. This obstructs arbitrary-data Cauchy propagation from the old surface. It does not prove nonexistence of a forced solution after changing the surface or the data. The full calculation and the structured energy condition are in [tangential-exterior-tame.md](tangential-exterior-tame.md).

The present batch therefore supplies a general-source base right inverse and a precise derivative count, while leaving the uniform parabolic tame estimate and coefficient-perturbed inverse as the concrete remaining requirements for a nonlinear fixed-source tube.
