# Exterior estimate for arbitrary tangential forcing

The radial exterior of the linear Fourier-mode model admits a quantitative source-to-solution estimate with one angular derivative of loss. Semiclassical norms remove derivative-order-dependent powers of the tangential frequency. Because the model's angular dependence occurs only in a trigonometric zeroth-order coefficient, factorial derivative weights also give a growth exponent independent of the Sobolev order. These conclusions concern propagation from the real sonic circle; the inner construction and matching at parameter zero remain separate steps.

This is a new quantitative extension of the exterior energy calculation, awaiting independent review.

## Equation and scale

Fix \(\varepsilon>0\), \(r_0=\sqrt{\varepsilon/3}\), and a tangential frequency \(k\). On \(r_0\le r\le R\), put

\[
t=\log(r/r_0),\qquad
K(t)=|k|r(t),\qquad M(t)=\sqrt{1+K(t)^2}.
\]

After the conjugation \(H=q^3P\), the radial equation has the form

\[
u_{tt}-a(t)u_{\theta\theta}-b(t)u_t-K(t)^2U(t,\theta)u=F(t,\theta),
\]

where \(u=H\), the angle is periodic, and

\[
a=\frac{3r^2-\varepsilon}{r^2+\varepsilon},\qquad
b=\frac{4r^2}{r^2+\varepsilon},\qquad
U=\frac{\varepsilon-r^2+2r^2\cos(2\theta)}{r^2+\varepsilon}.
\]

Thus \(0\le a<3\), \(a_t\ge0\), \(0\le b<4\), \(|U|\le3\), and \(M_t\ge0\). The forcing \(F\) in the estimate below is arbitrary; it need not be radial or analytic. For the original unit source, \(F=r^2q^2\).

All norms below are over the angle circle. Set

\[
B(t)=M(t)^2-a(t)\partial_\theta^2,
\qquad
E_j^2=\|\partial_\theta^ju\|_2^2+
\|B^{-1/2}\partial_\theta^ju_t\|_2^2.
\]

The operator \(B\) is positive and \(B_t\ge0\), including at \(t=0\), where \(a=0\). Hence the derivative of \(B^{-1}\) has a favorable sign.

## Source estimate

The principal terms cancel in the derivative of \(E_0^2\). The remaining terms give

\[
E_0'\le6ME_0+M^{-1}\|F\|_2.
\]

For the differentiated equation, only \(U\) produces angular commutators. Consequently

\[
E_j'\le6ME_j+M^{-1}\|\partial_\theta^jF\|_2
+\frac{K^2}{M}\sum_{\ell=1}^j
\binom j\ell
\|\partial_\theta^\ell U\|_\infty E_{j-\ell}.
\tag{1}
\]

The constant 6 is independent of \(j,k,\varepsilon\). In obtaining (1), the forcing is paired with \(B^{-1/2}\partial_\theta^ju_t\), and \(\|B^{-1/2}\|\le M^{-1}\).

For \(\sigma>0\), introduce finite factorial semiclassical norms

\[
N_{m,\sigma,M}(v)=
\sum_{j=0}^m\frac{\sigma^j}{j!M^j}\|\partial_\theta^jv\|_2,
\qquad
\mathfrak E_{m,\sigma}=
\sum_{j=0}^m\frac{\sigma^j}{j!M^j}E_j.
\]

Differentiation of \(M^{-j}\) is favorable. The identity

\[
\frac{\sigma^j}{j!M^j}\binom j\ell
=\frac{\sigma^\ell}{\ell!M^\ell}
\frac{\sigma^{j-\ell}}{(j-\ell)!M^{j-\ell}}
\]

removes every derivative-order factor in the commutator sum. Since \(K^2/M^{\ell+1}\le1\) for \(\ell\ge1\), (1) implies

\[
\mathfrak E_{m,\sigma}'
\le[6M+C_U(\sigma)]\mathfrak E_{m,\sigma}
+M^{-1}N_{m,\sigma,M}(F),
\tag{2}
\]

uniformly in \(m\), provided

\[
C_U(\sigma)=
\sup_t\sum_{\ell\ge1}\frac{\sigma^\ell}{\ell!}
\|\partial_\theta^\ell U(t)\|_\infty<\infty.
\]

For the present trigonometric coefficient,

\[
C_U(\sigma)\le2(e^{2\sigma}-1).
\]

Define

\[
\Gamma(t,s)=6\int_s^tM(\tau)\,d\tau+C_U(\sigma)(t-s).
\]

Then the precise Duhamel estimate is

\[
\mathfrak E_{m,\sigma}(t)
\le e^{\Gamma(t,0)}\mathfrak E_{m,\sigma}(0)
+\int_0^t e^{\Gamma(t,s)}M(s)^{-1}
N_{m,\sigma,M(s)}(F(s))\,ds.
\tag{3}
\]

At \(T=\log(R/r_0)\),

\[
\Gamma(T,0)
\le[6+C_U(\sigma)]\log(R/r_0)+6|k|(R-r_0).
\tag{4}
\]

The exponential in frequency is therefore \(e^{6|k|R}\), and the power of \(R/r_0\) in (4) is independent of the derivative order.

## Fixed Sobolev loss

Velocity recovery uses the exact constant-coefficient identity

\[
\|\partial_\theta^ju_t\|_2^2
=M^2\|B^{-1/2}\partial_\theta^ju_t\|_2^2
+a\|B^{-1/2}\partial_\theta^{j+1}u_t\|_2^2.
\]

It follows that

\[
N_{m,\sigma,M}(u)+M^{-1}N_{m,\sigma,M}(u_t)
\le\left[2+\frac{\sqrt a(m+1)}\sigma\right]
\mathfrak E_{m+1,\sigma}.
\tag{5}
\]

Thus the angular loss is at most the fixed integer \(d=1\), independently of \(m\). No additional loss occurs at the sonic circle.

For comparison with usual semiclassical Sobolev norms, define

\[
\|v\|_{H_M^m}^2=
\sum_{j=0}^mM^{-2j}\|\partial_\theta^jv\|_2^2.
\]

For each finite \(m\), this norm and \(N_{m,\sigma,M}\) are equivalent with constants depending only on \(m,\sigma\), not on \(M\). Combining (3) and (5) yields

\[
\begin{split}
\|u(t)\|_{H_{M(t)}^m}
+M(t)^{-1}\|u_t(t)\|_{H_{M(t)}^m}
\le{}& C_{m,\sigma}e^{\Gamma(t,0)}
\Bigl[
\|u(0)\|_{H_{M(0)}^{m+1}}
+M(0)^{-1}\|u_t(0)\|_{H_{M(0)}^{m+1}}\\
&\hspace{1em}+
\int_0^tM(s)^{-1}\|F(s)\|_{H_{M(s)}^{m+1}}\,ds
\Bigr].
\end{split}
\tag{6}
\]

The prefactor in (6) has degree zero in \(\lambda=k^2\varepsilon\): all frequency dependence is displayed through the semiclassical norms and the common exponential. Constants can grow with \(m\), but the loss, frequency-growth exponent, and exterior power of \(R/r_0\) do not. This estimate applies to arbitrary finite-Sobolev forcing. Analyticity of the forcing is not needed to use finite factorial weights.

Returning to unscaled angular or Cartesian derivatives reintroduces the expected powers of \(M\) and \(r^{-1}\) per derivative. Estimate (6) does not remove those conversion factors.

Galerkin approximation in the angle, followed by (6) at every order, constructs the smooth exterior solution for smooth data and forcing. The equation recovers higher time derivatives. This supplies a self-contained passage through the sonic surface without an external weak-hyperbolicity theorem.

## Infinite angular norm

When the infinite sums converge, (2) and (3) hold with \(m=\infty\). Recovering velocity uses a loss of analytic radius instead of an angular derivative. For \(0<\sigma'<\sigma\),

\[
N_{\infty,\sigma',M}(u)
+M^{-1}N_{\infty,\sigma',M}(u_t)
\le\left[2+\frac{\sqrt a}{\sigma-\sigma'}\right]
\mathfrak E_{\infty,\sigma}.
\]

Indeed \(n(\sigma'/\sigma)^{n-1}\le(1-\sigma'/\sigma)^{-1}\). The physical angular analytic radius in these norms is proportional to \(\sigma/M(t)\).

## Structured principal perturbation

The negative-order energy has an operator form that identifies a sufficient stability condition. Let

\[
\mathscr A(t)=-\partial_\theta(a(t,\theta)\partial_\theta),
\qquad B(t)=M(t)^2+\mathscr A(t),
\qquad a\ge0.
\]

If

\[
B_t\ge-\gamma(t)B
\]

as quadratic forms, then \((B^{-1})_t\le\gamma B^{-1}\). The base energy gains only \(\gamma E^2\). A sufficient scalar condition is \(a_t\ge-\gamma a\) with \(M_t\ge0\).

For finite Sobolev estimates, one useful common-degeneracy structure is

\[
a(t,\theta)=t\alpha(t,\theta),
\qquad 0<c\le\alpha\le C,
\]

with bounded smooth coefficients on a finite time interval. More generally, relative angular bounds \(|\partial_\theta^ja|\le C_ja\) control the principal commutators because

\[
\|B^{-1/2}\partial_\theta(a_j\partial_\theta v)\|_2
\le\|a_j/\sqrt a\,\partial_\theta v\|_2,
\qquad a_j=\partial_\theta^ja.
\]

The highest commutator has the same angular order as the energy, so it introduces no additional Sobolev loss. The recovery bound still loses at most one angular derivative, using comparison of \(B\) with \(M^2-C\partial_\theta^2\).

A mixed term \(2c(t,\theta)u_{t\theta}\) can be included directly. Define the skew-adjoint operator

\[
\mathscr C=c\partial_\theta+\tfrac12c_\theta.
\]

In the derivative of the energy, the mixed term and inverse differentiation combine into

\[
-\left\langle
B^{-1}\bigl(B_t+2[\mathscr C,B]\bigr)B^{-1}u_t,u_t
\right\rangle.
\]

Thus the sufficient form condition becomes

\[
B_t+2[\mathscr C,B]\ge-\gamma B.
\]

The relevant quadratic form is explicit:

\[
\langle[\mathscr C,\mathscr A]v,v\rangle
=\int(ca_\theta-2ac_\theta)|v_\theta|^2
+\frac12\int(ac_{\theta\theta})_\theta|v|^2.
\]

The factorization \(a=t\alpha\) controls this form uniformly up to \(t=0\) for smooth \(c\). Multipliers such as \(c_\theta u_t\) are bounded in the \(B^{-1/2}\) norm by duality with the form norm of \(B^{1/2}\). Angular differentiation of the mixed term again closes at the same derivative order.

For these nonradial principal coefficients, the finite-Sobolev bound generally contains \(e^{C_mT}\), independently of \(k\). The common-in-\(m\) exponent in (6) uses the model's radial principal part. A same-order principal commutator carries a factor \(m\); factorial summation then produces an angular-radius derivative. Analytic principal coefficients permit a decreasing analytic radius to absorb this term, whereas a fixed radius need not close.

## Failure of unstructured smallness

Arbitrary small changes to the principal coefficient need not preserve smooth Cauchy solvability at a sonic initial surface. Replace \(a(t)=t\) by \(a_\delta(t)=t-\delta\). This perturbation is arbitrarily small in every fixed \(C^m\) norm, but it creates an elliptic interval next to the initial surface.

For zero displacement and smooth periodic initial velocity with Fourier coefficient \(g_n=e^{-\sqrt n}\), the Fourier-mode equation on \(0\le t\le\delta/2\) is

\[
u_n''=(\delta-t)n^2u_n,
\qquad u_n(0)=0,\quad u_n'(0)=g_n.
\]

Positive ODE comparison gives

\[
u_n(t)\ge
g_n\frac{\sinh(n\sqrt{\delta/2}\,t)}{n\sqrt{\delta/2}},
\qquad 0<t\le\delta/2.
\]

For every such positive time, this is not a distributional Fourier sequence. Thus generic smallness alone is insufficient. Preserving the hyperbolic side and the degeneracy structure, or changing the initial surface to the actual perturbed sonic surface, is an additional requirement.
