# Analytic continuation through the nonlinear exterior

Analytic Cauchy data prescribed at \(r_0\ge\sqrt\varepsilon\) extend through a fixed small annulus \(r_0\le r\le R\) for the exact scalar equation below, provided their weighted jet norm and the analytic source norm have fixed bounds. The radius \(R\) depends on these bounds and the available analytic strips, and can be chosen independently of \(\varepsilon>0\). The proof combines an exact radial noncharacteristic identity with damped weighted-jet energies. Normal principal perturbations cost \(O(R^4)\) of angular analytic radius, and tangential derivatives cost \(O(R)\) of tangential analytic radius.

This is an annular continuation result with explicit initial-data and source hypotheses. It does not construct an inner bridge to the Cauchy surface, give a uniform analytic radius at parameter zero, or establish the global geometric claim. This new derivation awaits independent review.

## Exact scalar equation

Write \(q=r^2+\varepsilon\), \(x=r(\cos\theta,\sin\theta)\), and

\[
L_\varepsilon H=12H+12x\cdot\partial_xH
+\bigl[(\varepsilon-3r^2)I+4xx^\top\bigr]:
\bigl(D_x^2H+D_y^2H\bigr).
\]

Set \(f=4\sigma\). The equation considered here is

\[
f=L_\varepsilon H+\Delta(qE)
+16\det\operatorname{Hess}_{\mathbb C}(q^2H),
\qquad
E=\frac{e^{-q^2H}-1+q^2H}{q^2}.
\tag{A}
\]

The quotient defining \(E\) is interpreted by its entire power series. Multiplying (A) by \(r^2/q\) gives the normalized source \(F=(r^2/q)f\). The normalized nonlinear remainder is

\[
\mathcal N=r^4\mathcal A(J_r^2H,r,\tau,\theta),
\qquad \tau=\varepsilon/r^2\in[0,1],
\tag{B}
\]

where \(\mathcal A\) is analytic on bounded weighted-jet sets and

\[
J_r^2H=(H,H_t,H_\theta,rD_yH,H_{tt},H_{t\theta},H_{\theta\theta},
rD_yH_t,rD_yH_\theta,r^2D_y^2H).
\]

To verify the factor \(r^4\), use \(q=r^2(1+\tau)\). Each of the weighted fields \(D_t,D_\theta,rD_y\) preserves the radial order of \(q^2H\), so its derivatives through order two are \(r^4\) times weighted-jet expressions. Two physical spatial derivatives then give \(\operatorname{Hess}_{\mathbb C}(q^2H)=r^2\) times such an expression, and the determinant has the factor \(r^4\). More explicitly, with the entire function \(\varphi(z)=(e^{-z}-1+z)/z^2\),

\[
qE=q^3H^2\varphi(q^2H)
=r^6(1+\tau)^3H^2\varphi\bigl(r^4(1+\tau)^2H\bigr).
\]

Applying two physical spatial derivatives gives \(\Delta(qE)=r^4\) times an analytic expression in \(J_r^2H\). Powers of \(1+\tau\) and their inverses remain uniformly analytic and bounded on a neighborhood of \([0,1]\). These identities control the lower nonlinear terms and explicit angular dependence as well as the principal coefficients.

The equation is exactly affine in \(H_{tt}\). If \(e=(\cos\theta,\sin\theta)^\top\), write

\[
\operatorname{Hess}_{\mathbb C}(q^2H)
=M+\frac{q^2}{4r^2}H_{tt}ee^\top,
\]

where \(M\) contains no \(H_{tt}\). The rank-one determinant identity and

\[
\partial_H(qE)=q(1-e^{-q^2H})
\]

show that the normalized radial coefficient is

\[
D=1+(1-e^{-q^2H})+4q\,e^\top\operatorname{cof}(M)e.
\tag{C}
\]

It is independent of \(H_{tt}\). On a bounded analytic set of the other weighted jets, \(M=O(r^2)\) and \(D=1+O(r^4)\). Thus \(D^{-1}\) is an analytic Banach-algebra inverse once the corresponding bound \(C_BR^4<1/2\) holds. This is the exact radial noncharacteristic condition used in the construction.

## Normalized equation

Put

\[
t=\log(r/r_0),\qquad s=r^2/\varepsilon,\qquad r_0\ge\sqrt\varepsilon.
\]

The normalized base equation is

\[
H_{tt}+bH_t+cH-aH_{\theta\theta}
+r^2B_0(t,\theta):D_y^2H=F,
\]

where

\[
b=\frac{8s}{s+1},\qquad
c=\frac{12s}{s+1},\qquad
a=\frac{3s-1}{s+1}.
\]

Here \(1\le a<3\), \(4\le b<8\), and \(6\le c<12\). The normal angle \(\theta\) and the tangential variable \(y\) are periodic. A perturbation is permitted to contain

\[
\alpha H_{tt}+\alpha_\theta H_{\theta\theta}
+2\gamma H_{t\theta}
+r^6B_1:D_y^2H
+2\eta\cdot D_yH_t
+2\zeta\cdot D_yH_\theta
+\mathcal R_{\mathrm{low}}H.
\tag{1}
\]

Assume \(\|\alpha\|<1/2\) in the coefficient Banach algebra, so that the coefficient of \(H_{tt}\) can be divided out. After this division, assume

\[
\|\alpha_\theta\|+\|\gamma\|\le C_Mr^4,
\qquad \|B_1\|\le C_M,
\qquad \|\eta\|+\|\zeta\|\le C_Mr^5,
\tag{2}
\]

and suppose that \(\mathcal R_{\mathrm{low}}\), expressed against the variables \(H,H_t,H_\theta,rD_yH\), has coefficient norm at most \(C_Mr^4\). The same bounds, up to changing \(C_M\), are required for the explicit spatial coefficient derivatives needed in the jet equation.

Every norm in (2) is an analytic coefficient norm on a common complex strip, not a pointwise real-domain norm. For (A), these bounds follow from (B) and (C) on a bounded weighted-jet set: the unnormalized real principal perturbation is \(O(r^6)\), which becomes \(O(r^4)\) in normal-normal entries, \(O(r^5)\) in mixed normal-tangential entries, and \(O(r^6)\) in tangential-tangential entries after radial normalization. The lower-order linearization and explicit angular derivatives have the same \(r^4\) factor in weighted variables. The scalar base coefficients \(a,b,c\) are functions of \(t\) alone, and \(\|B_0\|\) is uniformly bounded in the relevant analytic strip.

## Mode energy

For Fourier indices \((\ell,k)\) in \((\theta,y)\), set \(\nu=r|k|\). Without the \(y\)-derivative term, the energy

\[
e_0^2=|H_t|^2+
\bigl(a\ell^2+c+2b\bigr)|H|^2
+4\operatorname{Re}(H\overline{H_t})
\]

has a uniformly negative derivative. In fact, the mixed term cancels and

\[
(e_0^2)_t
=-(2b-4)|H_t|^2
+(a_t-4a)\ell^2|H|^2
+(c_t+2b_t-4c)|H|^2.
\]

For \(s\ge1\), these coefficients give a fixed decay rate after comparison with \(e_0^2\). Add the tangential frequency mass and define

\[
e_{\ell,k}^2=e_0^2+\nu^2|H|^2.
\]

There are constants independent of \(\varepsilon,r,\ell,k\) such that

\[
e_{\ell,k}^2\asymp
|H_t|^2+(1+\ell^2+\nu^2)|H|^2.
\tag{3}
\]

The added mass contributes at most \(C\nu e_{\ell,k}\) to the differential inequality for \(e_{\ell,k}\). A forcing term contributes at most a constant times its absolute value. Thus the base angular evolution has no analytic-radius cost, while its tangential contribution has size \(r|k|\).

The useful principal estimates following from (3) are

\[
\begin{aligned}
|\ell|^2|H|&\le C|\ell|e_{\ell,k},\\
|\ell|\,|k|\,|H|&\le C|k|e_{\ell,k},\\
r^2|k|^2|H|&\le Cr|k|e_{\ell,k},\\
|k|\,|H_t|&\le C|k|e_{\ell,k}.
\end{aligned}
\tag{4}
\]

In particular, a mixed \(\theta,y\) term is assigned to the tangential radius budget. It need not be estimated as an angular derivative of \(rD_yH\), which would give an unnecessarily larger angular cost.

## Separate analytic radius

Use the Fourier Wiener norm

\[
\mathcal E_{\sigma,\rho}(t)
=\sum_{\ell,k}e^{\sigma|\ell|+\rho|k|_1}e_{\ell,k}(t).
\]

Let \(\mathcal E_\theta\) and \(\mathcal E_y\) denote the same sums with an extra factor \(|\ell|\) and \(|k|_1\), respectively. The coefficient norm is the corresponding weighted \(\ell^1\) norm of its Fourier coefficients, so multiplication obeys the convolution algebra inequality.

Using (2) and (4), the perturbed equation satisfies

\[
\begin{split}
\frac{d^+}{dt}\mathcal E_{\sigma(t),\rho(t)}
\le{}&-\gamma\mathcal E
+\bigl[\sigma'+C_Mr^4\bigr]\mathcal E_\theta\\
&+\bigl[\rho'+C_M(r+r^5)\bigr]\mathcal E_y
+C_Mr^4\mathcal E+C\|F\|_{\sigma,\rho}.
\end{split}
\tag{5}
\]

The \(r^5\) term includes both the \(r^6D_y^2H\) remainder and the mixed \(t,y\) and \(\theta,y\) derivatives. Constants absorb the choice of vector norm for \(k\).

Enlarging \(C_M\) to retain a strict margin, choose

\[
\sigma'=-C_Mr^4,
\qquad
\rho'=-C_M(r+r^5).
\tag{6}
\]

Then the total losses between \(r_0\) and \(R\) are bounded by

\[
\sigma(0)-\sigma(T)
\le\frac{C_M}{4}(R^4-r_0^4),
\]

and

\[
\rho(0)-\rho(T)
\le C_M\left[R-r_0+\frac{R^5-r_0^5}{5}\right].
\tag{7}
\]

For \(C_MR^4\le\gamma/2\), the lower-order remainder is absorbed by damping, giving

\[
\mathcal E(t)
\le e^{-\gamma t/2}\mathcal E(0)
+C\int_0^t e^{-\gamma(t-\tau)/2}
\|F(\tau)\|_{\sigma(\tau),\rho(\tau)}\,d\tau.
\tag{8}
\]

Neither (7) nor (8) has a logarithmically growing loss as \(\varepsilon\to0\). There is no square-root loss from the normal perturbation because the exterior begins where \(a\ge1\), and that perturbation is estimated linearly against the base angular energy.

## Closed weighted jet energy

For the fully nonlinear equation, use (B) and (C) to solve first for the exact radial normal form

\[
H_{tt}+bH_t+cH-aH_{\theta\theta}
+r^2B_0:D_y^2H=F+\mathcal R(J_r'H,f),
\]

where \(J_r'H\) omits \(H_{tt}\) and \(\mathcal R\) is an analytic map with \(\|\mathcal R\|\le C_Br^4(1+N)\) on the bounded state set below. Estimate this remainder as forcing against the fixed radial energy; its coefficient time derivatives are never taken. This avoids introducing an uncontrolled third derivative through the coefficient energy.

The closed jet energy uses

\[
Z=(H,H_\theta,rD_yH).
\]

The energy of \(Z\) controls the weighted second spatial jets and mixed time-spatial jets. The remaining \(H_{tt}\) is recovered from (C). In particular, on the bootstrap set, the norm of \(J_r^2H\) is bounded by a fixed constant times the jet energy plus the source norm. There is no same-radius Cauchy derivative estimate hidden in this step: the extra derivatives are included in \(Z\) itself.

More precisely, \(N\) contains spatial derivatives of \(H\) through weighted degree two and spatial derivatives of \(H_t\) through weighted degree one. After solving pointwise for \(H_{tt}=\Phi(J_r'H,f)\), where \(J_r'H\) omits \(H_{tt}\), the nonlinear part of \(\Phi\) is bounded by \(r^4C_B\) on this state ball. One angular or weighted tangential differentiation of this map introduces at most one additional derivative of the controlled jet state. Thus the analytic estimate uses one radius derivative, not two derivatives of an uncontrolled scalar unknown.

In particular, the chain rule in the analytic Wiener algebra gives

\[
\|\partial_\theta\mathcal R\|
\le C_Br^4\bigl(\partial_\sigma N+1+N+\|f_\theta\|\bigr),
\]

and

\[
\|rD_y\mathcal R\|
\le C_Br^5\partial_\rho N
+C_Br^4\bigl(1+N+\|rD_yf\|\bigr).
\]

The \(H_\theta\) equation therefore has the forcing \(F_\theta+\partial_\theta\mathcal R\), together with the explicit base term involving \(\partial_\theta B_0\). The \(rD_yH\) equation has forcing \(rD_yF+rD_y\mathcal R\). Conjugation by multiplication by \(r\) replaces \(D_t\) by \(D_t-1\) in the radial base and gives the shifted damping coefficients below. This direct normal-form argument also applies after Fourier projection and requires no differentiation of an implicit radial coefficient.

The base damping survives the tangential jet weight. If \(V=rH_{y_j}\), its radial coefficients become

\[
B=b-2,\qquad C=c-b+1.
\]

With \(\eta=3/2\), the energy

\[
E_\eta=|V_t|^2+a|V_\theta|^2
+(C+\eta B)|V|^2
+2\eta\operatorname{Re}(V\overline{V_t})
\]

is uniformly coercive, since \(C+\eta B-\eta^2\ge15/4\). Its differentiated coefficients satisfy

\[
-2(B-\eta)\le-1,\qquad
a_t-3a\le-1,\qquad
C_t+\tfrac32B_t-3C\le-1.
\]

Adding \(r^2|k|^2|V|^2\) is handled as before. The \(H_\theta\) equation uses the original damping energy; explicit derivatives of the base \(B_0\) are assigned to the same tangential radius budget.

Let \(N\) be the sum of the analytic mode energies of \(H\), \(H_\theta\), and the components of \(rD_yH\), using \(\eta=2\) for the first two and \(\eta=3/2\) for the latter. The explicit angular derivative of the base \(B_0\) costs \(Cr\partial_\rho N\); all nonlinear explicit-coordinate terms are bounded by \(C_Br^4(1+N)\). The source norm needed here is that of \(f,f_\theta,rD_yf\), where \(f=4\sigma\); it also bounds the normalized source family because \(r^2/q\le1\) and this multiplier is independent of \(\theta,y\). With the radius rates in (6), the differentiated equations therefore give the closed inequality

\[
N'\le-\gamma N+C_Br^4(1+N)+C\mathcal S,
\tag{9}
\]

where \(\mathcal S\) bounds this source family in the analytic norm on the initial strips. The constants \(C,\gamma>0\) are fixed; \(C_B\) depends on a chosen bound for the weighted jet state and the fixed strip widths, but not on \(\varepsilon\).

## Annular continuation lemma

Assume that \(\sigma\) is analytic in all spatial variables on a neighborhood of the annulus under consideration, and that the source family \(f,f_\theta,rD_yf\), with \(f=4\sigma\), has norm at most \(\mathcal S\) on fixed initial strips of widths \(\sigma_0,\rho_0>0\). Prescribe compatible analytic Cauchy data \(\!H,H_t\) at \(r_0\ge\sqrt\varepsilon\), whose derived weighted jet energy is at most \(N_0\). Compatibility here means that the components of \(Z\) and their Cauchy values are the derivatives of the prescribed pair; the radial second derivative is determined by (C).

Choose

\[
B>2\left(N_0+\frac{C\mathcal S}{\gamma}+1\right).
\]

Increase \(C_B\), if necessary, to control the analytic nonlinear maps on the corresponding weighted-jet ball, the radial denominator, and all radius-loss coefficients. Choose \(R>0\) so small that

\[
C_BR^4<
\min\left\{\frac12,
\frac{\gamma B}{4(B+1)},2\sigma_0\right\},
\qquad
C_B\left(R+\frac{R^5}{5}\right)<\frac{\rho_0}{2}.
\tag{10}
\]

For every fixed \(\varepsilon>0\) with \(\sqrt\varepsilon\le r_0<R\), the Cauchy problem (A) has a unique analytic solution throughout \(r_0\le r\le R\) in the class obtained by continuation of these data. Its analytic strips can be taken as

\[
\sigma(r)=\sigma_0-\frac{C_B}{4}(r^4-r_0^4),
\qquad
\rho(r)=\rho_0-C_B\left[(r-r_0)+\frac{r^5-r_0^5}{5}\right].
\tag{11}
\]

Both remain greater than half their initial widths. The jet energy satisfies \(N<B\), and the radial coefficient remains within \(1/2\) of one. The radius \(R\) depends only on \(N_0,\mathcal S\), the initial strips, and the fixed equation, not on \(\varepsilon\).

To close the bootstrap, suppose \(N\le B\). Equations (9) and (10) imply

\[
N(t)\le N_0+\frac{B}{4}+\frac{C\mathcal S}{\gamma}<B.
\]

The analytic jet expression (B) and the radial inverse (C) consequently stay in the same bounded analytic set. This proves a strict improvement of the bootstrap, rather than only a conditional principal estimate.

## Construction and analytic continuation

There are two complementary ways to make the continuation step precise. For each fixed positive \(\varepsilon\), (C) solves the equation analytically for \(H_{tt}\). Introducing spatial derivatives as new unknowns reduces it to a finite first-order quasilinear system on analytic Banach spaces. The coefficient maps are analytic on the bounded jet ball, and the Cauchy estimate between nested strips gives the Lipschitz loss \(C/(p-p')\) required for local existence and uniqueness. Nishida states this theorem and its holomorphic-time version in Chapter III, Section 2, Theorem 2.1 and Remark 2.2, printed pages 64–65, and gives the derivative-variable reduction on pages 72–73 of [*Nonlinear Hyperbolic Equations and Related Topics in Fluid Dynamics*](https://bibliotheque.imo.universite-paris-saclay.fr/media/filer_public/bb/b2/bbb2303a-1e17-4807-a319-290a5b030b2f/n_nishida-102.pdf).

All coefficients and the source are holomorphic in a complex neighborhood of each real \(t\) when \(\varepsilon>0\) is fixed. The holomorphic-time version therefore supplies analytic radial dependence as well as analytic transverse dependence. It is not necessary to assume analytic dependence on \(\varepsilon\).

A Fourier-Galerkin construction gives the same solution while retaining the radius accounting explicitly. First solve the exact equation pointwise for its analytic radial normal form

\[
H_{tt}=\Phi(J_r'H,f),
\]

using (C). Only then let \(P_N\) be Fourier projection in \((\theta,y)\) and define

\[
(H_N)_{tt}=P_N\Phi(J_r'H_N,f).
\]

This is a finite analytic ODE with the projected Cauchy data. The coefficient maps in the differentiated normal form are evaluated at the virtual radial jet \(H_{tt}=\Phi(J_r'H_N,f)\), which satisfies the same analytic bound on the state ball. Projection is contractive in the analytic Wiener norm and commutes with spatial differentiation. The projected normal-form equations therefore retain the same damped base, the \(r^4\) nonlinear remainders, and the one-radius-derivative bounds for the differentiated state. The weighted-jet estimate and strict bootstrap hold uniformly in \(N\), so each projected solution continues to \(R\).

Reserve any fixed smaller positive strips than the lower bounds in (11). Uniform analytic bounds and Cauchy estimates on the reserved margin control all derivatives needed to pass to a subsequential limit. For fixed \(\varepsilon>0\), the interval \(0\le t\le\log(R/r_0)\) is finite; the projected normal form bounds the needed time derivatives there. The limit solves the exact normal form, hence (A), and has the prescribed data. Local analytic uniqueness identifies overlapping limits and the local Nishida solutions.

Equivalently, a finite endpoint of continuation would have a bounded jet state, positive reserved strip widths, and a radial denominator bounded away from zero. On slightly smaller strips the solution has a limit at that endpoint, and the local analytic theorem restarts it. The strict bootstrap therefore rules out a continuation endpoint before \(R\).

The Cauchy data and source bounds in the lemma are genuine hypotheses. The argument supplies the exterior annulus once they hold; it makes no assertion that an inner nonlinear bridge supplies such data.
