# Tube matching and logarithmic resonance

The logarithmic-mass tube has an explicitly solvable linear matching problem. Its higher angular modes oscillate in the logarithm of the core size, producing infinitely many small-parameter Dirichlet and Robin resonances. This supplies a concrete mechanism for accumulating matching parameters, but also prevents a uniform inverse argument. The nonlinear exterior problem for a fixed geometric K3 source remains unsolved. The derivations below are exploration results awaiting separate review.

## Equation and model

Use the scalar product equation and reciprocal variable from [reciprocal limit](reciprocal-limit.md):

\[
F(w)=D(w^{-1})\wedge(\kappa-2Dw)-\psi=0,
\qquad D=i\partial\bar\partial.
\]

The equivalent polynomial expression is

\[
\mathcal P(w)=2(wDw-2P_w)\wedge(Dw-\kappa/2)-w^3\psi,
\qquad P_w=i\partial w\wedge\bar\partial w,
\]

with \(\mathcal P(w)=w^3F(w)\). On flat \(\mathbb C^2\), write \(z_j=x_j+iy_j\), take \(\kappa=i\sum_jdz_j\wedge d\bar z_j\), and set

\[
q=\varepsilon+r^2,
\qquad r^2=x_1^2+x_2^2,
\qquad w=q,
\qquad \psi=0.
\]

The tangential \(y\) directions may be quotiented by a lattice. The normal disk remains a local tube, not a compact K3 surface. Since \(Dq=\kappa/2\), its closed coefficient \(\kappa-2Dq\) vanishes identically.

## Full linearized operator

For a reciprocal variation \(\eta=\delta w\), the vanishing closed coefficient gives the particularly simple exact linearization

\[
DF_q[\eta]=-2D(q^{-1})\wedge D\eta,
\qquad
D\mathcal P_q[\eta]=(q\kappa-4P_q)\wedge D\eta.
\tag{1}
\]

There are no first-order or zeroth-order terms in Cartesian coordinates. Put \(x=r n\), with \(n=(\cos\theta,\sin\theta)\), and let \(n^\perp=(-\sin\theta,\cos\theta)\). Dividing (1) by \(dV_\kappa=\kappa^2/2\) and multiplying by four produces

\[
\begin{aligned}
\mathcal L_\varepsilon\eta={}&
(\varepsilon+r^2)\eta_{rr}
+(\varepsilon-3r^2)
\left(\frac{\eta_r}{r}+\frac{\eta_{\theta\theta}}{r^2}\right)\\
&+(\varepsilon+r^2)(n\cdot\partial_y)^2\eta
+(\varepsilon-3r^2)(n^\perp\cdot\partial_y)^2\eta.
\end{aligned}
\tag{2}
\]

Equivalently, \(DF_q[\eta]/dV_\kappa=\mathcal L_\varepsilon\eta/(4q^3)\).

The surface \(r^2=\varepsilon/3\) is **noncharacteristic in the radial direction**, since its radial coefficient is \(\varepsilon+r^2>0\). The principal signature changes from positive definite to \((2,2)\), but the vanishing directions are angular and tangential to the tube. Thus crossing this surface is not a singular point of the separated radial ODE. It does not impose an extra algebraic compatibility condition on a single angular mode.

For a tangential Fourier mode \(e^{ik\cdot y}\), the additional potential is

\[
-|k|^2\bigl[\varepsilon-r^2+2r^2\cos2(\theta-\arg k)\bigr].
\]

It couples angular indices differing by two. The independent angular calculations below concern the tangentially invariant sector \(k=0\); arbitrary exterior geometry need not preserve that sector.

## Regular core mode

For \(\eta=A_m(r)e^{im\theta}\), with \(m\geq0\), equation (2) becomes

\[
(\varepsilon+r^2)A_m''
+(\varepsilon-3r^2)
\left(\frac{A_m'}r-\frac{m^2A_m}{r^2}\right)=0.
\tag{3}
\]

For \(m\geq1\), smoothness at the center selects a one-dimensional solution space, normalized by \(A_m(r)\sim r^m\). For \(m=0\), the smooth solution is constant. The exact low modes are

\[
A_0=1,\qquad A_1=r.
\]

They correspond to changing the core parameter and translating the two normal coordinates. The second solutions are singular at the center; for example they can be taken as

\[
\varepsilon^2\log r+\varepsilon r^2+\frac{r^4}{4}
\quad(m=0),
\]

and

\[
-\frac{\varepsilon^2}{2r}+2\varepsilon r\log r+\frac{r^3}{2}
\quad(m=1).
\]

For \(m\geq2\), put

\[
\gamma_m=\sqrt{3m^2-4},
\qquad
a_m=\frac{m-2+i\gamma_m}{2},
\qquad b_m=\overline{a_m}.
\]

Substitution \(A_m=r^m G(-r^2/\varepsilon)\) in (3) gives the hypergeometric equation. Its center-regular solution is

\[
\boxed{
A_m(r;\varepsilon)
=r^m\,{}_2F_1\left(a_m,b_m;m+1;-r^2/\varepsilon\right).
}
\tag{4}
\]

## Exterior indicial root

At \(\varepsilon=0\), the angular radial equation is

\[
r^2A_m''-3rA_m'+3m^2A_m=0.
\]

The power \(r^\lambda\) has indicial equation

\[
\lambda^2-4\lambda+3m^2=0.
\tag{5}
\]

For \(m\geq2\), its roots are \(2\pm i\gamma_m\), so the outer behavior is a real combination of

\[
r^2\cos(\gamma_m\log r),
\qquad r^2\sin(\gamma_m\log r).
\]

These complex indicial roots are the source of the accumulating phase. They are absent in the size and translation modes.

The hypergeometric connection formula [DLMF 15.8.2](https://dlmf.nist.gov/15.8.E2), converted from Olver's normalization using [DLMF 15.2.1–2](https://dlmf.nist.gov/15.2), gives, at a fixed matching radius \(R>0\),

\[
\begin{aligned}
A_m(R;\varepsilon)
&=2|C_m|\varepsilon^{(m-2)/2}R^2
\left(\cos\vartheta_m+O(\varepsilon/R^2)\right),\\
R A_m'(R;\varepsilon)
&=2|C_m|\varepsilon^{(m-2)/2}R^2
\left(2\cos\vartheta_m-\gamma_m\sin\vartheta_m
+O(\varepsilon/R^2)\right),
\end{aligned}
\tag{6}
\]

where

\[
C_m=
\frac{\Gamma(m+1)\Gamma(i\gamma_m)}
{\Gamma(a_m)\Gamma((m+4+i\gamma_m)/2)},
\qquad
\vartheta_m=\gamma_m\log(R/\sqrt\varepsilon)+\arg C_m.
\]

The coefficient \(C_m\) is nonzero. Away from zeros of the denominator, the core Dirichlet-to-Neumann ratio is therefore

\[
\frac{RA_m'(R;\varepsilon)}{A_m(R;\varepsilon)}
=2-\gamma_m\tan\vartheta_m+O(\varepsilon/R^2).
\tag{7}
\]

For \(m=2\), the leading boundary amplitude does not decay with \(\varepsilon\). In this case \(\gamma_2=2\sqrt2\) and

\[
C_2=
\frac{2^{2i\sqrt2}\Gamma(1/2+i\sqrt2)}
{\sqrt\pi\,\Gamma(3+i\sqrt2)}.
\]

## Exact linear matching resonance

The asymptotic cosine in (6) changes sign infinitely often as \(\varepsilon\downarrow0\). Continuity therefore gives infinitely many exact positive parameters at which the regular core mode satisfies the outer Dirichlet condition

\[
A_m(R;\varepsilon_k)=0.
\]

Zeros are simple in the radial variable because a nonzero ODE solution cannot have both value and derivative zero. A sequence of small-parameter zeros can be selected with

\[
\boxed{\qquad
\frac{\varepsilon_{k+1}}{\varepsilon_k}
\longrightarrow\exp(-2\pi/\gamma_m).
\qquad}
\tag{8}
\]

The same conclusion holds for any fixed real Robin law

\[
\beta A_m(R;\varepsilon)+\zeta R A_m'(R;\varepsilon)=0,
\qquad (\beta,\zeta)\ne(0,0).
\]

Indeed its leading phase is \((\beta+2\zeta)\cos\vartheta_m-\zeta\gamma_m\sin\vartheta_m\), a nonzero sinusoid. The argument also applies to continuous \(\beta(\varepsilon),\zeta(\varepsilon)\) converging to a pair that is not simultaneously zero.

This last statement gives a precise conditional matching mechanism: **if** a symmetry-preserving exterior reduces its homogeneous matching condition for one mode to such a Robin law, the core and exterior homogeneous linear problems have accumulating resonant parameters. No such exterior map has been constructed for a compact K3 solution.

## Forced compatibility at a resonance

The resonance is also an obstruction to a uniform inverse. Equation (3) has the self-adjoint form

\[
\left(\frac r{(\varepsilon+r^2)^2}A_m'\right)'
-\frac{m^2(\varepsilon-3r^2)}
{r(\varepsilon+r^2)^3}A_m=0.
\tag{9}
\]

Suppose a regular inhomogeneous mode \(h\) satisfies

\[
\mathcal L_{\varepsilon,m}h=f,
\qquad h(R)=0.
\]

At a Dirichlet resonance, Green's identity with \(A_m\) gives the necessary condition

\[
\boxed{
\int_0^R
\frac r{(\varepsilon+r^2)^3}
A_m(r;\varepsilon)f(r)\,dr=0.
}
\tag{10}
\]

The boundary term vanishes at \(R\) because both functions have zero value and at zero by core regularity. With inhomogeneous outer data, the corresponding boundary term must equal the integral instead.

A fixed source and a nonlinear exterior correction do not automatically satisfy (10). Thus the existence of infinitely many homogeneous resonances is not itself a bifurcation theorem. A construction must solve a projected forcing or matching equation, then control the complement and the nonlinear remainder. The mixed-type full operator is not covered by an ordinary uniformly elliptic implicit-function argument.

## The full operator is not Fredholm in the elliptic Sobolev scale

Avoiding the scalar-mode resonances is insufficient to recover an ordinary elliptic gluing argument. Fix any small positive \(\varepsilon\) for which the domain contains a point \(x_0\) with \(r^2>\varepsilon/3\). The real principal symbol of (2) has a nonzero characteristic covector \(\xi\) at \(x_0\).

Let \(d=4\), choose a smooth cutoff \(\chi\) supported in a coordinate ball, and for an integer \(s\geq2\) form the wave packet

\[
\eta_N(x)=N^{-s+d/4}
\chi\bigl(N^{1/2}(x-x_0)\bigr)
e^{iN\xi\cdot(x-x_0)}.
\]

For sufficiently large \(N\), its support avoids both the core and exterior boundary. The leading frozen second-order symbol vanishes on \(\xi\). Variation of its coefficients over the packet contributes \(O(N^{3/2})\), as do terms with one derivative hitting the cutoff; remaining terms are smaller. Consequently

\[
\|\eta_N\|_{H^s}\asymp1,
\qquad
\|\mathcal L_\varepsilon\eta_N\|_{H^{s-2}}
=O(N^{-1/2}),
\qquad
\|\eta_N\|_{H^{s-1}}=O(N^{-1}).
\tag{11}
\]

Real or imaginary parts give the same conclusion for real variations. Since the packets are interior supported, any homogeneous local boundary condition is satisfied.

A Fredholm operator \(H^s\to H^{s-2}\), with finite-dimensional kernel, would give an estimate

\[
\|\eta\|_{H^s}
\leq C\left(\|\mathcal L_\varepsilon\eta\|_{H^{s-2}}
+\|\eta\|_{H^{s-1}}\right),
\]

using compactness of the lower Sobolev embedding to control the kernel. Equation (11) contradicts it. Hence the full operator is not Fredholm in this ordinary elliptic scale, even at parameters that avoid all the particular fixed-mode resonances considered above.

The same packet argument applies at a smooth degenerate principal symbol, even without an open mixed-signature region. In particular the necessary loss of scalar ellipticity on any additional large-mean compact solution prevents treating its linearization as a Fredholm elliptic operator in this scale. This is a statement about that functional framework, not an impossibility theorem for the solution itself.

Thus a Diophantine condition excluding small fixed-mode denominators would not by itself supply the inverse needed by the full problem. A successful construction must establish different estimates, with an appropriate choice of admissible data or function spaces, and control the nonlinear interactions in those spaces.

## Radial noncharacteristic does not mean a standard hyperbolic Cauchy problem

The full exterior signature is \((2,2)\), rather than Lorentzian. Freeze coefficients at \(x=(r_0,0)\), with \(b=\varepsilon-3r_0^2<0\) and \(q=\varepsilon+r_0^2>0\). The principal operator is

\[
q\partial_{x_1}^2+b\partial_{x_2}^2
+q\partial_{y_1}^2+b\partial_{y_2}^2.
\]

If \(x_1\) is the Cauchy direction and the tangential frequency is \((k,\ell,m)\) in \((x_2,y_1,y_2)\), the frozen normal equation is

\[
\widehat\eta''=
\left(\ell^2+\frac bq(k^2+m^2)\right)\widehat\eta.
\]

For \(k=m=0\) and large \(|\ell|\), arbitrary Cauchy data excite exponential growth \(e^{|\ell|x_1}\). Thus radial noncharacteristicity alone does not give a Sobolev well-posed Cauchy problem for arbitrary tangential data. The tangentially invariant sector is simpler, but a curved K3 metric and its fixed source need not preserve it. Analytic Cauchy arguments or a constrained ultrahyperbolic formulation would need their own estimates; neither has been supplied here.

## Relation to the small coupling quantifier

If a compact nonlinear construction retained the logarithmic mass asymptotic

\[
M_\varepsilon=C\log(1/\varepsilon)+O(1),
\qquad C>0,
\]

and selected parameters with the spacing (8), its couplings would satisfy

\[
\alpha'_k=M_{\varepsilon_k}^{-1}
\sim\frac{\gamma_m}{2\pi Ck}.
\]

This would meet the required arbitrarily small coupling quantifier for one fixed datum. The implication is conditional: neither the compact matching nor the geometric realization of its source has been established.

## Polynomial response to a local source jet

The leading rescaled core problem has no obstruction to a polynomial source jet in the two normal variables. This is distinct from the outer boundary compatibility and full-operator inverse problem above.

Put \(x=\sqrt\varepsilon X\), \(s=|X|^2\), and take a reciprocal correction \(\eta=\varepsilon^3 W(X)\). In the tangentially invariant sector, the linearized equation with scalar source \(\sigma(X)\) is

\[
N W=4(1+s)^3\sigma(X),
\qquad
N=(1+r^2)\partial_{rr}
+(1-3r^2)\left(r^{-1}\partial_r+r^{-2}\partial_{\theta\theta}\right),
\]

where \(r=|X|\). Let \(h_m(X)\) be a real harmonic homogeneous polynomial of degree \(m\), and write \(W=h_mH(s)\). Direct substitution gives

\[
NW=4h_m\left[
s(1+s)H''+
\bigl(m+1+(m-1)s\bigr)H'
+m(m-1)H
\right].
\]

Every polynomial \(\sigma(X)\) is a finite sum of terms \(h_m(X)P(s)\). For one such term the equation is

\[
s(1+s)H''+
\bigl(m+1+(m-1)s\bigr)H'
+m(m-1)H=(1+s)^3P(s).
\tag{12}
\]

For \(m=0\), its center-regular solution can be chosen with

\[
H'(s)=\frac{(1+s)^2}{s}\int_0^sP(t)\,dt.
\]

For \(m=1\), it can be chosen with

\[
H'(s)=\frac{(1+s)^2}{s^2}\int_0^s tP(t)\,dt.
\]

These are polynomials when \(P\) is a polynomial. In either case the free additive constant is the size or translation homogeneous mode already identified.

For \(m\geq2\), the action on monomials is triangular:

\[
N(h_ms^j)=
4j(m+j)h_ms^{j-1}
+\bigl((m+2j)^2-4(m+2j)+3m^2\bigr)h_ms^j.
\]

Every diagonal coefficient is strictly positive for \(j\geq0\). Solving from highest degree down therefore gives a unique polynomial \(H\) of degree at most \(\deg P+3\). For example, \(m=2\), \(P=1\) gives

\[
W=\frac1{11}h_2(X)(1+|X|^2)^3.
\]

Thus a finite normal Taylor jet of the fixed source can be accommodated by regular polynomial core corrections at this linearized level. This is not a convergence assertion for a full asymptotic expansion, does not impose outer matching data, and does not provide estimates uniform in angular or tangential frequency. The non-Fredholm obstruction remains relevant to all three missing steps.

## Remaining compact problem

The calculation resolves the core transfer rather than the global existence step. A complete construction still needs a singular exterior for the actual analytic K3 geometry and bundle source, a matching map across its boundary, a solution of the compatibility equation exemplified by (10), and nonlinear estimates through the mixed-type region. Conversely, a proof that this matching map can never satisfy the compatibility conditions would exclude this concentration route.

The core degeneracy surface itself supplies no immediate smoothness obstruction: it is radially noncharacteristic. The obstruction or construction must come from exterior matching and the projected nonlinear equation. The explicit resonance formula makes those the next concrete targets.
