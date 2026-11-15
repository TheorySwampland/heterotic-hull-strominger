# Tangential resonance on a fixed analytic normal domain

The Fourier-mode linear model has a genuine positive-parameter Fredholm obstruction when the solution must extend holomorphically through a prescribed complex normal polydisc larger than the vanishing-cycle scale. It has no corresponding obstruction to sufficiently small analytic germs at a fixed positive parameter. The distinction is essential: the small-germ space contains explicit homogeneous solutions with poles on the excluded complex divisor.

This is a new derivation for the four-real-variable linear extension. It does not alter the earlier two-normal-variable theorem, establish a nonlinear obstruction, or settle the global Hull–Strominger question. The derivation awaits independent review.

## Scaled equation and domain

For one tangential Fourier mode, consider

\[
\bigl(L_\varepsilon^x-k^2(\varepsilon+x_1^2-3x_2^2)\bigr)P=1,
\]

where

\[
L_\varepsilon^x
=12+12x\cdot\partial_x
+(\varepsilon-3|x|^2)\Delta_x+4xx^\top:D_x^2.
\]

Fix \(\varepsilon>0\), put \(X=x/\sqrt\varepsilon\), \(\lambda=k^2\varepsilon\), and complexify the normal coordinate by

\[
\zeta=X_1+iX_2=u,\qquad
\eta=X_1-iX_2=-v.
\]

Then the equation becomes

\[
(A-\lambda W)p=1,
\qquad
A=L_0-4\partial_u\partial_v,
\qquad
W=1+u^2+uv+v^2,
\]

with

\[
L_0(u^av^b)=\ell_{ab}u^av^b,
\qquad
\ell_{ab}=4(a^2-ab+b^2+2a+2b+3)>0.
\]

For \(r>1\), let

\[
X_r=\left\{
p=\sum_{a+b\ {\text{even}}}p_{ab}u^av^b:
\|p\|_r=\sum_{a+b\ {\text{even}}}|p_{ab}|r^{a+b}<\infty
\right\}.
\]

Here \(a,b\) are nonnegative integers and the subscript condition means that \(a+b\) is even. This is a real Banach lattice of coefficients; use its complexification for spectral theory. The even-total-degree restriction is sufficient for constant forcing. If an unrestricted solution exists, its projection \((p(u,v)+p(-u,-v))/2\) also solves the equation and lies in this subspace.

The original quadratic factor is

\[
q=\varepsilon+|x|^2=\varepsilon(1-uv).
\]

The complex vanishing circle can be parametrized by

\[
X=i(\cos\theta,\sin\theta),
\qquad
(u,v)=(ie^{i\theta},-ie^{-i\theta}).
\]

It satisfies \(uv=1\) and \(|u|=|v|=1\). The polydisc of radius \(r>1\) contains the circle and an open piece of its divisor. An open polydisc of radius \(r\le1\) misses the divisor. The theorem below is about a polydisc extension, not an arbitrary shaped open set that merely contains the circle.

## Compact positive inverse

Set

\[
K=L_0^{-1},\qquad D=K\,4\partial_u\partial_v.
\]

The diagonal entries of \(K\) tend to zero as \(a+b\to\infty\), so \(K\) is compact on \(X_r\), with \(\|K\|\le1/12\). Moreover,

\[
(Dp)_{ab}
=\frac{4(a+1)(b+1)}{\ell_{ab}}p_{a+1,b+1},
\]

and

\[
\frac{4(a+1)(b+1)}{\ell_{ab}}<1,
\qquad
\|D\|\le r^{-2}<1.
\]

The coefficient inequality follows because the denominator after division by four exceeds \((a+1)(b+1)\) by \((a-b)^2+a+b+2\). Thus

\[
A^{-1}=(I-D)^{-1}K,
\qquad
T=A^{-1}W=(I-D)^{-1}KW
\]

are bounded positive operators, and both are compact. Multiplication by \(W\) has norm at most \(1+3r^2\).

These statements also specify a closed differential-operator realization. Give \(L_0\) its diagonal domain \(\{p\in X_r:L_0p\in X_r\}\), and give \(A=L_0(I-D)\) the corresponding pulled-back domain. The inverse above is its inverse onto that domain. Equivalently, a holomorphic solution in \(X_r\) satisfies the bounded coefficient equation

\[
(I-\lambda T)p=b,\qquad b=A^{-1}1=\frac1{12}.
\]

Conversely this bounded equation implies the differential equation coefficientwise. Therefore the bounded reformulation does not discard any \(X_r\) solution or impose an extra boundary condition.

## Irreducibility and principal eigenvalue

The coefficient graph of \(T\) is strongly connected on the set of nonnegative pairs with even sum.

* From \((0,0)\), the positive multiplication terms \(u^2,uv,v^2\) reach every such pair through finitely many applications of \(T\).
* From \((a,b)\), multiply the variable with smaller exponent by its square until the two exponents agree. A power of the positive lowering operator \(D\), present in \((I-D)^{-1}\), then reaches \((0,0)\).
* Every diagonal entry of \(T\) is positive because the constant term of \(W\) and the identity term of \((I-D)^{-1}\) contribute \(1/\ell_{ab}\).

Closed ideals in this weighted sequence lattice are coordinate-support ideals. Strong connectivity therefore proves ideal irreducibility.

For a positive, compact, ideal-irreducible operator on a Banach lattice, its spectral radius is a positive algebraically simple eigenvalue, with a quasi-interior positive eigenvector and a strictly positive dual eigenfunctional. This is the precise form of the positive-operator theorem used here; see Chang, Wang and Wu, [Theorem 1.5](https://www.aimsciences.org/article/doi/10.3934/dcds.2020054), *Discrete and Continuous Dynamical Systems* 40 (2020), 3171–3200.

Consequently there are

\[
\rho_r>0,\qquad h_r\in X_r,\qquad\phi_r\in X_r^*,
\]

such that

\[
Th_r=\rho_rh_r,\qquad T^*\phi_r=\rho_r\phi_r,
\qquad (h_r)_{ab}>0,
\]

and \(\phi_r(p)>0\) for every nonzero coefficientwise nonnegative \(p\). Normalize \(\phi_r(h_r)=1\).

There is no other peripheral eigenvalue. Indeed, if \(Tz=\mu z\) with \(|\mu|=\rho_r\), then

\[
T|z|\ge|Tz|=\rho_r|z|.
\]

Pairing with the strictly positive \(\phi_r\) forces equality. Hence \(|z|\) is a positive multiple of \(h_r\), and every coordinate of \(z\) is nonzero. Equality in the coordinatewise triangle inequality, together with the positive diagonal entry, forces \(\mu z_{ab}\) to have the same phase as \(z_{ab}\). Thus \(\mu=\rho_r\). Compactness and algebraic simplicity now give a spectral gap.

## Simple pole and forcing obstruction

Let \(\lambda_{0,r}=1/\rho_r\). At this parameter the forced equation has no solution in \(X_r\), since

\[
\phi_r((I-\lambda_{0,r}T)p)=0,
\qquad
\phi_r(b)>0.
\]

This applies to complex or signed solutions as well as positive ones. The homogeneous kernel in the even subspace is one dimensional, generated by \(h_r\), and the range has codimension one. Thus it is an actual Fredholm resonance of the specified spatial operator.

Near \(\lambda_{0,r}\), the compact-operator resolvent gives

\[
(I-\lambda T)^{-1}b
=\frac{h_r\phi_r(b)}{1-\lambda\rho_r}
+\text{a holomorphic }X_r\text{-valued function}.
\]

After evaluation at the origin, the pole term has a strictly positive numerator because \((h_r)_{00}>0\). If

\[
C(\lambda)=p(0,\lambda)=\sum_{n\ge0}c_n\lambda^n,
\]

then for some \(C_*>0\) and some \(\beta_r<\rho_r\),

\[
c_n=C_*\rho_r^n+O(\beta_r^n).
\]

One may increase \(\beta_r\) slightly above the spectral radius on the complementary invariant subspace when obtaining this estimate. The function \(C\) is meromorphic by the compact-operator resolvent, and its first singularity is the simple positive pole \(\lambda_{0,r}\).

In fact this parameter is independent of \(r>1\). Every iterate \(T^nb\) is a polynomial: multiplication raises degree by at most two, while the Neumann series in \(D\) terminates on a polynomial. Its coefficients do not depend on the norm radius. The same scalar sequence \(c_n\) therefore satisfies

\[
\lim_{n\to\infty}c_n^{1/n}=\rho_r
\]

for every \(r>1\). Denote the common values by \(\rho\) and \(\lambda_0=1/\rho\).

An elementary certified interval is

\[
(4\sqrt3-6)^2\le\lambda_0\le\frac{32}{3}.
\]

For the lower bound, use

\[
\|T\|\le\frac{1+3r^2}{12(1-r^{-2})}
\]

and optimize over \(r^2>1\). For the upper bound, the constant-to-constant entry is

\[
T_{00,00}=\frac1{12}+\frac4{12\cdot32}=\frac3{32}.
\]

Positivity gives \((T^n)_{00,00}\ge(3/32)^n\), hence \(\rho\ge3/32\). The exact rational recurrence in [tangential-series.py](tangential-series.py) computes the same \(c_n\); no numerical eigenvalue estimate is needed for the obstruction.

## Consequence for a fixed normal ball

In original complex normal coordinates,

\[
|x_1|^2+|x_2|^2
=\frac\varepsilon2(|u|^2+|v|^2).
\]

If a solution is holomorphic on the complex Euclidean ball \(B_\delta\) and \(\sqrt\varepsilon<\delta\), choose \(1<r<R<\delta/\sqrt\varepsilon\). Its scaled representative is holomorphic on a neighborhood of the closed polydisc of radius \(R\), and Cauchy estimates put its even projection in \(X_r\). Therefore no such solution exists at

\[
\varepsilon=\frac{\lambda_0}{k^2}
\qquad\text{whenever}\qquad
\frac{\sqrt{\lambda_0}}{|k|}<\delta.
\]

There is also a consequence that does not assume analytic dependence on \(\varepsilon\). Suppose the tangential coordinate is globally periodic, the source is \(f(y_1)=\sum_k f_ke^{iky_1}\) with infinitely many nonzero coefficients, and a proposed solution is periodic in \(y_1\) and holomorphic in the same normal ball \(B_\delta\). The model coefficients are independent of \(y_1\), so the operator preserves its Fourier modes. Fourier projection at \(\varepsilon_k=\lambda_0/k^2\) gives an incompatible equation whenever \(f_k\ne0\) and \(\sqrt{\varepsilon_k}<\delta\). Thus solutions with that fixed normal extension domain cannot exist for every sufficiently small positive parameter. This conclusion uses global periodicity, mode preservation, and the fixed normal domain. It does not apply to an arbitrary local tangential germ, where a nonperiodic solution, possibly including secular tangential terms, is not subject to this Fourier projection argument.

## Small analytic germ

For each fixed \(\varepsilon>0\), the coefficient of \(\partial_1^2P\) is

\[
\varepsilon+x_1^2-3x_2^2,
\]

which is nonzero at the origin. Cauchy–Kovalevskaya therefore supplies a local analytic solution for every analytic forcing and arbitrary analytic Cauchy data \(P(0,x_2)\), \(\partial_1P(0,x_2)\). The same argument includes tangential variables and \(\varepsilon\) in a neighborhood of any fixed \(\varepsilon_*>0\). For the analytic noncharacteristic formulation, see Bruce Driver, [Theorem 4.7](https://mathweb.ucsd.edu/~bdriver/231-02-03/Lecture_Notes/pde4.pdf).

The homogeneous freedom is explicit. If

\[
q=\varepsilon+|x|^2,
\qquad A_\varepsilon=(\varepsilon-3|x|^2)I+4xx^\top,
\]

then direct differentiation, using \(A_\varepsilon x=qx\), gives

\[
L_\varepsilon^x(q^{-3}F)=q^{-3}A_\varepsilon:D^2F.
\]

Consequently

\[
P_h(x)=\frac{\varepsilon^3\cosh(kx_1)}{q^3}
\]

solves the homogeneous Fourier-mode equation and has \(P_h(0)=1\). In the scaled variables it is

\[
P_h(u,v)
=(1-uv)^{-3}
\cosh\!\left(\frac{k\sqrt\varepsilon}{2}(u-v)\right).
\]

It is analytic on sufficiently small normal neighborhoods and has nonremovable poles on \(uv=1\). Hence it cannot belong to any \(X_r\) with \(r>1\). The local Cauchy solution can have a radius that shrinks below the cycle scale, and the fixed-domain Fredholm argument does not constrain such germs.
