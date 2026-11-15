# Real normal inverse with tangential frequency control

For every positive parameter and every tangential Fourier frequency, the linear model has a smooth solution on a fixed real normal ball. The solution constructed below has only polynomial losses in the inverse parameter and tangential frequency, apart from one exponential factor whose constant is independent of derivative order. This supplies the high-frequency branch for a smooth parameter construction; it does not itself select the normalized jet at zero parameter.

The proof is a new derivation and awaits independent review. It concerns the linear scalar model, not a nonlinear Hull–Strominger solution.

## Statement

Write

\[
q=\varepsilon+|x|^2,\qquad
A_\varepsilon=(\varepsilon-3|x|^2)I+4xx^\top,
\]

\[
\mathcal L_{\varepsilon,k}
=12+12x\cdot\partial_x+A_\varepsilon:D_x^2-k^2(A_\varepsilon)_{11}.
\]

Fix \(R>0\) and \(0<\bar\varepsilon<R^2\). There is a real solution \(S_k(x,\varepsilon)\), smooth for \(x\in\overline B_R\), \(0<\varepsilon\le\bar\varepsilon\), satisfying

\[
\mathcal L_{\varepsilon,k}S_k=1.
\]

For every multi-index \(\alpha\) and every integer \(n\ge0\), there are constants \(C_{\alpha n}\) and \(N_{\alpha n}\) such that

\[
\sup_{|x|\le R}
|\partial_x^\alpha\partial_\varepsilon^n S_k(x,\varepsilon)|
\le C_{\alpha n}\,
\varepsilon^{-N_{\alpha n}}(1+|k|)^{N_{\alpha n}}
e^{C|k|R}.
\tag{1}
\]

The constant \(C\) is independent of \(\alpha,n\); the energy calculation below permits \(C=6\). Constants outside the exponential may depend on \(R,\bar\varepsilon,\alpha,n\). Enlarging an integer exponent absorbs half-integer scaling powers and logarithms. The construction is invariant under \(k\mapsto-k\) and under reflection of either normal coordinate.

For a tangential frequency vector \(\xi\in\mathbb R^2\), the Fourier operator has potential \(-\xi^\top A_\varepsilon\xi\). An orthogonal rotation of the normal coordinate reduces it to the displayed operator with \(k=|\xi|\). All estimates are independent of that rotation.

## Conjugation and scaling

Direct differentiation gives

\[
L_\varepsilon^x(q^{-3}H)=q^{-3}A_\varepsilon:D_x^2H.
\]

Thus \(S_k=q^{-3}H\) solves the required equation precisely when

\[
A_\varepsilon:D_x^2H-k^2(A_\varepsilon)_{11}H=q^3.
\tag{2}
\]

Set

\[
X=x/\sqrt\varepsilon,\quad \rho=|X|,\quad
Q=1+\rho^2,\quad \lambda=k^2\varepsilon,\quad
H=\varepsilon^3h.
\]

The scaled equation is

\[
A:D_X^2h-\lambda A_{11}h=Q^3,
\qquad A=(1-3\rho^2)I+4XX^\top.
\tag{3}
\]

Its radial eigenvalue is \(Q>0\), and its angular eigenvalue is \(1-3\rho^2\). Let \(\rho_0=1/\sqrt3\). The construction solves a Dirichlet problem on \(D=\{\rho<\rho_0\}\), then evolves its smooth boundary data radially into \(\rho\ge\rho_0\).

## Weighted Dirichlet problem

Put \(\mu=Q^{-3}\). Since \(\operatorname{div}A=6X\) and \(AX=QX\),

\[
\operatorname{div}(\mu A)=0.
\]

Consequently (3) is equivalent to

\[
\operatorname{div}(\mu A\nabla h)-\lambda\mu A_{11}h=1.
\tag{4}
\]

Let \(V\) be the completion of \(C_c^\infty(D)\) in the norm

\[
\|u\|_V^2
=\int_D\mu\,A\nabla u\cdot\overline{\nabla u}
+\int_D|u|^2.
\]

In polar coordinates the derivative part is

\[
\int_D\mu\left(Q|u_\rho|^2+
\frac{1-3\rho^2}{\rho^2}|u_\theta|^2\right).
\]

The radial coefficient \(\mu Q\) is bounded below by a positive constant on the closed disk. Radial Poincaré controls \(\|u\|_{L^2}\) by \(\|u_\rho\|_{L^2}\): for a test function,

\[
|u(\rho,\theta)|^2
\le\log(\rho_0/\rho)
\int_\rho^{\rho_0}|u_s(s,\theta)|^2s\,ds,
\]

and integration against \(\rho\,d\rho\,d\theta\) gives the claimed bound. The completion retains zero trace at the outer circle because the norm controls the radial derivative in a collar of that circle.

The form

\[
B_\lambda(u,v)
=\int_D\mu\,A\nabla u\cdot\overline{\nabla v}
+\lambda\int_D\mu A_{11}u\overline v
\]

is bounded on \(V\) and coercive with a lower bound independent of \(\lambda\ge0\). Indeed, \(A\) is nonnegative on the closed disk and \(A_{11}\ge0\). Lax–Milgram therefore gives a unique weak solution with zero boundary trace,

\[
B_\lambda(h,v)=-\int_D\overline v,
\qquad
\|h\|_V\le C.
\tag{5}
\]

The uniform bound does not require strict positivity of the angular coefficient at the boundary.

## Smooth boundary flux and parameter

Rotations preserve the disk, the weight, and the principal form. Angular differentiation therefore commutes with the principal operator and differentiates only the zeroth-order multiplier \(\mu A_{11}\), whose angular dependence is a linear combination of \(1\) and \(\cos2\theta\).

Rotation difference quotients applied to (5) show that \(\partial_\theta h\in V\), with a bound by \(C\lambda\|h\|_{L^2}\). Repeating the argument gives, for every \(m\),

\[
\|\partial_\theta^m h\|_V\le C_m(1+\lambda)^{N_m}.
\tag{6}
\]

The difference quotient proof uses coercivity on the left and bounded angular derivatives of \(\mu A_{11}\) on the right; induction only adds polynomial powers of \(\lambda\).

The solution is smooth in \(\lambda\). The bounded multiplier perturbation of the coercive form has a locally convergent resolvent expansion at every \(\lambda\ge0\). Alternatively, repeated differentiation of the variational equation gives

\[
B_\lambda(\partial_\lambda^j h,v)
=-j\int_D\mu A_{11}\partial_\lambda^{j-1}h\,\overline v.
\]

Combining this with angular difference quotients proves polynomial bounds for all mixed \(\lambda\)- and angular derivatives. In particular the same holds with \(Z=\lambda\partial_\lambda\) in place of ordinary parameter derivatives.

There is no division by the vanishing angular coefficient when recovering normal regularity. On a boundary annulus, (3) reads

\[
Qh_{\rho\rho}
=Q^3-\frac{1-3\rho^2}{\rho}h_\rho
-\frac{1-3\rho^2}{\rho^2}h_{\theta\theta}
+\lambda A_{11}h.
\tag{7}
\]

All angular derivatives and one radial derivative are already in \(L^2\) by (6). Equation (7), divided only by \(Q>0\), gives the second radial derivative. Repeated radial differentiation gives every mixed Sobolev derivative, with polynomial \(\lambda\) bounds. Sobolev embedding on the annulus yields smoothness up to the sonic boundary and polynomial bounds for the full boundary jet. Near the origin the principal matrix is uniformly positive, so interior difference quotient estimates and bootstrap give the corresponding Cartesian regularity and polynomial bounds.

Thus the boundary Cauchy data

\[
h(\rho_0,\theta,\lambda)=0,
\qquad
h_\rho(\rho_0,\theta,\lambda)=g(\theta,\lambda)
\tag{8}
\]

are smooth, with every \(\theta,Z\) derivative of \(g\) bounded by a polynomial in \(1+\lambda\).

## Exterior energy through the sonic circle

For \(\rho\ge\rho_0\), put \(t=\log(\rho/\rho_0)\). Equation (3) becomes

\[
h_{tt}-a h_{\theta\theta}-b h_t
-\lambda\rho^2Uh=F,
\tag{9}
\]

where

\[
a=\frac{3\rho^2-1}{1+\rho^2},\qquad
b=\frac{4\rho^2}{1+\rho^2},\qquad
U=\frac{A_{11}}{Q},\qquad
F=\rho^2Q^2.
\]

Here \(a\ge0\), \(a_t>0\), \(0\le b\le4\), and \(|U|\le3\). Define the positive angular operator

\[
M^2=1+\lambda\rho^2,
\qquad
\mathcal B=M^2-a\partial_\theta^2,
\]

and the energy

\[
E_m^2
=\|\partial_\theta^m h\|_2^2
+\langle\mathcal B^{-1}\partial_\theta^m h_t,
\partial_\theta^m h_t\rangle.
\tag{10}
\]

Both \(M^2\) and \(a\) are increasing, hence \(\mathcal B_t\ge0\), and

\[
(\mathcal B^{-1})_t
=-\mathcal B^{-1}\mathcal B_t\mathcal B^{-1}\le0.
\]

For \(m=0\), write (9) as

\[
h_{tt}=-\mathcal Bh+M^2h+b h_t+\lambda\rho^2Uh+F.
\]

In the derivative of (10), the \(-\mathcal Bh\) term cancels the derivative of \(\|h\|_2^2\). The remaining mass term costs at most \(ME_0^2\), the drift term at most \(8ME_0^2\), and the potential term at most \(3ME_0^2\). Therefore

\[
E_0'\le6ME_0+\frac{\|F\|_2}{M}.
\tag{11}
\]

This calculation has no inverse power of \(a\) and starts at \(a(0)=0\).

For \(\partial_\theta^mZ^jh\), the top-order equation retains the same principal, drift, and potential terms. All commutators contain strictly lower \((m,j)\) order and a multiplier bounded by a constant times \(\lambda\rho^2\). Thus the corresponding energy satisfies a triangular system of the form

\[
E_{mj}'\le6ME_{mj}
+C_{mj}M\sum_{\ell+i<m+j}E_{\ell i}
+\frac{\|F_{mj}\|_2}{M},
\tag{12}
\]

where the sum can be restricted to the actual lower indices. The diagonal constant remains \(6\), independent of derivative order. Here \(Z\) differentiates the equation; the energy for each resulting equation uses the same fixed value of \(\lambda\).

Let

\[
\Omega(t)=\int_0^tM(s)\,ds
\le\log(\rho/\rho_0)+\sqrt\lambda(\rho-\rho_0).
\]

After factoring out \(e^{6\Omega}\), the system (12) is triangular with integration measure \(d\Omega\). Induction gives only polynomial factors in \(\Omega\), in addition to the common exponential. The initial data are polynomially bounded in \(\lambda\) by (8), and the source grows polynomially in \(\rho\). Consequently, for every \(m,j\),

\[
E_{mj}(t)
\le C_{mj}(1+\lambda+\rho)^{N_{mj}}
e^{6\sqrt\lambda\rho}.
\tag{13}
\]

The factor \((\rho/\rho_0)^6\) and every logarithm have been absorbed into the polynomial.

The weak energy recovers strong velocity control with one additional angular derivative:

\[
\|\partial_\theta^mZ^jh_t\|_2^2
\le M^2E_{mj}^2+aE_{m+1,j}^2.
\tag{14}
\]

This follows coefficientwise from the multiplier \(\mathcal B=M^2+a\nu^2\). Repeated use of (9) then controls all time derivatives, preserving the exponential in (13).

## Existence and smooth matching

Project (9) onto the angular Fourier modes \(|\nu|\le N\), project the initial data \(h(0)=0\), \(h_t(0)=\rho_0g\) obtained from (8), and solve the resulting finite system of ordinary differential equations. The projection commutes with \(\partial_\theta\) and \(\mathcal B\), and the energy estimates are uniform in \(N\). Estimates of arbitrary angular and parameter order, together with (14) and the equation, give compactness on each finite \(t,\lambda\) interval. The limit is smooth and solves (9). The zero-data energy estimate gives uniqueness, so the resulting solution and all its parameter derivatives are well defined, independently of the approximation sequence.

This argument supplies smoothness in \(\lambda\) after the coercive resolvent differentiation already established smooth parameter-dependent initial data. For ordinary parameter derivatives near \(\lambda=0\), differentiating (9) directly also gives finite-interval estimates; the scaled high-frequency bound only needs the \(Z\) estimates above.

The inner and outer solutions match in value and first radial derivative at \(\rho_0\). Formula (7) recursively determines every higher radial derivative from those data, their tangential derivatives, and the equation. Since \(Q\) remains positive there, all jets match. The combined function is therefore smooth across the sonic circle.

## Return to the physical variable

Define

\[
S_k(x,\varepsilon)=Q^{-3}h(X,k^2\varepsilon).
\]

In the core, Cartesian derivatives are controlled by the polynomial estimates from the Dirichlet problem. In the exterior, (13), (14), and (9) control all angular, radial, and \(Z\) derivatives. At fixed \(x,k\),

\[
\varepsilon\partial_\varepsilon
=Z-\tfrac12X\cdot\partial_X
=Z-\tfrac12\partial_t
\]

on the exterior. Cartesian differentiation contributes powers of \(\varepsilon^{-1/2}\); the remaining polar coefficients are bounded by powers of \(\rho\) because \(\rho\ge\rho_0>0\). On the fixed ball,

\[
\rho\le R/\sqrt\varepsilon,
\qquad
\sqrt\lambda\rho=|k||x|\le|k|R.
\]

Thus every derivative bound has only polynomial factors in \(\varepsilon^{-1}\) and \(1+|k|\), multiplied by \(e^{6|k|R}\). This proves (1). The inverse need not extend holomorphically through the complex vanishing cycle, and its construction does not impose any such extension.
