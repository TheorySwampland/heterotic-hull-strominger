# Normalization freedom with a prescribed source

Date: 2026-11-15. Bounded analytic inner data in the constructed fixed-source tube have vanishing influence on its limiting finite moment. They cannot replace the unit tuning used for freely generated sources. The regular radial and dipole modes give explicit suppression rates, and the nonlinear exterior difference estimate gives the same qualitative obstruction for the analytic branches.

A different parameter changes the leading opening of the core. Positive analytic opening functions on a compact analytic Lagrangian have pluriharmonic extensions; these preserve the exact source-free profile and produce a nonvanishing finite-part shift. A small Hamiltonian geometry adjustment can ensure that the relevant trace on the concentration surface is nonzero. The separate coefficient reduction in [opened source tube](opened-source-tube.md) now realizes these openings for the fixed nonzero source and proves their common singular limit. Compact exterior matching remains open. The derivations below await separate review.

## Bounded inner freedom and the fixed singular finite part

Use the flat periodic model of [nonlinear fixed-source tube](nonlinear-fixed-source-tube.md), with

\[
q_\varepsilon=\varepsilon+|x|^2,
\qquad
W_\varepsilon=q_\varepsilon e^{q_\varepsilon^2H_\varepsilon},
\qquad
v_\varepsilon=W_\varepsilon^{-1}.
\tag{1}
\]

Consider two exact solutions for the same source whose inner/bridge outputs and exterior branches have uniform bounds in the common angular and physical tangential analytic weighted-state spaces used in that theorem. The hypothesis includes the analytic margins needed for the differentiated exterior equation; a pointwise weighted \(C^2\) bound alone is not being substituted for it.

Let \(N_\Delta(r)\) be the analytic energy norm of the difference of their weighted states, including \(\Delta H\) and radial velocity, on a fixed smaller pair of analytic strips. On the exterior \(r\ge r_0=\sqrt\varepsilon\), the source cancels from the difference equation. Averaging the derivative of the solved nonlinear radial normal form produces coefficients with the same \(O(r^4)\), \(O(r^5)\), and \(O(r^6)\) orders used in [the exterior theorem](tangential-analytic-principal.md). Reserving fixed strip margins bounds their required transverse derivatives. The existing radius budgets absorb the terms losing one analytic derivative. After decreasing the fixed outer radius \(R\), the homogeneous amplitude inequality is

\[
\frac{d}{d\log(r/r_0)}N_\Delta\le-\eta N_\Delta,
\qquad \eta>0.
\]

No derivative in radial time of a Hessian-dependent coefficient is needed: the comparison uses the solved radial form and its averaged analytic derivative. Consequently

\[
\boxed{\quad
N_\Delta(r)\le C\left(\frac{\sqrt\varepsilon}{r}\right)^\eta
N_\Delta(\sqrt\varepsilon),
\qquad \sqrt\varepsilon\le r\le R.
\quad}
\tag{2}
\]

The initial difference is bounded for any family of inner Dirichlet choices with uniform analytic norms and compatible strip margins. The uniformly elliptic inner construction accepts such nonzero boundary values by subtracting their elliptic lift before applying its \(\varepsilon^2\)-small contraction. The constants and the final \(R\) can depend on the bound for those data.

Bounded \(H\) gives

\[
|v^{(1)}_\varepsilon-v^{(2)}_\varepsilon|
\le Cq_\varepsilon|H^{(1)}_\varepsilon-H^{(2)}_\varepsilon|.
\tag{3}
\]

The inner normal disk contributes \(O(\varepsilon^2)\) to a moment difference. On the exterior, choose a smaller exponent if needed so that \(0<\eta<4\). For every fixed smooth test function \(\phi\), equations (2)–(3) give

\[
\left|\int\phi(v^{(1)}_\varepsilon-v^{(2)}_\varepsilon)\,dV\right|
\le C\varepsilon^2
+C\varepsilon^{\eta/2}\int_{\sqrt\varepsilon}^{R}r^{3-\eta}\,dr
=O(\varepsilon^{\eta/2}).
\tag{4}
\]

The outer Cauchy trace likewise differs by a positive power of \(\varepsilon\). Thus bounded inner freedom cannot change the tube finite part by order one.

There is a source-determined comparison profile. Let \(H_0\) be the unique normalized analytic singular correction from [singular source](singular-source.md), and regularize it using (1) with \(H_\varepsilon=H_0\). Its source error is \(O(\varepsilon)\) in a common analytic norm. The forced version of the difference estimate gives

\[
N_\Delta(r)\le C\left[
\left(\frac{\sqrt\varepsilon}{r}\right)^\eta+\varepsilon\right].
\tag{5}
\]

Combining (5) with the canonical mass expansion shows that every branch in this bounded analytic class has

\[
\int\phi v_\varepsilon\,dV
=A_\phi\log(1/\varepsilon)+B_{\phi,\mathrm{sing}}
+O(\varepsilon^\beta)
\tag{6}
\]

for some \(\beta>0\), after reducing the exponent to absorb the usual \(\varepsilon\log(1/\varepsilon)\) term. The finite part is that of the unique normalized singular tube. This conclusion is local to the controlled tube; an uncontrolled exterior matching problem could amplify a small boundary difference, and that possibility is not excluded by (2).

## Exact low-mode transfer

The zero-tangential-frequency linearization makes the mechanism explicit. An angular mode \(e^{i\ell\theta}h(r)\) solves

\[
(\varepsilon+r^2)h''+
\left(\frac\varepsilon r+9r\right)h'
+\left(12+3\ell^2-\frac{\varepsilon\ell^2}{r^2}\right)h=0.
\tag{7}
\]

With \(\rho=r/\sqrt\varepsilon\), its regular solution is

\[
h_\ell(\rho)=\rho^\ell\,
{}_2F_1\!\left(
\frac{\ell+4-\nu_\ell}{2},
\frac{\ell+4+\nu_\ell}{2};
\ell+1;-\rho^2\right),
\qquad
\nu_\ell=\sqrt{4-3\ell^2}.
\tag{8}
\]

In particular

\[
h_0=(1+\rho^2)^{-3},
\qquad
h_1=\rho(1+\rho^2)^{-3}.
\tag{9}
\]

For bounded radial boundary amplitude \(a\) at \(\rho=c\), the corresponding linear variation is

\[
\delta H=a(1+c^2)^3\frac{\varepsilon^3}{(\varepsilon+r^2)^3},
\qquad
\delta v=-a(1+c^2)^3\frac{\varepsilon^3}{(\varepsilon+r^2)^2}.
\tag{10}
\]

Against a smooth test \(\phi\), using normal Lebesgue measure \(dx_1dx_2\),

\[
\int_{B_R}\phi\,\delta v\,dx
=-\pi a(1+c^2)^3\varepsilon^2\phi(0)
+O(\varepsilon^3\log(1/\varepsilon)).
\tag{11}
\]

For a tangentially constant amplitude and zero integrated core test, the displayed leading term cancels. The regular dipole has outer size \(O(\varepsilon^{5/2})\) and tested moment \(O(\varepsilon^{5/2}\log(1/\varepsilon))\). Every fixed \(\ell\ge2\) has outer size \(O(\varepsilon^2)\), with oscillation in \(\log\varepsilon\), and smooth-test moment \(O(\varepsilon^2)\).

The slower Euler branches \(r^{-2}\) and \(r^{-3}\) for \(\ell=0,1\) are excluded by regularity at the center. For example, the second radial solution is proportional to

\[
(1+\rho^2)^{-3}
\left(\log\rho+\rho^2+\frac14\rho^4\right),
\]

which is singular at \(\rho=0\). Bounded arbitrary scaled Cauchy data could include it, but smooth inner Dirichlet solutions cannot in the uncoupled model.

There is an exact nonlinear radial version. For a fixed radial source, the positive branch has opening \(a=W(0)\) and satisfies

\[
W_a'(s)=\frac{1+\sqrt{1+4f(s)W_a(s)^2}}2,
\qquad
f(s)=\frac1s\int_0^s\sigma(u)\,du.
\]

Its opening Jacobi field is

\[
\partial_aW_a(s)
=\exp\int_0^s
\frac{2f(u)W_a(u)}{\sqrt{1+4f(u)W_a(u)^2}}\,du.
\tag{12}
\]

Thus the derivative of a tested mass is \(-\pi\phi(0)/a+O(\log(1/a))\). The bounded normalization (1) forces \(a=\varepsilon+O(\varepsilon^3)\), so it permits only \(O(\varepsilon^2)\) mass changes. An opening \(a=b\varepsilon\) with fixed \(b\ne1\) is outside this class.

## Pluriharmonic opening and its finite moment

Let \(L\) be a compact analytic Lagrangian in the curved Kähler surface, and let \(w\) be its canonical potential. Any real-analytic function \(b_L>0\) on \(L\) has a unique holomorphic extension germ \(B\) with \(B|_L=b_L\): complexify local analytic coordinates on the maximally totally real surface and glue by holomorphic uniqueness. Consequently

\[
b=\operatorname{Re}B,
\qquad Db=0,
\qquad b|_L=b_L,
\qquad \partial_Nb|_L=0.
\tag{13}
\]

After shrinking the fixed tube, \(b>0\). Invariance of \(b_L\) gives invariance of the germ. The opened potential

\[
q_{\varepsilon,b}=w+\varepsilon b
\tag{14}
\]

satisfies \(Dq_{\varepsilon,b}=\kappa/2\) exactly. Therefore \(q_{\varepsilon,b}^{-1}\) is an exact source-free solution on the fixed tube for every positive parameter. This is genuine nonconstant opening freedom. A projection extension \(b_L\circ\pi\) would instead have a core source term \((\Delta_Lb_L)/(2\varepsilon b_L^2)\); the pluriharmonic extension cancels that apparent obstruction through its normal Hessian.

For a smooth test \(F\), the difference from the unit-opening profile has the finite limit

\[
\boxed{\quad
\lim_{\varepsilon\downarrow0}
\int_UF\left(
\frac1{w+\varepsilon b}-\frac1{w+\varepsilon}
\right)dV_\kappa
=-2\pi\int_LF|_L\log b_L\,dA_\kappa.
\quad}
\tag{15}
\]

In canonical Morse–Bott coordinates, \(w=|n|^2/2\) and \(b=b_L+O(|n|^2)\). The radial leading integral gives \(-2\pi\log b_L\); the normal variation of \(b\) and the higher test/volume terms tend to zero. If exact prescribed-source branches based on (14) have bounded analytic corrections converging to the same singular correction, those regular correction terms cancel by dominated convergence. Equation (15) is then their exact finite-part difference as well.

Relative to the old unit-opening profile, a fixed \(b_L\ne1\) requires

\[
H_\varepsilon|_L
=\varepsilon^{-2}\log b_L+O(1).
\]

It is therefore excluded from the bounded-inner-data conclusion (6). The arbitrary positive opening is covered by the separate proof in [opened source tube](opened-source-tube.md): parameter-dependent normal Morse coordinates restore the universal inner model, and the remaining coefficient errors have the integrable orders required by the curved theorem. That proof also establishes convergence to the common singular correction, so (15) applies to its exact fixed-source branches. Constants and the common tube depend on the selected fixed opening or compact opening-parameter family.

## A nonzero trace on the chosen surface

The earlier selection ensures that \(F_{s_*}\) changes sign near \(L\), but an opening parameter needs \(F_{s_*}|_L\not\equiv0\). This stronger condition can be arranged by a small analytic Hamiltonian perturbation, followed by the existing area-moment root adjustment.

Write \(\iota_s\) for the original analytic embeddings, and let

\[
\mathcal A(s)=\int_{L_s}F_s\,dA_{g_s},
\qquad
\mathcal A(s_*)=0,
\qquad \mathcal A'(s_*)\ne0.
\]

Suppose the trace at \(s_*\) vanishes identically. Set

\[
k=\left.\partial_s(F_s\circ\iota_s)\right|_{s_*},
\qquad
\mathcal A'(s_*)=\int_Lk\,dA.
\tag{16}
\]

The derivative includes the motion of \(L_s\); the area-density derivative drops out because the trace is zero. Let \(N\ge1\) be the least nonzero normal Taylor order of analytic \(F_{s_*}\) along \(L\). It is finite because the function is not identically zero globally. Every lower normal coefficient vanishes everywhere on \(L\). Denote its leading polynomial by \(P_y(\nu)\).

For a smooth invariant Hamiltonian with restriction \(f\) to \(L\), the normal velocity is \(\nu_f=\pm J\nabla f\). At fixed \(s_*\), the deformed trace is

\[
\tau^N p_f+O(\tau^{N+1}),
\qquad p_f(y)=P_y(\nu_f(y)).
\]

Putting \(I_f=\int_Lp_f\,dA\), the area root and its adjusted trace satisfy

\[
\begin{aligned}
s(\tau)-s_*&=-\frac{I_f}{\mathcal A'(s_*)}\tau^N+O(\tau^{N+1}),\\
F_{s(\tau)}\circ\iota_{s(\tau),\tau}
&=\tau^N\left(p_f-\frac{I_f}{\mathcal A'(s_*)}k\right)
+O(\tau^{N+1}).
\end{aligned}
\tag{17}
\]

The bracket can be made nonzero. Choose a tiny patch where \(P\ne0\), together with its disjoint \(\Gamma\)-translates, leaving a point with \(k\ne0\) outside. Prescribe \(df\) at one point to make \(P(J\nabla f)\ne0\), and support \(f\) in these patches. If \(I_f=0\), the bracket is the nonzero \(p_f\). If \(I_f\ne0\), evaluate at the point outside its support.

Approximation of the smooth invariant Hamiltonian by global analytic invariant functions in \(C^1\) preserves this nonzero coefficient, which depends continuously on its first jet. The Hamiltonian flows for \(\kappa_s\) depend analytically on \(s\), preserve the respective Lagrangian condition, and remain inside the negative-source neighborhood for sufficiently small \(\tau\). Equation (17) then gives a new fixed choice of geometry and base with

\[
\int_LF\,dA=0,
\qquad F|_L\not\equiv0.
\tag{18}
\]

The trace takes both signs. Reference and bundle remain fixed. After this one-time selection, the invariant opening

\[
b_{L,\lambda}=e^{\lambda F|_L}
\]

has the finite-part effect

\[
-2\pi\lambda\int_LF^2\,dA.
\tag{19}
\]

This has nonzero slope. Every preselected finite \(\lambda\)-interval is realized by the exact fixed-source construction in [opened source tube](opened-source-tube.md), on a common smaller tube depending on that interval. No one fixed tube or uniform bound for all \(\lambda\in\mathbb R\) follows. The opening supplies a genuine local moment parameter, while a compact exterior must still be matched.

## Component openings and the remaining matching issue

There is a local alternative requiring only constant openings. In the negative-source neighborhood, choose one \(\Gamma\)-orbit of small analytic Lagrangian tori inside \(\{F>0\}\) and another inside \(\{F<0\}\). Their small-radius areas vary continuously from zero, so the radii can be chosen with opposite nonzero coefficients \(A_++A_-=0\), where \(A_\pm=2\pi\int_{L_\pm}F\,dA\). On disjoint exact fixed-source component tubes, reparameterize the first opening by \(\varepsilon_+=b\varepsilon\) and the second by \(\varepsilon_- =\varepsilon\). The finite-part shift is then \(-A_+\log b\), without changing the local differential equation or requiring a variable-opening theorem. Uniform \(O(1)\) moment remainders and continuity already give finite positive endpoints in \(b\) with opposite total tubular moments and hence an exact tubular moment root. This statement applies wherever the individual component tube theorem is available; it supplies no compact exterior matching.

For the original single orbit of four isometric tori, every component has zero area moment separately. Constant openings, even if chosen independently, give no primitive finite-part shift. This explains why the nonconstant profile in (19), or the two-orbit alternative, adds a parameter absent from that construction.

Core shape, location, and class changes are different mechanisms. If a geometric parameter \(\tau\) changes the leading coefficient \(A(\tau)\) nondegenerately, balancing a nonzero finite part requires \(\tau\) of order \(1/\log(1/\varepsilon)\); motion on the natural \(\sqrt\varepsilon\) core scale is too small for that purpose. For class variation with \(A(s_*)=0\) and \(A'(s_*)\ne0\), the required leading drift is \(-B(s_*)/[A'(s_*)\log(1/\varepsilon)]\). Its source is the geometric source for that varying base and fixed bundle, so this is not an independent fixed-source inner parameter.

The unique normalized singular germ fixes the tube finite part for fixed source, geometry, and unit opening. If it admits a global analytic extension solving the same source equation, that extension and its finite part are fixed by analytic continuation. Bounded inner data do not restore the freely generated-source tuning. Pluriharmonic opening is now realized for the exact prescribed-source tube, and component opening and geometric variation are distinct additional possibilities. A compatible compact exterior remains the outstanding matching step.
