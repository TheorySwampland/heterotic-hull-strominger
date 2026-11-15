# Nonlinear source response at the radial fold

The fixed-source radial family has a positive distributional cokernel that gives a nonlinear, parameter-independent restriction. Changing the source by an amount detected by this functional requires at least a square-root-sized change in the reciprocal near the outer switch. The bound is uniform as the core collapses.

The quadratic form on homogeneous kernel directions is nonnegative, whereas heat smoothing has strictly negative pairing. A further exterior maximum principle classifies the global kernel: away from one exceptional switch radius, it consists only of the radial family parameter. Consequently every source direction detected by the cokernel, of either sign, requires a noncompact normalized transverse response if a nearby continuation exists. Power-series and tangent-flat reparametrizations with a convergent normalized \(C^2\) variation are excluded. Increasingly oscillatory responses and unrelated analytic-source branches remain open. These are exploration derivations awaiting separate review.

## Source map and positive cokernel

Keep the flat scalar background fixed and write

\[
\mathscr S(w)=\frac14\left[
\Delta(1/w)+\det D^2(-\log w)
\right]=\frac{N(w)}{4w^3}.
\]

Let \(w_\varepsilon\) be a positive member of [radial matching](radial-matching.md), with fixed source \(\sigma_{\rm sm}\). At its outer switch put

\[
S=R^2,\qquad W=C+\frac S2,\qquad
K=2-\frac{3S}{W}<0.
\]

For any source variation \(g\), use its angular average about the original core,

\[
\bar g(s)=\frac1{2\pi}\int_0^{2\pi}
g(\sqrt s\cos\theta,\sqrt s\sin\theta)\,d\theta,
\]

and define

\[
\boxed{\quad
\ell_\varepsilon(g)=\bar g(S)
-\frac{K}{2S}\int_0^S\bar g(s)\,ds.
\quad}
\tag{1}
\]

The averaged first integral and outer trace relation in [analytic matching](analytic-matching.md) imply

\[
\ell_\varepsilon\bigl(D\mathscr S_{w_\varepsilon}[a]\bigr)=0
\tag{2}
\]

for every periodic \(C^2\) variation \(a\), without a radiality assumption.

This is a positive continuous functional on source functions. In unnormalized real area measure it is represented by

\[
\ell_\varepsilon(g)
=\frac1{2\pi R}\int_{\partial B_R}g\,d\ell
-\frac{K}{2\pi S}\int_{B_R}g\,dx.
\tag{3}
\]

Both coefficients are positive because \(K<0\). Its norm on \(C^0\) is \(1-K/2\). Thus (3) gives an explicit distributional adjoint null vector; it is not a smooth analytic adjoint function.

## Boundary functional and a uniform quadratic bound

Set

\[
J(w)=\operatorname{cof}\left(I-\frac12D^2w\right)\nabla(1/w).
\]

The exact divergence equation is \(4\mathscr S(w)=\operatorname{div}J(w)\). Therefore, for every smooth positive \(w\),

\[
\boxed{\quad
\ell_\varepsilon(\mathscr S(w))
=\left\langle
\mathscr S(w)\big|_{r=R}
-\frac{K}{4R}J_r(w)\big|_{r=R}
\right\rangle_\theta.
\quad}
\tag{4}
\]

The coefficients \(R,K\) in this formula are those of the chosen reference profile. The right side depends only on its argument's two-jet on the switch circle. No bound on the reciprocal near the central peak enters it.

Choose a fixed annulus \(\mathcal A\) containing all sufficiently small-core switch circles, with closure inside the middle plateau. On \(\mathcal A\), the reference profiles and their derivatives are uniformly bounded and their values are uniformly positive, including in the reciprocal limit. The integrand in (4) is a smooth rational function of the two-jet as long as \(w>0\) on that annulus. Its derivative at \(w_\varepsilon\) vanishes by (2); arbitrary annular variations can be extended to periodic variations.

Taylor's theorem consequently gives constants \(c_0,C_0>0\), independent of sufficiently small \(\varepsilon\), such that every globally positive smooth \(\widetilde w\) with
\(\|\widetilde w-w_\varepsilon\|_{C^2(\mathcal A)}<c_0\) satisfies

\[
\boxed{\quad
\left|\ell_\varepsilon\bigl(
\mathscr S(\widetilde w)-\sigma_{\rm sm}\bigr)\right|
\leq C_0
\|\widetilde w-w_\varepsilon\|_{C^2(\mathcal A)}^2.
\quad}
\tag{5}
\]

The candidate need not be close to the reference inside the core. Positivity and the divergence identity suffice to convert the interior integral to the boundary expression.

For any source path with
\(\sigma_t-\sigma_{\rm sm}=\alpha(t)\tau+o(\alpha(t))\)
and \(\ell_\varepsilon(\tau)\ne0\), a nearby solution must therefore obey

\[
\|\widetilde w_t-w_\varepsilon\|_{C^2(\mathcal A)}
\geq c_\varepsilon\sqrt{|\alpha(t)|}.
\tag{6}
\]

This statement concerns source amplitude, not its chosen parameter. Taking \(\alpha(t)=e^{-1/t^2}\) hides the singular response under a flat time parametrization, but does not remove (6).

## Quadratic form on kernel directions

Assume for now that \(S\ne4C\), the exceptional first-angular-mode switch. Let \(a\) be a smooth periodic homogeneous kernel variation,

\[
D\mathscr S_{w_\varepsilon}[a]=0.
\]

The outer trace operator is invertible at this radius, so \(a(R,\theta)=0\). Write

\[
f(\theta)=a_r(R,\theta),\qquad
g(\theta)=a_{rr}(R,\theta).
\]

For an arbitrary variation with zero trace, not yet assumed to solve the homogeneous equation, direct expansion of (4) gives

\[
\ell_\varepsilon\bigl(D^2\mathscr S_w[a,a]\bigr)
=\frac1{2R^2W^2}
\left[
R\langle fg\rangle_\theta
-\langle f_\theta^2\rangle_\theta
-\frac CW\langle f^2\rangle_\theta
\right].
\tag{7}
\]

For clarity, the boundary two-jet calculation uses

\[
w=W,\quad w_r=R,\quad
w_{rr}=1-\frac SW,\quad
D^2w_{\theta\theta}=1
\]

in the orthonormal polar frame. On the switch circle,

\[
N(w+t a)
=N(w)+t^2
\left[
\frac W Rfg-\frac W{R^2}f_\theta^2-f^2
\right]+O(t^3),
\]

\[
J_r(w+t a)
=J_r(w)+\frac{t^2f^2}{2RW^2}+O(t^3).
\]

Substitution in (4) gives (7), including its factor of two.

The homogeneous equation supplies the missing relation between the first and second normal derivatives. Differentiating its regular-singular mode equation at the fold, using
\(w_{sss}=3/(16W^2)\), gives

\[
g=\frac1R\left(\frac CW f-2f_{\theta\theta}\right).
\tag{8}
\]

Equations (7)–(8) and integration by parts yield

\[
\boxed{\quad
\ell_\varepsilon\bigl(D^2\mathscr S_w[a,a]\bigr)
=\frac1{2R^2W^2}
\left\langle |f_\theta|^2\right\rangle_\theta
\geq0.
\quad}
\tag{9}
\]

The unrestricted boundary-jet Hessian is indefinite: in (7), \(f\) and \(g\) can be varied independently. Positivity holds after imposing the homogeneous differential equation. The identity extends to \(C^2\) kernel limits by angular Fourier truncation on the radial annulus.

## Exterior kernel rigidity

In fact there is no nonradial global kernel at a nonexceptional switch.

**Proposition.** For a positive member of the constructed radial family with \(S\ne4C\),

\[
\boxed{\quad
\ker_{C^2(T^2)}D\mathscr S_{w_\varepsilon}
=\operatorname{span}\{\partial_\varepsilon w_\varepsilon\}.
\quad}
\]

At \(S=4C\), the global kernel has dimension at most three; existence of either additional mode is not asserted.

### Positive exterior solution

It is convenient to linearize in \(v=1/w\). With \(u=\log v\), put

\[
L f=\Delta f+\operatorname{cof}(D^2u):D^2(wf).
\]

This is four times the source derivative in the \(v\) variable. Its principal radial and tangential coefficients on the profile are

\[
a_r=1-2w_s,\qquad
a_\theta=1-2w_s-4s w_{ss}+\frac{4s w_s^2}{w}.
\]

Both are positive outside the switch: there \(w_s<1/2\) and \(w_{ss}\leq0\). Outside the compact radial profile, \(L\) is the ordinary Laplacian.

The fixed-source parameter variation
\(f_0=\partial_\varepsilon v_\varepsilon\)
satisfies \(Lf_0=0\). It is strictly positive throughout the exterior
\(\Omega=T^2\setminus\overline{B_R}\) and vanishes simply at its boundary. On the middle interval,
\(\partial_\varepsilon w=W\cos\theta\,\partial_\varepsilon\theta<0\)
after the crossing; the outgoing scalar ODE preserves this sign, including on the constant exterior. At the fold its radial derivative is nonzero. Hence, with \(t=r-R\),

\[
f_0=\gamma_0t+O(t^2),\qquad \gamma_0>0.
\]

For any homogeneous variation \(f\) with zero fold trace, the quotient \(q=f/f_0\) extends continuously to the closed exterior. Its equation has no zeroth-order term.

### Removing the fold boundary

In the radial collar the total radial drift of \(L\) is

\[
b=\frac{a_\theta}{r}-\frac{8r w_s^2}{w}.
\]

At the fold,

\[
a_r=\frac RW t+O(t^2),\qquad b(R)=0,\qquad
a_\theta(R)=\frac{2S}{W}.
\]

The quotient equation is therefore

\[
a_r q_{rr}
+\left(b+2a_r\frac{f_0'}{f_0}\right)q_r
+\frac{a_\theta}{r^2}q_{\theta\theta}=0.
\]

Write \(a_r=t\gamma(t)\), and denote its quotient drift by \(\beta(t)\). Then
\(\beta(0)=2\gamma(0)>0\).
Set \(t=|z|^2\) for \(z\in\mathbb R^4\). The lifted function
\(Q(z,\theta)=q(|z|^2,\theta)\) solves

\[
\widehat LQ=
\frac{\gamma(|z|^2)}4\Delta_zQ
+\frac{\beta(|z|^2)-2\gamma(|z|^2)}{2|z|^2}
z\cdot\nabla_zQ
+\frac{a_\theta}{r^2}Q_{\theta\theta}=0.
\]

The drift coefficient extends smoothly because \(\beta-2\gamma=O(t)\). The lifted operator is smooth and uniformly elliptic at \(z=0\), with no zeroth-order term.

For a \(C^2\) original variation, \(q\) is bounded at the fold by division by its simple zero. The deleted set \(z=0\) is removable in the lifted equation. One direct argument solves the ordinary local Dirichlet problem and subtracts its solution. For \(0<p<2\), the barrier \(|z|^{-p}\) has negative \(\widehat L\)-image on a sufficiently small neighborhood: its leading four-dimensional Laplacian is \(p(p-2)|z|^{-p-2}\), while the drift is lower order. Applying the maximum principle on punctured neighborhoods to the bounded difference and then letting the barrier coefficient tend to zero proves removability. The lift thus extends smoothly.

The quotient attains its maximum on the compact closed exterior. If the maximum is interior, the ordinary strong maximum principle applies. If it occurs on the fold, it is an interior maximum of the local five-dimensional lift, so the same principle applies there. Either case makes \(q\) constant on the connected exterior. Thus its zero-trace homogeneous kernel is exactly \(\operatorname{span}\{f_0\}\).

### Interior propagation and the exception

At \(S\ne4C\), the fold trace operator in [analytic matching](analytic-matching.md) is invertible, so every global homogeneous variation has zero trace. Subtract its exterior multiple of \(f_0\). The difference and its first normal derivative vanish at the fold.

Every angular mode of its interior quotient by \(f_0\) satisfies a regular-singular equation of the form

\[
t q_m''+(2+t b_m(t))q_m'-m^2d_m(t)q_m=0.
\]

An integrating factor gives
\((t^2p_mq_m')'=m^2t p_md_mq_m\).
With zero boundary value and bounded derivative, integration first bounds \(q_m'\) by a constant times the supremum of \(q_m\), then forces that supremum to vanish on a small interval. The radial principal coefficient is nonzero everywhere between the fold and the center, even at the inner tangential type change. Ordinary mode uniqueness propagates the zero to the core. This proves the global kernel statement, equivalently in the reciprocal variable.

At \(S=4C\), only the two first angular modes can have nonzero trace. The trace map from the global kernel therefore has image dimension at most two, while its zero-trace kernel remains one-dimensional by the exterior and propagation arguments. Hence its total dimension is at most three.

The constructed switch radius varies strictly monotonically with the core parameter, so there is at most one exceptional positive-core member. This exception cannot itself provide an accumulating sequence.

## Heat smoothing has the opposite sign

A natural analytic source path is

\[
\sigma_t=e^{t\Delta}\sigma_{\rm sm},\qquad t\geq0.
\tag{10}
\]

For \(t>0\), the Fourier multipliers \(e^{-t|k|^2}\) make this source entire in the complexified real coordinates. It preserves the zero integral, and its initial velocity is
\(\tau=\Delta\sigma_{\rm sm}\).

Because the source is radial inside the switch circle,

\[
\frac1S\int_0^S\overline{\Delta\sigma_{\rm sm}}\,ds
=4\sigma_{\rm sm}'(S).
\]

On the linear plateau,
\(\sigma_{\rm sm}(s)=(s-2C)/(s+2C)^3\).
Substitution in (1) gives

\[
\begin{aligned}
\ell_\varepsilon(\Delta\sigma_{\rm sm})
&=4S\sigma_{\rm sm}''(S)+(4-2K)\sigma_{\rm sm}'(S)\\
&=\boxed{-\frac{3CS}{2W^5}<0.}
\end{aligned}
\tag{11}
\]

This sign is bounded away from zero for the compact set of small-core switch radii. In particular, (5) forces a uniform square-root lower bound for the annular response to heat smoothing.

For a square-root expansion
\(\widetilde w_t=w+\sqrt t\,a+o(\sqrt t)\) in \(C^2\),
the first equation is the homogeneous linearization, and the paired second equation would be

\[
\ell_\varepsilon(\Delta\sigma_{\rm sm})
=\frac12\ell_\varepsilon(D^2\mathscr S_w[a,a])\geq0,
\]

contradicting (11). More generally, the same argument applies whenever the response has a convergent normalized transverse variation.

## No compact transverse response

The kernel classification gives a conclusion for either sign of the source pairing. Fix a positive core parameter with nonexceptional switch, and suppose a source path satisfies

\[
\sigma_t-\sigma_{\rm sm}
=\alpha(t)\tau+o(\alpha(t))
\quad\text{in }C^0,\qquad
\ell_\varepsilon(\tau)\ne0,\qquad \alpha(t)\to0.
\]

Suppose positive solutions satisfy
\(\widetilde w_t\to w_\varepsilon\) in \(C^2(T^2)\).
Remove the freedom to move along the exact radial family by setting

\[
e(t)=\widetilde w_t(0),\qquad
\eta_t=\widetilde w_t-w_{e(t)}.
\tag{12}
\]

The family is parametrized by its central reciprocal value, so \(\eta_t(0)=0\). Let \(b_t=\|\eta_t\|_{C^2(T^2)}\). It cannot vanish when the source differs from \(\sigma_{\rm sm}\).

Assume a subsequence has
\(\eta_t/b_t\to a\) in \(C^2\). Then \(\|a\|_{C^2}=1\) and \(a(0)=0\).
The boundary estimate (5) gives \(b_t\geq c\sqrt{|\alpha(t)|}\). Consequently \(\alpha(t)/b_t\to0\). Dividing the source equation by \(b_t\) and taking the \(C^2\) limit yields

\[
D\mathscr S_{w_\varepsilon}[a]=0.
\tag{13}
\]

The global kernel theorem makes \(a\) a radial parameter variation. Its central value is nonzero unless it vanishes, whereas \(a(0)=0\). This contradicts \(\|a\|_{C^2}=1\).

Consequently any nearby continuation in a detected source direction would have to lack a convergent normalized transverse \(C^2\) variation. This applies to heat smoothing by (11), and to the analytic target directions detected in [analytic matching](analytic-matching.md), regardless of their sign. It rules out finite-order expansions and flat reparametrizations with such a normalized limit. It does not give a compactness theorem for all possible continuations.

## Remaining analytic route

At nonexceptional members of this radial family, a positive fold pairing does not by itself open an ordinary nonradial bifurcation route: the required homogeneous kernel does not exist. A successful continuation in a detected direction must instead lose compactness of its normalized transverse variations, leave a \(C^2\) neighborhood of these profiles, or use different geometric variables. The isolated exceptional radius has not been resolved into a new branch.

These statements fix the scalar Kähler background. In the full elliptic-invariant K3 problem the Ricci-flat base class can also vary, as described in [elliptic K3 reduction](elliptic-k3.md). That variation contributes additional metric and geometric-source terms to the linearized forcing and could change its fold pairing. The present fixed-background sign therefore does not settle the original geometric problem.
