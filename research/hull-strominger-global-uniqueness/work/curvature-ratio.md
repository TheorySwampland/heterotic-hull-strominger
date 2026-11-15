# Curvature energy ratio

## Status

The proposed universal off-shell lower bound for \(E_S/E_C\) is false, even on one fixed product complex three-torus with exactly fixed full harmonic mean. A smooth scalar balanced family constructed below has \(E_S/E_C\to0\). Its proof uses a harmonic pole in four real dimensions and an exponential weight that suppresses the pole's smoothing cost. The metrics are not anomaly solutions, so the result does not rule out a solution-specific lower bound or settle the original uniqueness problem.

The earlier exact conformal Kähler reductions, the determinant-oscillation lower bound, and its curvature-gap consequence for actual solutions remain valid. The radial smoothing calculation also remains a valid obstruction to that particular construction. These are exploration derivations awaiting separate review.

Write

\[
E_C(G)=\int_X f|R_G|_G^2\,dV_G,\qquad
E_S(G)=\int_X f|\Lambda_G R_G|_G^2\,dV_G,
\qquad f=(\det G)^{-1/2}.
\]

Curvature coefficients and exterior norms use the convention in [integrated Hull energy](hull-energy.md): the coefficient contraction is Hermitian, and the harmless factor \(i\) identifying it with \(\Lambda R\) does not affect its norm. Let \(dV_0\) be the constant volume form normalized by \(dV_K=(\det K)dV_0\). Any alternative constant normalization multiplies both energies equally.

## Conformal reduction

Let \(K\) be a Kähler metric on a complex three-torus and set

\[
\rho=\det K,\qquad u=\log\rho,\qquad G=\rho K.
\]

Then \(G\) is conformally balanced. Denote the Ricci form coefficients and scalar contraction of \(K\) by

\[
\mathcal R=-\partial\bar\partial u,\qquad
s=\Lambda_K\mathcal R.
\]

Thus \(\operatorname{Tr}R_K=\mathcal R\), and Kähler symmetry identifies \(\Lambda_KR_K\) with the endomorphism associated to \(\mathcal R\). The conformal connection and curvature formulas give

\[
A_G=A_K+\partial u\,I_3,\qquad
R_G=R_K+\mathcal R\,I_3,
\qquad
\Lambda_GR_G=\rho^{-1}(\mathcal R^\sharp+sI_3).
\]

Consequently

\[
\begin{aligned}
|R_K+\mathcal R I_3|_K^2
&=|R_K|_K^2+5|\mathcal R|_K^2,\\
|\mathcal R^\sharp+sI_3|_K^2
&=|\mathcal R|_K^2+5s^2.
\end{aligned}
\]

There are two inverse base metrics in the curvature norm, so changing \(K\) to \(G\) contributes \(\rho^{-2}\); the endomorphism norm is unchanged by scalar rescaling of the fiber metric. Since

\[
f=\rho^{-2},\qquad dV_G=\rho^3dV_K,
\]

the energies reduce exactly to

\[
\boxed{
\begin{aligned}
E_C(G)
&=\int_X\rho^{-1}\bigl(|R_K|_K^2+5|\mathcal R|_K^2\bigr)dV_K
=\int_X\bigl(|R_K|_K^2+5|\mathcal R|_K^2\bigr)dV_0,\\
E_S(G)
&=\int_X\rho^{-1}\bigl(|\mathcal R|_K^2+5s^2\bigr)dV_K
=\int_X\bigl(|\mathcal R|_K^2+5s^2\bigr)dV_0.
\end{aligned}}
\tag{1}
\]

In particular, the Kähler volume form does not remain in the final expressions. A local Ricci-flat Kähler metric can have \(E_S=0\) and nonzero curvature, so there is no pointwise comparison between these integrands.

## Determinant control

On a compact Kähler torus, vanishing of the Chern classes and the pointwise Kähler wedge identities imply

\[
\int_X|R_K|_K^2\,dV_K
=\int_X|\mathcal R|_K^2\,dV_K
=\int_Xs^2\,dV_K.
\tag{2}
\]

For the first equality, integrate \(\operatorname{Tr}(R_K\wedge R_K)\wedge\omega_K\) and use \(\Lambda_KR_K=\mathcal R^\sharp\). For the second, integrate \(\mathcal R\wedge\mathcal R\wedge\omega_K\). The same identities hold on a Kähler two-torus without the extra factor \(\omega_K\).

Let the common value in (2) be \(I\). Both unweighted brackets in (1), integrated against \(dV_K\), have integral \(6I\). Therefore, if \(E_C(G)>0\),

\[
\boxed{\quad
\frac{E_S(G)}{E_C(G)}\geq
\frac{\min_X\rho}{\max_X\rho}.
\quad}
\tag{3}
\]

If \(I=0\), then \(K\) is flat and both energies vanish. Estimate (3) is independent of the eigenvalue ratio but still depends on determinant oscillation. Fixed full harmonic mean has not been used to bound that oscillation.

## Modified balanced family

Let \(K\) now be a Kähler metric on a complex two-torus, independent of the third complex coordinate. Put

\[
\rho=\det K,\quad h=\rho+T,\quad T\geq0,\qquad
G_T=\operatorname{diag}(hK,\rho).
\]

The metric is conformally balanced: \(\sqrt{\det G_T}\,G_T^{-1}\) has blocks \(\rho K^{-1}\) and \(h\); the first is the Kähler cofactor and the second is independent of the third coordinate. Moreover,

\[
f=(h\rho)^{-1},\qquad f\,dV_{G_T}=h\,dV_K\,dV_{0,3}.
\]

Suppress the constant volume of the third factor. Define

\[
\mathcal R=-\partial\bar\partial\log\rho,\quad
\mathcal B=-\partial\bar\partial\log h,\quad
s=\Lambda_K\mathcal R,\quad b=\Lambda_K\mathcal B.
\]

The curvature blocks are \(R_K+\mathcal B I_2\) and \(\mathcal R\). All curvature two-form indices lie in the first two complex directions. Hence

\[
\boxed{
\begin{aligned}
E_C(G_T)
&=\int h^{-1}\left(
|R_K|^2+|\mathcal R|^2
+2\langle\mathcal R,\mathcal B\rangle+2|\mathcal B|^2
\right)dV_K,\\
E_S(G_T)
&=\int h^{-1}\left(
|\mathcal R|^2+s^2+2sb+2b^2
\right)dV_K.
\end{aligned}}
\tag{4}
\]

All norms and contractions inside these brackets use \(K\). The curvature of the third line is included; omitting it would change both formulas.

For each fixed smooth nonflat \(K\), as \(T\to\infty\), one has \(\mathcal B=O(T^{-1})\) and \(h^{-1}=T^{-1}+O(T^{-2})\). Equations (2) and (4) give

\[
\lim_{T\to\infty}\frac{E_S(G_T)}{E_C(G_T)}=1.
\tag{5}
\]

This is a statement for fixed \(K\); it does not exclude a joint degeneration of \(K\) and \(T\).

## Rank-one conformal term

The scalar factors in (4) cannot by themselves conceal a large curvature term from the mean curvature. To see this, write

\[
q=\frac\rho h,\qquad P=\partial u\otimes\bar\partial u,
\qquad u=\log\rho.
\]

Then

\[
\mathcal B=q\mathcal R-q(1-q)P,
\qquad |P|_K=\Lambda_KP.
\]

Decompose \(\mathcal R=\mathcal R_0+\tfrac{s}{2}I_2\), and set \(\ell=b+s/2\). The mean-curvature bracket in (4) is exactly

\[
\mathcal S=|\mathcal R_0|^2+s^2+2\ell^2\geq|\mathcal R|^2.
\tag{6}
\]

The full-curvature bracket is

\[
\mathcal C=|R_K|^2+\tfrac12|\mathcal R|^2
+2|\mathcal B+\tfrac12\mathcal R|^2.
\]

Put \(L=\mathcal B+\tfrac12\mathcal R\). Its primitive part obeys

\[
|L_0|
\leq\frac32|\mathcal R_0|
+\frac{\frac32|s|+|\ell|}{\sqrt2},
\]

because \(|P_0|=(\Lambda_KP)/\sqrt2\) in complex dimension two and \(q(1-q)\Lambda_KP=(q+\tfrac12)s-\ell\). Weighted Cauchy–Schwarz gives \(|L_0|^2\leq\tfrac{29}{8}\mathcal S\). Therefore

\[
\boxed{\qquad
\mathcal C\leq|R_K|^2+\frac{31}{4}\mathcal S.
\qquad}
\tag{7}
\]

Thus a small ratio in this family would require weighted Kähler curvature that is large compared with the Ricci terms. The additional rank-one gradient term in \(\mathcal B\) does not supply an independent escape mechanism.

## Radial smoothing obstruction

A genuinely curved Ricci-flat local model is available from the radial Eguchi–Hanson potential. The following calculation shows why its simplest smooth-origin regularization does not produce a small ratio.

On \(\mathbb C^2\), put \(s=|z|^2+|w|^2\) and take \(K_\epsilon=\partial\bar\partial F_\epsilon(s)\), where

\[
\lambda=F_\epsilon'(s)=\sqrt{1+(s+\epsilon)^{-2}},
\qquad \epsilon>0.
\]

The radial and tangential metric eigenvalues are

\[
\mu=\lambda+s\lambda',\qquad\lambda,
\]

and a direct calculation gives

\[
\rho_\epsilon=\lambda\mu
=1+\frac\epsilon{(s+\epsilon)^3}>0.
\tag{8}
\]

Thus \(K_\epsilon\) is smooth and positive at the origin. For a general radial Kähler metric define

\[
x=\log s,\qquad H=s\lambda,\qquad p=\frac\mu\lambda,
\qquad u=\log\rho=\log p+2\log H-2x.
\]

In a unitary frame whose first vector is radial, the independent normalized curvature coefficients are

\[
A=R_{1\bar1 1\bar1}=\frac{p_x-u_{xx}}{pH},\qquad
B=R_{1\bar1 2\bar2}=-\frac{p_x}{pH},\qquad
C=R_{2\bar2 2\bar2}=\frac{2(1-p)}H.
\tag{9}
\]

Kähler symmetry supplies four entries equal to \(B\), so

\[
|R_K|^2=A^2+4B^2+C^2,
\qquad
|\mathcal R|^2=(A+B)^2+(B+C)^2.
\]

For the limiting punctured metric \(\epsilon=0\),

\[
A=C=\frac{2}{(1+s^2)^{3/2}},\qquad
B=-\frac{2}{(1+s^2)^{3/2}},
\]

so it is Ricci-flat and genuinely nonflat:

\[
|R_K|^2=\frac{24}{(1+s^2)^3}.
\tag{10}
\]

This differs fundamentally from the locally flat branched-coordinate connection examples. Its curvature energy on a fixed Euclidean ball is finite.

For \(\epsilon>0\), writing \(M=s+\epsilon\), the coefficients in (9) satisfy

\[
C=\frac{2}{(1+M^2)^{3/2}},\qquad
B=\frac{\epsilon(1+3M^2)-2M^3}
{(\epsilon+M^3)(1+M^2)^{3/2}}.
\tag{11}
\]

Both are uniformly bounded in absolute value by \(2\). Set

\[
q_1=\frac{u_{xx}}{pH},\qquad q_2=\frac{u_x}H.
\]

Then \(A=-q_1-B\), \(B+C=-q_2\), and \(q_2\) is uniformly bounded. On the transition scale \(s=\epsilon^{1/3}v\), with \(v\) in a fixed compact subset of \((0,\infty)\),

\[
H\longrightarrow1,\qquad
\epsilon^{-2/3}p\longrightarrow v^2+v^{-1},\qquad
\epsilon^{2/3}q_1\longrightarrow
\frac{9v^4}{(1+v^3)^3}.
\tag{12}
\]

The flat radial volume is a constant multiple of \(s\,ds\). Consequently, on every fixed ball containing the origin,

\[
I_\epsilon:=\int q_1^2\,dV_0
\geq c\epsilon^{-2/3}\longrightarrow\infty.
\]

Apply (1) to \(G_\epsilon=\rho_\epsilon(K_\epsilon\oplus1)\). Its flat-volume curvature integrands are

\[
\begin{aligned}
|\mathcal R|^2+5s_K^2
&=6q_1^2+10q_1q_2+6q_2^2,\\
|R_K|^2+5|\mathcal R|^2
&=6q_1^2+2q_1B+5B^2+C^2+5q_2^2,
\end{aligned}
\]

where \(s_K=-(q_1+q_2)\). Uniform boundedness of \(B,C,q_2\) and Cauchy–Schwarz therefore imply

\[
E_S(G_\epsilon)=6I_\epsilon+O(\sqrt{I_\epsilon}+1),\qquad
E_C(G_\epsilon)=6I_\epsilon+O(\sqrt{I_\epsilon}+1).
\]

In particular,

\[
\boxed{\quad
\frac{E_S(G_\epsilon)}{E_C(G_\epsilon)}\longrightarrow1.
\quad}
\tag{13}
\]

The smoothing shell contributes a dominant curvature component in one radial base direction. The finite Ricci-flat curvature energy of the punctured model is overwhelmed by that shell. Any gluing collar whose two relevant energies remain uniformly bounded would preserve (13), rather than produce a small ratio.

## Solution consequence

Now assume that \(G=\rho K\) is an actual solution in the flat-reference, zero-gauge-curvature setting of [integrated Hull energy](hull-energy.md). Its solution-specific estimate is

\[
E_S(G)\leq C_{\dim}\varepsilon(1+\varepsilon)E_C(G),
\qquad
\varepsilon=\alpha'\|R_G\|_{L^\infty(G)}.
\]

Define the determinant oscillation

\[
\chi_\rho=\frac{\max_X\rho}{\min_X\rho}
=\left(\frac{\max_X\det G}{\min_X\det G}\right)^{1/4}
=\left(\frac{\max_X f}{\min_X f}\right)^{1/2}.
\]

If \(E_C(G)>0\), combining this estimate with (3) yields

\[
1\leq C_{\dim}\varepsilon(1+\varepsilon)\chi_\rho.
\]

Since \(\chi_\rho\geq1\), there is a positive dimensional constant \(c_{\dim}\) such that

\[
\boxed{\qquad
\alpha'\|R_G\|_{L^\infty(G)}\,\chi_\rho<c_{\dim}
\quad\Longrightarrow\quad G\text{ is flat}.
\qquad}
\tag{14}
\]

Indeed, choose \(c_{\dim}\leq1\) sufficiently small. The hypothesis then gives \(\varepsilon<1\) and contradicts the preceding inequality unless \(E_C(G)=0\). In that case \(R_G=0\). Since \(\operatorname{Tr}R_G=4\mathcal R\), one has \(\mathcal R=0\), so \(u\) is constant on the compact torus and \(R_K=0\). Fixed full harmonic mean identifies the resulting constant flat metric with the prescribed flat reference.

No sharp or numerical value is asserted for \(c_{\dim}\). This gap applies to arbitrary complex Kähler \(K\) in the conformal family; it does not require a real Hessian ansatz, a product decomposition, or an eigenvalue-ratio bound. It remains a determinant-oscillation gap, rather than an unrestricted intrinsic curvature gap.

## Scalar balanced family

Fix a product complex three-torus \(X=Y\times E\), where \(Y\) is a flat complex two-torus. Use

\[
\kappa=i\,dz^1\wedge d\bar z^1+i\,dz^2\wedge d\bar z^2,
\qquad E_3=i\,dz^3\wedge d\bar z^3,
\qquad \omega_0=\kappa+E_3.
\]

Normalize the fixed holomorphic volume form so that its norm at \(\omega_0\) is one. For any smooth positive function \(h\) on \(Y\), set

\[
\omega_h=h\kappa+E_3,
\qquad u=\log h.
\]

The metric matrix is \(\operatorname{diag}(h,h,1)\), so \(f=h^{-1}\) and

\[
f\omega_h^2=h\kappa^2+2\kappa\wedge E_3.
\]

This form is closed: \(h\) depends only on the four real coordinates of \(Y\), and \(\kappa^2\) already has top degree there. Thus every \(\omega_h\) in this family is conformally balanced. Moreover,

\[
H_0\omega_h=\langle h\rangle_Y\kappa+E_3,
\]

where \(\langle\cdot\rangle_Y\) denotes the flat average. Enforcing \(\langle h\rangle_Y=1\) fixes the entire harmonic projection to \(\omega_0\).

The curvature matrix has two identical nonzero entries:

\[
R_h=\operatorname{diag}(-\partial\bar\partial u,-\partial\bar\partial u,0).
\]

Write

\[
\mathcal H(u)=(u_{i\bar j})_{1\leq i,j\leq2},
\qquad \Delta_{\mathbb C}u=u_{1\bar1}+u_{2\bar2},
\qquad |\mathcal H(u)|^2=\sum_{i,j=1}^2|u_{i\bar j}|^2.
\]

All these coefficients use the fixed flat complex frame on \(Y\). There are two inverse base metrics in the curvature norm, and the diagonal endomorphism norm is unaffected by \(h\). Since \(dV_{\omega_h}=h^2dV_\kappa\wedge E_3\), one obtains

\[
\begin{aligned}
E_C(\omega_h)&=2V_E\int_Y h^{-1}|\mathcal H(u)|^2\,dV_\kappa,\\
E_S(\omega_h)&=2V_E\int_Y h^{-1}(\Delta_{\mathbb C}u)^2\,dV_\kappa,
\qquad V_E=\int_E E_3.
\end{aligned}
\tag{15}
\]

In particular, replacing \(h\) by a positive constant multiple changes both energies by the same factor and preserves their ratio.

## Smooth harmonic pole

Choose an embedded flat coordinate ball of radius \(2R\) in \(Y\), with center at the origin and

\[
r^2=|z^1|^2+|z^2|^2.
\]

Let \(\chi(r)\) be a fixed smooth radial cutoff taking values in \([0,1]\), equal to one for \(r\leq R\), and zero for \(r\geq2R\). Choose a smooth positive function \(\Psi:[0,\infty)\to(0,\infty)\) such that

\[
\Psi(s)=1\quad(0\leq s\leq1),\qquad
\Psi(s)=s^{-1}\quad(s\geq4),\qquad
\Psi(s)\geq\tfrac14\quad(0\leq s\leq4).
\]

For sufficiently small \(q>0\), define

\[
U_q(x)=q^{-1}\chi(r)\Psi(r^2/q^2)
\tag{16}
\]

inside the coordinate ball and extend it by zero elsewhere. This is a smooth nonnegative function on the fixed torus for every \(q>0\). It is constant at the center and obeys

\[
U_q=\frac{q}{r^2}
\qquad\text{on }2q\leq r\leq R.
\]

Use ordinary coordinate Lebesgue measure \(d^4x\) on \(Y\); with the convention above, \(dV_\kappa=4d^4x\). Set

\[
N_q=\int_Y e^{-U_q}(\Delta_{\mathbb C}U_q)^2\,d^4x,
\qquad
D_q=\int_Y e^{-U_q}|\mathcal H(U_q)|^2\,d^4x.
\]

The smoothed core \(r\leq2q\) satisfies

\[
U_q\geq\frac1{4q},\qquad
|\mathcal H(U_q)|+|\Delta_{\mathbb C}U_q|\leq Cq^{-3}.
\]

Its volume is \(O(q^4)\), so its contribution to each energy is at most

\[
Cq^{-2}e^{-1/(4q)}.
\tag{17}
\]

On the fixed cutoff annulus \(R\leq r\leq2R\), one has \(U_q=q\chi(r)/r^2\), and all second derivatives are \(O(q)\). Since \(U_q\geq0\), that annulus contributes \(O(q^2)\) to each energy.

On the intervening annulus, put \(t=r^2\). The function \(q/t\) has complex Hessian eigenvalues \(q/t^2\) and \(-q/t^2\). Therefore

\[
\Delta_{\mathbb C}U_q=0,
\qquad |\mathcal H(U_q)|^2=\frac{2q^2}{r^8}.
\]

Using the area \(2\pi^2\) of the unit three-sphere and substituting \(s=q/r^2\) gives the exact annular integral

\[
\begin{aligned}
\int_{2q\leq r\leq R}e^{-U_q}|\mathcal H(U_q)|^2d^4x
&=4\pi^2q^2\int_{2q}^R e^{-q/r^2}r^{-5}\,dr\\
&=2\pi^2\int_{q/R^2}^{1/(4q)}s e^{-s}\,ds
\longrightarrow2\pi^2.
\end{aligned}
\tag{18}
\]

Combining the three regions proves

\[
\boxed{\qquad
N_q=O(q^2)+O\!\left(q^{-2}e^{-1/(4q)}\right),
\qquad D_q\longrightarrow2\pi^2.
\qquad}
\tag{19}
\]

The positive denominator comes from a harmonic annulus, while its nonzero Laplacian is confined to the exponentially suppressed inner core and the small-amplitude outer cutoff. No singular metric is included in the family; every parameter value \(q>0\) is smooth.

## Fixed harmonic normalization

Define

\[
B_q=\langle e^{U_q}\rangle_Y,
\qquad h_q=B_q^{-1}e^{U_q},
\qquad \omega_q=h_q\kappa+E_3.
\]

Then \(h_q>0\), \(\langle h_q\rangle_Y=1\), and

\[
d(\|\Omega\|_{\omega_q}\omega_q^2)=0,
\qquad H_0\omega_q=\omega_0
\]

for every \(q>0\). Since \(\log h_q=U_q-\log B_q\), its second derivatives equal those of \(U_q\), while \(h_q^{-1}=B_qe^{-U_q}\). Equation (15) therefore becomes

\[
E_C(\omega_q)=8V_EB_qD_q,
\qquad
E_S(\omega_q)=8V_EB_qN_q.
\]

The possibly large normalization factor cancels exactly, giving

\[
\boxed{\qquad
\frac{E_S(\omega_q)}{E_C(\omega_q)}
=\frac{N_q}{D_q}\longrightarrow0.
\qquad}
\tag{20}
\]

Thus there is no positive constant \(c\), even one allowed to depend on this fixed torus and its fixed harmonic mean, for which \(E_S\geq cE_C\) holds for all smooth positive conformally balanced metrics with that normalization. Statement (20) concerns a ratio; it does not assert that the normalized numerator \(E_S(\omega_q)\) tends to zero, because \(B_q\) also varies.

## Remaining question

The universal off-shell lower bound proposed after [integrated Hull energy](hull-energy.md) is disproved by (20). Conformal balance and fixed full harmonic normalization cannot by themselves rule out a small mean-curvature energy fraction.

The determinant-controlled comparison (3) and the actual-solution curvature gap (14) remain valid in their stated conformal Kähler family. The scalar metrics in (20) belong to the elliptic-factor family already proved rigid under the full anomaly equation in [explicit branch](explicit-branch.md); they do not supply anomaly solutions or a counterexample to the original uniqueness proposition. A lower bound restricted to actual solutions, or an argument using additional anomaly identities, remains possible.
