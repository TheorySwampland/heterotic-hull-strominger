# Source estimate for the real normal inverse

The zero-Dirichlet-core inverse from [tangential-real-inverse.md](tangential-real-inverse.md) extends linearly to an arbitrary smooth normal source. In semiclassical normal Sobolev norms it loses at most two derivatives, independently of the Sobolev order, and has no derivative-order-dependent power of the frequency parameter. The exponential tangential-frequency growth remains the same. This is an estimate for the chosen high-frequency inverse, not for the normalized analytic branch at zero parameter, and it is not a Nash–Moser theorem.

This quantitative extension is a new derivation awaiting independent review.

## Scaled estimate

Use the notation

\[
Q=1+|X|^2,\qquad A=(1-3|X|^2)I+4XX^\top,
\qquad \rho_0=1/\sqrt3,
\]

and let \(L\ge1\), \(\lambda\ge0\), and \(M_0=\sqrt{1+\lambda}\). The source problem is

\[
A:D^2h-\lambda A_{11}h=Q^3f(X)
\quad\text{on }B_L.
\tag{1}
\]

Choose the solution by imposing zero Dirichlet data on the sonic circle for the inner elliptic problem, then propagating its value and normal derivative to the exterior. For an integer \(m\ge0\), define

\[
\|v\|_{H^m_{M_0}(B_L)}^2
=\sum_{|\alpha|\le m}M_0^{-2|\alpha|}
\|\partial_X^\alpha v\|_{L^2(B_L)}^2.
\]

There are constants \(C_m,N_m\), independent of \(\lambda,L\), such that the resulting linear solution operator satisfies

\[
\|h\|_{H^m_{M_0}(B_L)}
\le C_m(1+L)^{N_m}e^{6\sqrt\lambda L}
\|f\|_{H^{m+2}_{M_0}(B_L)}.
\tag{2}
\]

The polynomial degree in \(\lambda\) outside the exponential is zero. The fixed loss of two normal derivatives is a sufficient bound from the boundary-flux estimate below; no optimality is asserted.

## Inner commutator estimate

On \(D=B_{\rho_0}\), put \(\mu=Q^{-3}\) and \(V=A_{11}\). The variational problem is

\[
B_\lambda(h,v)=-\int_D f\overline v,
\]

with the coercive form and weighted Hilbert domain defined in [the real inverse construction](tangential-real-inverse.md). Write its energy norm as

\[
\mathcal E_\lambda(v)^2
=\int_D\mu A\nabla v\cdot\overline{\nabla v}
+\lambda\int_D\mu V|v|^2.
\]

Radial Poincaré controls \(\|v\|_2\) by \(\mathcal E_\lambda(v)\), uniformly in \(\lambda\). The source therefore gives

\[
\mathcal E_\lambda(h)\le C\|f\|_2.
\]

The key improvement over an unweighted angular induction is

\[
V=1-3\rho^2+4\rho^2\cos^2\theta\ge0,
\qquad
|V_\theta|^2\le\frac{16}{3}V.
\tag{3}
\]

Consequently the first angular commutator obeys

\[
\left|\lambda\int_D\mu V_\theta u\overline v\right|
\le C M_0\mathcal E_\lambda(u)\mathcal E_\lambda(v).
\]

For an angular derivative of order \(\ell\ge2\), boundedness of \(\partial_\theta^\ell V\) gives instead

\[
\left|\lambda\int_D\mu(\partial_\theta^\ell V)u\overline v\right|
\le C_\ell M_0^2\mathcal E_\lambda(u)\mathcal E_\lambda(v).
\]

After weighting \(j\) angular derivatives by \(M_0^{-j}\), the first commutator costs a constant, and the \(\ell\)-th costs \(M_0^{2-\ell}\le1\). Rotation difference quotients and induction therefore give

\[
\sum_{j=0}^mM_0^{-j}\mathcal E_\lambda(\partial_\theta^jh)
\le C_m\sum_{j=0}^mM_0^{-j}
\|\partial_\theta^jf\|_{L^2(D)}.
\tag{4}
\]

The right side is bounded by \(C_m\|f\|_{H^m_{M_0}(D)}\). Multiplication by the bounded normal coordinates in \(\partial_\theta=X_1\partial_{X_2}-X_2\partial_{X_1}\) introduces no positive power of \(M_0\).

The full inner normal Sobolev bound has the same parameter uniformity. On a boundary annulus, solving the equation for \(h_{\rho\rho}\) reduces two radial derivatives to two angular derivatives, lower derivatives, and the source. Weighting the equation by \(M_0^{-2}\) absorbs the multiplier \(\lambda V\), because \(\lambda/M_0^2\le1\). Repeated radial differentiation preserves total differential order. Near the center, the principal matrix is uniformly elliptic; interior difference quotient estimates followed by the same scaling of the zeroth-order term give the Cartesian bound. Thus

\[
\|h\|_{H^m_{M_0}(D)}\le C_m\|f\|_{H^m_{M_0}(D)}.
\tag{5}
\]

## Boundary flux with two derivatives of loss

Let \(g(\theta)=h_\rho(\rho_0,\theta)\). On a fixed collar of the circle, set \(v_j=\partial_\rho\partial_\theta^jh\). Estimate (4) and the equation solved for the second radial derivative imply

\[
\|v_j\|_2\le C_j M_0^j\|f\|_{H^j_{M_0}(D)},
\qquad
\|\partial_\rho v_j\|_2
\le C_j M_0^{j+2}\|f\|_{H^{j+2}_{M_0}(D)}.
\]

The one-dimensional normal trace inequality, integrated in \(\theta\), gives

\[
\|v_j(\rho_0,\cdot)\|_2^2
\le C\|v_j\|_2
\bigl(\|v_j\|_2+\|\partial_\rho v_j\|_2\bigr).
\]

It follows that

\[
\sum_{j=0}^mM_0^{-j}\|\partial_\theta^jg\|_2
\le C_m M_0\|f\|_{H^{m+2}_{M_0}(D)}.
\tag{6}
\]

The factor \(M_0\) is canceled by the inverse mass in the exterior initial-velocity energy. This is the only derivative loss in (2).

## Exterior source estimate

Set \(t=\log(\rho/\rho_0)\), \(M(t)^2=1+\lambda\rho^2\), and use the negative-order energies from [tangential-real-inverse.md](tangential-real-inverse.md). The exterior source is now

\[
F(t,\theta)=\rho^2Q^2 f(\rho,\theta).
\]

Weighting the \(j\)-th angular energy by \(M(t)^{-j}\) is favorable under time differentiation because \(M\) is increasing. A differentiated potential term with at least one angular derivative carries the factor

\[
\frac{\lambda\rho^2}{M^{\ell+1}}\le1
\qquad(\ell\ge1).
\]

For each finite \(m\), this gives an angular energy inequality

\[
\mathscr E_m'
\le(6M+C_m)\mathscr E_m
+M^{-1}\|F\|_{H^m_{\theta,M}},
\tag{7}
\]

where \(C_m\) is independent of \(\lambda\). The exact Duhamel form, including a factorial weighting that makes the additional growth rate independent of \(m\), is recorded in [tangential-exterior-tame.md](tangential-exterior-tame.md). Either form suffices for (2), since \(e^{C_mt}=(\rho/\rho_0)^{C_m}\) is a polynomial factor in the final radius with exponent depending only on \(m\).

The initial displacement is zero, and the logarithmic radial velocity is \(h_t(0)=\rho_0g\). Since \(M(0)\) is comparable to \(M_0\), (6) bounds \(\mathscr E_m(0)\) uniformly in \(\lambda\) by the source norm of order \(m+2\).

The energy \(\mathscr E_m\) controls all derivatives of total normal order at most \(m\): displacement derivatives use up to \(m\) angular derivatives; a velocity derivative of total order at most \(m\) uses at most \(m-1\) angular derivatives, and its recovery therefore still uses only \(\mathscr E_m\). Two or more time derivatives are reduced by the equation, preserving total order. For example, after division by \(M_0^2\), the potential coefficient is bounded by \(\lambda\rho^2/M_0^2\le L^2\), independently of \(\lambda\).

Integrating these bounds in the exterior cylinder and changing to Cartesian coordinates costs only \(C_m(1+L)^{N_m}\). Angular source terms in the energy require at most \(m\) derivatives of \(f\); source terms from reducing time derivatives require at most \(m-2\). Cauchy–Schwarz in the finite time interval bounds the Duhamel integral by the corresponding Sobolev norm. Combining with (5) and (6) proves (2).

If displacement and velocity are both requested at angular order \(m\), rather than counting the velocity as one normal derivative, the same argument gives the safe source order \(m+3\). This is a different norm convention, not a loss growing with \(m\).

## Parameter derivative

For a smoothly parameter-dependent scaled source, use \(Z=\lambda\partial_\lambda\). In the inner variational equation the additional commutator is \(\lambda\mu V\), which is bounded by the energy form itself. Thus (4) extends to mixed angular and \(Z\) derivatives without a new power of \(\lambda\).

In the exterior, each parameter differentiation produces the same zeroth-order potential times a lower parameter derivative. The energy induction contributes a polynomial in \(\Omega\), where

\[
\Omega\le\log(L/\rho_0)+\sqrt\lambda L.
\]

For each fixed \(n\), one consequently obtains the concrete bound

\[
\|Z^nh\|_{H^m_{M_0}(B_L)}
\le C_{mn}(1+L)^{N_{mn}}(1+\lambda)^{n/2}
e^{6\sqrt\lambda L}
\sum_{j=0}^n\|Z^jf\|_{H^{m+2}_{M_0}(B_L)}.
\tag{8}
\]

The parameter-dependent polynomial degree may depend on \(n\), but not on the normal Sobolev order \(m\). Ordinary parameter smoothness follows first from coercive resolvent differentiation and then from the exterior Galerkin argument, as in the real inverse construction.

## Physical norm and tangential analytic scale

For \(0<\varepsilon\le\bar\varepsilon<R^2\), define

\[
\kappa_{\varepsilon,k}=\sqrt{\varepsilon^{-1}+k^2}.
\]

Under \(X=x/\sqrt\varepsilon\), the physical semiclassical derivative \(\kappa_{\varepsilon,k}^{-1}\partial_x\) is exactly \(M_0^{-1}\partial_X\). The solution \(P=Q^{-3}h\) therefore satisfies

\[
\|S_{\varepsilon,k}f\|_{H^m_{\kappa_{\varepsilon,k}}(B_R)}
\le C_m\varepsilon^{-N_m}e^{6|k|R}
\|f\|_{H^{m+2}_{\kappa_{\varepsilon,k}}(B_R)}.
\tag{9}
\]

The normal-volume scaling cancels between the two sides. Multiplication by \(Q^{-3}\) and the polynomial radius factor in (2) contribute only powers of \(\varepsilon^{-1}\). Formula (8), the dilation identity \(\varepsilon\partial_\varepsilon=Z-\tfrac12X\cdot\partial_X\), and parameter derivatives of the scaled source give analogous finite-order mixed estimates. In physical coordinates the dilation also differentiates the source; those source derivatives must be included rather than hidden in an operator constant.

For example, at fixed positive \(\varepsilon\), define the tangential Fourier norm

\[
\|f\|_{a,m,\varepsilon}
=\sum_k e^{a|k|}
\|f_k\|_{H^m_{\kappa_{\varepsilon,k}}(B_R)}.
\]

For \(a>6R\), the modewise inverse gives

\[
\|Sf\|_{a-6R,m,\varepsilon}
\le C_m\varepsilon^{-N_m}\|f\|_{a,m+2,\varepsilon}.
\tag{10}
\]

The same estimate holds for a two-dimensional tangential frequency lattice after orthogonal rotation of each mode. This is an explicit right-inverse estimate with fixed tangential analytic-width loss and fixed normal Sobolev loss. It does not assert boundedness on arbitrary smooth tangential Fourier data, normal analyticity of the high branch, or a finite-Sobolev estimate for the canonical low branch.

## Principal perturbation boundary

Generic absolute smallness of a nonradial principal perturbation does not preserve this proof. The exterior energy uses a nonnegative angular operator and a favorable derivative of its inverse. In the scalar model \(u_{tt}-t u_{\theta\theta}=0\), changing \(t\) to \(t-\delta\) is arbitrarily small on a fixed interval but creates an elliptic strip next to the original initial surface. Its high angular modes have exponential growth there, incompatible with a uniform finite-Sobolev Cauchy estimate from that surface.

A useful structured sufficient condition is available. For

\[
\mathcal A(t)=-\partial_\theta(a(t,\theta)\partial_\theta),
\qquad \mathcal B=M^2+\mathcal A,
\]

the base weak energy remains valid if \(\mathcal A\ge0\) and \(\mathcal B_t\ge-\gamma\mathcal B\) as quadratic forms. A simple-zero factorization \(a=t\alpha(t,\theta)\), with positive smooth \(\alpha\), gives such a lower bound on a bounded interval. Relative angular derivative bounds \(|\partial_\theta^ja|\le C_ja\) allow the principal commutator estimates to close at finite Sobolev order. Mixed normal-angular terms require an additional commutator condition, recorded with its sign convention in [tangential-exterior-tame.md](tangential-exterior-tame.md).

Extending the whole inverse to a perturbed operator would also require a compatible sonic surface, an inner coercive form, and relative commutator bounds near its degeneracy. These are structural hypotheses; they have not been proved to follow merely from small nonradial perturbations of the present coefficients.
