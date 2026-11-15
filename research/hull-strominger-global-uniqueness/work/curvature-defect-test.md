# Curvature defect test

Date: 2026-11-15. Status: the general signed estimate remains unresolved. Exact calculations below show why the earlier connection and curvature-ratio counterexamples do not refute it. In a general nondiagonal product family, every scalar-curvature contribution satisfies the proposed estimate; a weighted trace-free second-Chern term is the precise remaining obstruction. The strong complex Pogorelov model has a finite positive signed-defect limit because its leading curvature terms cancel. A genuinely curved logarithmic singularity also fails the local counterexample test after its smoothing cost is included. These are exploration derivations awaiting independent review.

## Target

For a conformally balanced metric on a complex three torus, write

\[
\begin{aligned}
E_T&=\int f|\partial\omega|^2dV_\omega,\\
E_C&=\int f|R_C|^2dV_\omega,\qquad
E_S=\int f|\Lambda_\omega R_C|^2dV_\omega,\\
I&=E_C-E_S,\qquad M=\|R_C\|_{L^\infty(\omega)}.
\end{aligned}
\]

The question is whether

\[
I\leq C M E_T
\tag{1}
\]

holds uniformly, or at least for actual flat-reference anomaly solutions. On such a solution, \(E_T=\alpha'I\); hence (1) would force flatness when \(C\alpha'M<1\). The sign matters: a large \(E_C\), a small \(E_S/E_C\), or a large coordinate-connection energy does not alone contradict (1).

## General product reduction

Let \(K\) be any Kähler metric on a complex two-torus \(Y\), put \(\rho=\det K\), and let \(h\) be any smooth positive function on \(Y\). On \(Y\times E\), set

\[
G=\operatorname{diag}(hK,\rho),
\qquad u=\log\rho,\qquad v=\log h.
\]

This includes arbitrary complex Kähler potentials; no real Hessian or diagonal assumption is imposed on \(K\). The balanced matrix has blocks \(\operatorname{adj}K\) and \(h\), so \(G\) is conformally balanced. If \(\kappa=\omega_K\), then

\[
\omega_G=h\kappa+\rho E_3,\qquad
f=(h\rho)^{-1},\qquad
f\,dV_G=h\,dV_K\wedge E_3.
\]

The two components of \(\partial\omega_G\) are orthogonal. In complex dimension two, \(|\alpha\wedge\kappa|_K^2=|\alpha|_K^2\). Therefore

\[
\boxed{\quad
E_T=V_E\int_Y\bigl(|\partial u|_K^2+|\partial v|_K^2\bigr)dV_K,
\qquad V_E=\int_E E_3.
\quad}
\tag{2}
\]

In particular, multiplying \(h\) by a constant does not change this torsion energy.

Write

\[
\mathcal R=\operatorname{Tr}R_K=-\partial\bar\partial u,
\qquad \mathcal B=-\partial\bar\partial v.
\]

The curvature blocks are \(R_K+\mathcal B I_2\) and \(\mathcal R\). Since every curvature form is supported on the base, only the \(E_3/h\) component of \(f\omega_G\) contributes to the Chern–Weil pairing. Thus

\[
\boxed{\quad
I=V_E\int_Yh^{-1}
\bigl(\operatorname{Tr}R_K^2
+2\mathcal R\wedge\mathcal B
+2\mathcal B^2+\mathcal R^2\bigr).
\quad}
\tag{3}
\]

Curvature and trace conventions are those in [curvature ratio](curvature-ratio.md). The factors of \(i\) converting the coefficient curvature to real forms do not affect the estimates below.

## Scalar contribution

Let \(N=h|R_G|_G\). The full curvature norm satisfies

\[
N^2=|R_K+\mathcal B I_2|_K^2+|\mathcal R|_K^2.
\]

Consequently

\[
|\mathcal R|_K\leq hM,
\qquad |\mathcal B|_K\leq\frac{\sqrt3}{2}hM.
\tag{4}
\]

For the second inequality use \(2\mathcal B=\operatorname{Tr}(R_K+\mathcal B I_2)-\mathcal R\). The linear map consisting of this trace minus the line component has operator norm \(\sqrt3\).

If \(F\) is a closed \((1,1)\)-form, periodic integration by parts gives, up to the fixed curvature sign convention,

\[
\int_Ye^{-v}\partial\bar\partial a\wedge F
=\int_Ye^{-v}\partial v\wedge\bar\partial a\wedge F.
\tag{5}
\]

The exterior pairing is bounded by a dimensional constant times \(|\partial v|\,|\partial a|\,|F|\). Apply (5) once to each scalar term in (3), and use (4):

\[
\begin{aligned}
\left|\int h^{-1}\mathcal R^2\right|
&\leq CM\int|\partial u|_K|\partial v|_K\,dV_K,\\
\left|\int h^{-1}\mathcal R\wedge\mathcal B\right|
+\left|\int h^{-1}\mathcal B^2\right|
&\leq CM\int|\partial v|_K^2\,dV_K.
\end{aligned}
\tag{6}
\]

Thus every term involving \(\mathcal R\) or \(\mathcal B\) obeys the desired bound. This directly controls the curvature contribution of both scalar metric factors without estimating the full coordinate connection.

Define the trace-free curvature

\[
R_K^0=R_K-\tfrac12\mathcal R I_2,
\qquad
J_0=V_E\int_Yh^{-1}\operatorname{Tr}\bigl((R_K^0)^2\bigr).
\]

Since \(\operatorname{Tr}R_K^2=\operatorname{Tr}((R_K^0)^2)+\tfrac12\mathcal R^2\), equations (2), (3), and (6) give the precise reduction

\[
\boxed{\qquad |I-J_0|\leq CM E_T.\qquad}
\tag{7}
\]

An upper bound for this weighted trace-free second-Chern pairing is the sole remaining issue within this family. When \(h\) is constant, \(J_0=0\) by the vanishing Chern classes of the torus; for variable \(h\), that topological argument no longer applies. A local Ricci-flat curvature concentration must also be correlated with the variation of \(h\) to affect this integral. No general estimate or counterexample for \(J_0\) is established here.

## Harmonic-pole calibration

The smooth normalized family in [curvature ratio](curvature-ratio.md) has

\[
\omega_q=h_q\kappa+E_3,
\qquad h_q=B_q^{-1}e^{U_q},
\qquad B_q=\langle e^{U_q}\rangle.
\]

There \(U_q=q/r^2\) on \(2q\leq r\leq R\), it is smoothed on \(r<2q\), and it has a fixed outer cutoff. The exact curvature calculation gives \(E_C\asymp B_q\), \(E_S/E_C\to0\), and hence \(I\asymp B_q>0\).

Its torsion energy is instead

\[
E_T=V_E\int_Y|\partial U_q|_\kappa^2dV_\kappa\asymp1.
\tag{8}
\]

For the lower bound, integrate \(|\partial U_q|^2=q^2/r^6\) over \(2q\leq r\leq4q\). For the upper bound, the core gradient is \(O(q^{-2})\) on volume \(O(q^4)\); the annulus integral is bounded; and the fixed cutoff contributes \(O(q^2)\).

On the harmonic annulus,

\[
|R_C|_{\omega_q}
=2B_q e^{-q/r^2}\frac q{r^4}.
\]

The substitution \(x=q/r^2\) shows that its supremum is of order \(B_q/q\). The smoothed core contributes at most \(CB_qq^{-3}e^{-c/q}\), and the outer cutoff at most \(CB_qq\). Hence

\[
M_q\asymp\frac{B_q}{q},\qquad
\boxed{\quad \frac{I_q}{M_qE_{T,q}}\asymp q\longrightarrow0.\quad}
\tag{9}
\]

If one chooses \(\alpha'=E_T/I\) merely to enforce the integrated torsion identity, then \(\alpha'M\asymp q^{-1}\to\infty\). This family therefore refutes the mean-curvature ratio bound while remaining compatible with (1) by an increasing margin. This calculation does not impose the anomaly equation.

## Complex Pogorelov cancellation

Consider the local model from [complex connection](complex-connection.md), without its periodic gluing collar:

\[
U_d(z,w)=|z|^2(|w|^2+d)^{1/4}
+\frac{16}{9}(|w|^2+d)^{3/4},
\qquad K_d=\partial\bar\partial U_d,
\qquad G_d=\rho_d(K_d\oplus1),
\]

where \(d=\delta^2\) and \(\rho_d=\det K_d\). The relevant reduced signed density, measured with coordinate Lebesgue volume, is

\[
\mathfrak i_d
=|R_{K_d}|^2+4|\operatorname{Ric}_{K_d}|^2-5s_{K_d}^2.
\tag{10}
\]

The physical threefold integral differs only by the fixed flat-volume and spectator factors. Under

\[
z=d^{1/4}Z,\qquad w=d^{1/2}W,
\]

the potential becomes \(d^{3/4}U_1\), while \(\rho_d\) becomes \(\rho_1\). The curvature norm squared scales by \(d^{-3/2}\), precisely cancelling the coordinate-volume Jacobian. A fixed polydisc therefore becomes an expanding polydisc for the \(d=1\) signed density.

An adapted \(K_d\)-unitary frame has vanishing curvature components with both holomorphic indices in the first direction. Write its remaining independent components as

\[
B=R_{1\bar1 2\bar2},\qquad
D=R_{1\bar2 2\bar2},\qquad
C=R_{2\bar2 2\bar2}.
\]

Kähler symmetry then gives

\[
|R_K|^2=4B^2+4|D|^2+C^2,
\quad
\operatorname{Ric}_K=
\begin{pmatrix}B&D\\\bar D&B+C\end{pmatrix},
\]

and the exact signed contraction is

\[
\mathfrak i_d=-8B^2-12BC+12|D|^2.
\tag{11}
\]

The entire potentially dominant \(C^2\) term cancels. A further cancellation occurs between the leading terms of \(BC\) and \(|D|^2\). For \(d=1\), put

\[
b=|z|^2,\quad t=|w|^2,\quad m=1+t,
\quad y=m^{-1},\quad v=bm^{-3/2},
\quad \rho=1+y/3+v/4.
\]

Direct differentiation and contraction give

\[
\boxed{\quad
\mathfrak i_1(b,t)
=\frac{27v(y+3)+26y^2+156y-54}
{72m^{7/2}\rho^4}.
\quad}
\tag{12}
\]

This formula, including the curvature differentiation preceding (11), is verified exactly by [curvature-defect-test.py](curvature-defect-test.py). The script uses symbolic rational arithmetic and reproduces the integral below; it is not a numerical fit.

The absolute value of (12) is integrable on \(b,t\geq0\). Integrating first in \(b\) yields

\[
\int_0^\infty\mathfrak i_1(b,t)\,db
=m^{-2}\frac{2(11y^2+66y+27)}{(y+3)^3}.
\]

Consequently

\[
\int_0^\infty\!\int_0^\infty\mathfrak i_1(b,t)\,db\,dt
=22\log\frac43-\frac72>0.
\]

Homogeneity and dominated convergence therefore give, on every fixed polydisc with positive radii,

\[
\boxed{\quad
\int\mathfrak i_d\,d\lambda_{\mathbb C^2}
\longrightarrow\pi^2\left(22\log\frac43-\frac72\right).
\quad}
\tag{13}
\]

This finite positive limit contrasts with the divergent coordinate-connection energy and divergent full curvature energy in the same local model.

The relevant denominator does not become small. The curvature at \(z=w=0\) gives \(M_d\geq c\delta^{-3/2}\), and the determinant transition shell \(|w|^2\asymp d^{2/3}\), on a fixed nonzero \(z\)-annulus, gives \(E_{T,d}\geq c\delta^{1/3}\). Thus (13) implies

\[
\boxed{\quad
\frac{I_d}{M_dE_{T,d}}=O(\delta^{7/6})\longrightarrow0
\quad}
\tag{14}
\]

for these local integrals. Periodic gluing, a fixed added normal background, and harmonic normalization introduce additional regions and terms; (13)–(14) are not asserted for the complete glued family without those estimates. Their role is to show an exact cancellation in the region that defeated the earlier connection estimate.

## Logarithmic model

A genuinely curved singular metric is obtained from [Wang–Wang, Example 1.2](https://arxiv.org/html/2407.21667#S1). Write

\[
x=\operatorname{Re}z,\qquad t=|w|^2,\qquad
m=t+d,\qquad \ell=-\tfrac12\log m,
\]

and restrict to a fixed small polydisc on which \(\ell\geq1\). Its smooth regularization is

\[
U_d=\frac{x^2}{\ell}+2m(\ell+1),\qquad
K_d=\partial\bar\partial U_d.
\]

Direct differentiation gives

\[
K_{z\bar z}=\frac1{2\ell},\qquad
\boxed{\quad
\rho_d=\det K_d
=1+\frac d{2m\ell}+\frac{x^2d}{4m^2\ell^3}>0.
\quad}
\tag{15}
\]

Thus the regularization is positive and smooth even at \(w=0\). The punctured limit has determinant one and is Ricci-flat. It is not locally flat. In fact the local holomorphic change \(z\mapsto z+c\log w\), with real constant \(c\), changes the limiting potential only by a pluriharmonic function. Its curvature norm is independent of \(x\); at \(x=0\) the exact value is

\[
|R_{K_0}|^2
=\frac{\ell^2-3\ell+3}{8|w|^4\ell^6}.
\tag{16}
\]

This supplies a nonflat Ricci-flat curvature concentration rather than a large coordinate connection in a flat metric.

## Logarithmic curvature bound

Put

\[
q=d/m,\qquad v=\frac{x^2d}{4m^2\ell^3},\qquad
\rho=1+\frac q{2\ell}+v,\qquad H=\sqrt{qv(1-q)}.
\]

Use the adapted unitary frame

\[
e_1=\sqrt{2\ell}\,\partial_z,\qquad
e_2=(2\ell\rho)^{-1/2}
\left(\partial_w-\frac{x\bar w}{m\ell}\partial_z\right).
\]

Rotations in \(w\), imaginary translations in \(z\), and reflection in \(x\) permit evaluation at \(w,x\geq0\) for norm estimates. Let \(A,D,E,B,F,C\) denote the six independent curvature coefficients with alternating holomorphic and antiholomorphic index patterns \(1111,1112,1212,1122,1222,2222\). Exact differentiation gives

\[
\begin{aligned}
A&=\frac{1-q}{8m\ell^3\rho},
&D&=\frac{H}{4m\ell^{5/2}\rho^{3/2}},\\
E&=\frac{(1-q)(\ell-\frac32-\frac q{2\ell}-(\ell+1)v)}
{4m\ell^3\rho^2},
&B&=\frac{P_B}{8m\ell^3\rho^2},\\
F&=-\frac{HP_F}{2m\ell^{5/2}\rho^{5/2}},
&C&=\frac{P_C}{8m\ell^3\rho^3},
\end{aligned}
\]

where

\[
\begin{aligned}
P_B={}&-1+q-q^2-2\ell q+\frac{q^2-q}{2\ell}
+(2\ell q-1+q)v,\\
P_F={}&-2\ell+\tfrac32-\tfrac q2+\frac q{2\ell}+v,\\
P_C={}&1+q-q^2+q^3+4\ell q^2\\
&+\bigl(8\ell^2(3q-2)+8\ell(1-q)^2-4q^2\bigr)v
+8\ell q(\ell-1)v^2.
\end{aligned}
\tag{17}
\]

The accompanying [exact curvature script](curvature-defect-log.py) derives these components directly from the potential. Since \(0\leq q\leq1\), \(\ell\geq1\), and \(\rho\asymp1+v\), the polynomial degrees in (17) give the uniform estimate

\[
|A|+|B|+|C|+|D|+|E|+|F|
\leq\frac{C}{m\ell\rho}.
\]

Consequently

\[
\boxed{\quad
|R_{K_d}|^2+|\operatorname{Ric}_{K_d}|^2
\leq\frac{C}{m^2\ell^2\rho^2}.
\quad}
\tag{18}
\]

For \(G_d=\rho_d(K_d\oplus1)\), its full curvature energy uses the flat-volume integrand \(|R_{K_d}|^2+5|\operatorname{Ric}_{K_d}|^2\). Define \(L=\log(1/\delta)\), so \(\ell=L\) at \(w=0\), and

\[
W=\frac{2m\ell^{3/2}}{\sqrt d}.
\]

The determinant obeys \(\rho\geq1+(x/W)^2\), and hence \(\int_{\mathbb R}\rho^{-2}dx\leq CW\). Integrating (18) first in \(x\), then in the bounded imaginary \(z\)-direction and the normal radial variable, yields

\[
\begin{aligned}
E_C(G_d)
&\leq\frac C{\sqrt d}\int_d^{r_0^2+d}\frac{dm}{m\sqrt\ell}\\
&\leq C d^{-1/2}\sqrt L.
\end{aligned}
\tag{19}
\]

This estimate retains the shrinking concentration width in \(x\), which a pointwise supremum estimate would lose.

## Logarithmic denominator

At \(w=0\), choose \(x=2\sqrt d\,L^{3/2}\). Then \(q=v=1\), \(\rho=2+1/(2L)\), and (17) gives

\[
B=-\frac1{8dL^3\rho^2},\qquad
C=\frac{2L-1}{2dL^2\rho^2}.
\]

Thus the second Ricci eigenvalue \(B+C\) is at least \(c/(dL)\). The third curvature block of \(G_d\) is this Ricci form, so no cancellation with another block is possible. Since \(\rho\) is bounded at this point,

\[
M_d\geq\frac c{dL}.
\tag{20}
\]

There is also a lower bound for torsion energy. Set \(p=d/(2m\ell)\), so \(\rho=1+p+v\). Completing the square with the same adapted frame gives

\[
\rho|\partial\log\rho|_{K_d}^2
=\frac{d\,v}{2m^2\ell^2\rho}
+\frac{t}{2\ell m^2\rho^2}
\left[\left(1-\frac1{2\ell}\right)p
+\left(2-\frac1{2\ell}\right)v\right]^2.
\tag{21}
\]

On a fixed nonzero \(x\)-interval and the band

\[
\sqrt d\,L^{-3/2}\leq m\leq2\sqrt d\,L^{-3/2},
\]

one has \(\ell\asymp L\), \(t\asymp m\), and \(v\) bounded above and below by positive constants. Integrating the second term in (21) therefore gives

\[
E_{T,d}\geq c/L.
\tag{22}
\]

Combining (19), (20), and (22), and using \(E_S\leq3E_C\), proves

\[
\boxed{\quad
\frac{|E_C-E_S|}{M_dE_{T,d}}
\leq C\sqrt d\,L^{5/2}
=C\delta\bigl(\log(1/\delta)\bigr)^{5/2}
\longrightarrow0.
\quad}
\tag{23}
\]

These are local polydisc estimates. They show that the natural positive regularization of this genuinely curved singularity also fails to violate the signed estimate. They do not assert a periodic gluing theorem for this logarithmic model or a global proof of (1).

## Remaining obstruction

No counterexample to (1), and no uniform proof of it for the unrestricted normalized torus class, is obtained here. The scalar balanced counterexample has ratio (9), the nondiagonal complex Pogorelov core has ratio (14), and the genuinely curved logarithmic model has ratio (23), all tending to zero rather than infinity.

For the general product family, equation (7) separates the controlled scalar-curvature terms from the weighted trace-free second-Chern pairing. Ordinary flat-frame transgression estimates that last pairing with the full coordinate connection and therefore encounter the previously disproved nonlinear Korn estimate. A proof must use an additional cancellation, or control that weighted pairing by another argument. The calculations here do not replace that missing step.
