# Maurer norm and narrow carrier band

Date: 2026-11-15. These working derivations await separate review.

The constant Maurer norm does not by itself force a coherent character gauge. However, retaining the unaveraged positive transport equations closes every remaining positive branch of carrier width at most three. A separate degree argument excludes \(N\le2m\). Thus any surviving positive-carrier seed must satisfy

\[
0<M<N-m,\qquad N>2m,\qquad N-m\ge4.
\]

These exclusions allow arbitrary Laurent amplitudes in the transverse variables; no rotating-profile ansatz is imposed. The wider-band cancellation problem remains open, and no exact balanced survivor has been constructed.

## Normalized equations

Use the strict-positive normalization of [the positive-carrier note](triangular-positive.md):

\[
h=\sum_{r=m}^{N}u_rt^r,\qquad
f=\sum_{r=1}^{M}f_rt^r,
\qquad
g_r=\frac{\bar D u_r}{r\bar\zeta},
\qquad
\partial_1t=\zeta t,
\]

where \(D=\partial_2\), the transverse transport \(E=D_3\) has constant coefficients, and all zero factor entries vanish. The established conclusions include

\[
0<M<N-m,\qquad
u_N=B\chi_\rho,\qquad f_M=A\chi_{-\rho},
\qquad E\chi_\rho=0,
\tag{1}
\]

with \(A,B\ne0\), and a nonzero \(D\)-eigenvalue for \(\chi_\rho\).

The quadratic transport coefficient is

\[
Q_\ell
=\sum_{r-s=\ell}
\left(\frac rs u_rD\bar u_s+\bar u_sDu_r\right).
\tag{2}
\]

Balance reads

\[
Eu_\ell+Q_\ell=0\quad(\ell>0),
\qquad
Q_{-\ell}=\zeta\ell\,\bar f_\ell\quad(\ell>0).
\tag{3}
\]

The unforced high moments, together with the top unit in (1), make the lower endpoint coherent in the \(z_2\) variable. Rephase the carrier by \(\chi_\rho^{1/N}\), after a finite cover. We may then write

\[
u_m=a(z_3),\qquad u_N=b\in\mathbb C^\times.
\tag{4}
\]

This is an algebraic rephasing, not an unsupported invariance claim about the metric. Formula (2) is unchanged: the extra coherent derivative terms in its two summands cancel. The \(E\)-transport is unchanged because \(E\chi_\rho=0\). The required negative forcing from \(f_M\) remains a nonzero single character annihilated by \(E\).

We also use

\[
\sum_r|u_r|^2
\quad\text{is independent of }z_2.
\tag{5}
\]

If a finite Laurent function \(x\) obeys
\(|x-x_0(z_3)|^2=c(z_3)\), Laurent factorization over the fraction field of the \(z_3\) variables makes

\[
x=x_0(z_3)+v(z_3)\chi_p(z_2).
\tag{6}
\]

Thus a circle-valued Laurent coefficient has one character after its center is removed. This scalar fact is used only when the equations really reduce the remaining coefficient to such a circle; it is not applied to a general vector-valued sphere map.

## A broad band exclusion

**Proposition.** A nonflat solution in this positive branch must satisfy \(N>2m\).

The positive quadratic transport has degree at most \(N-m\). If \(N<2m\), this lies below the first \(h\)-carrier. Equation (3) then gives \(Eu_r=0\) for every supported \(r\).

If \(N=2m\), only \(u_m\) could have nonzero transport. But \(M<N-m=m\) gives \(Q_{-m}=0\). The unique endpoint-pair reciprocity from the face argument gives \(Q_m=0\) as well. Equivalently, in the coherent endpoint normalization (4), both endpoint derivatives in (2) vanish. Again \(Eu_r=0\) for all \(r\).

The exact formulas for \(g\) and the nonzero \(f\)-carriers then give \(Eg=Ef=0\). The full metric has a complex translation symmetry and is excluded by elliptic-translation rigidity. This proves the proposition.

## Complete exclusion of width at most three

**Theorem.** There is no nonflat full positive-coupling solution in the positive branch with \(N-m\le3\).

Width at most one is impossible already from \(0<M<N-m\). For widths two and three, the argument below handles all transverse Laurent amplitudes.

### Width two

The broad band proposition leaves only \(m=1,N=3,M=1\). Write

\[
h=a(z_3)t+x\,t^2+b\,t^3.
\]

Equation (5) makes \(|x|^2\) independent of \(z_2\), so \(x=v(z_3)\chi_p(z_2)\). If \(p=0\), then \(Q_{-1}=0\), contradicting \(f_1\ne0\). If \(p\ne0\), the coefficient

\[
Q_{-1}=\frac a2D\bar x+\bar bDx
\]

contains both opposite nonzero characters, with nonzero coefficients wherever \(a,v\ne0\). But (3) requires it to be the single character \(\zeta\bar f_1\). This is impossible. The identity extends across exceptional \(z_3\) values by Laurent analyticity.

### Width three and \(M=1\)

Write

\[
h=a(z_3)t^m+x\,t^{m+1}+y\,t^{m+2}+b\,t^{m+3}.
\]

The conserved moment at \(k=m+2\) gives

\[
y=C(z_3)-\gamma\frac b{\bar a}\bar x,
\qquad \gamma=\frac{m+2}{m},
\tag{7}
\]

on the generic stratum \(a\ne0\). Combining (7) with (5) completes a positive square and gives (6).

The positive order-two coefficient simplifies exactly:

\[
Q_2
=\bar aDy+\frac{m+3}{m+1}bD\bar x
=-\frac{2b}{m(m+1)}D\bar x.
\tag{8}
\]

If \(p\ne0\) in (6), the right side has the character \(-p\). The term \(Eu_2\) has only characters \(0,p\) when \(m=1\), only character \(0\) when \(m=2\), and is absent when \(m\ge3\). It cannot cancel the nonzero \(-p\) coefficient. Hence \(x\), and then \(y\), are independent of \(z_2\).

All \(u_r\) are now independent of \(z_2\), so every negative \(Q\)-coefficient vanishes, contradicting the positive \(f\)-carrier. No chosen parametrization of \(x\) was assumed; (6) followed from the full norm and moment equations.

### Width three, \(M=2\), and \(m\ge2\)

Now the order-two equation has

\[
Q_2=D\left(\bar a y+R b\bar x\right),
\qquad R=\frac{m+3}{m+1}.
\]

The corresponding \(u_2\) is \(a(z_3)\) when \(m=2\), and absent when \(m>2\). Averaging \(Eu_2+Q_2=0\) over the \(z_2\)-torus gives \(Eu_2=0\), so \(Q_2=0\). Therefore

\[
y=C(z_3)-R\frac b{\bar a}\bar x.
\tag{9}
\]

The norm again gives (6). In \(Q_1\), the unique quadratic term in \(\bar x\) is

\[
-R\left(1+\frac{m+2}{m+1}\right)
\frac b{\bar a}\,\bar xD\bar x.
\]

If \(p\ne0\), its character \(-2p\) has nonzero coefficient proportional to \(\bar v^{\,2}\). Every other term has only characters \(p,-p\), or zero. Since \(u_1=0\), the positive equation requires \(Q_1=0\), a contradiction. Thus \(x,y\) are independent of \(z_2\), again forcing every positive \(f\)-carrier to vanish.

### Width three, \(M=2\), and \(m=1\)

This last case has

\[
h=a(z_3)t+x\,t^2+y\,t^3+b\,t^4.
\]

Write the top negative forcing as
\[
Q_{-2}=C\chi_\sigma,\qquad
C\ne0,\quad E\chi_\sigma=0,\quad
D\chi_\sigma=\lambda\chi_\sigma,\quad\lambda\ne0.
\]

The top positive equation gives \(Ey=0\). Integrating the negative order-two equation in \(z_2\) gives

\[
x=K\chi_\sigma-\frac{a}{3\bar b}\bar y+F(z_3),
\qquad K=\frac{C}{\bar b\lambda}\ne0.
\tag{10}
\]

The positive order-two equation is

\[
Ex=-\bar aDy-2bD\bar x.
\]

Substituting (10), and using \(Ey=E\chi_\sigma=0\), gives

\[
-\frac{a'}{3\bar b}\bar y+F'
=-\frac{\bar a}{3}Dy
+2b\bar K\lambda\chi_{-\sigma}.
\tag{11}
\]

Here \(a'=\partial_3a\), \(F'=\partial_3F\), because these functions are independent of \(z_2\).

Expand the finite Laurent function \(y\) in its \(E\)-invariant characters. For each nonzero \(z_2\) carrier \(k\), its \(z_3\) carrier is uniquely fixed by \(E\chi_k=0\); write its constant coefficient as \(c_k\). The coefficient equation from (11) is

\[
\frac{a'}{\bar b}\,\overline{c_{-k}}
=\bar a\,\lambda_k c_k
-6b\bar K\lambda\,\mathbf1_{k=-\sigma}.
\tag{12}
\]

At \(k=+\sigma\), \(c_{-\sigma}=0\) would force \(c_\sigma=0\), contradicting the forcing at \(-\sigma\). Thus \(c_{-\sigma}\ne0\). If \(c_\sigma\ne0\), (12) gives
\[
a'=C_0\bar a,\qquad C_0\ne0.
\]

This is impossible for a nonzero periodic \(a\): applying \(\bar\partial_3\) gives \(\partial_3\bar\partial_3a=|C_0|^2a\), and integration against \(\bar a\) yields a nonpositive quantity equal to a strictly positive one. Hence \(c_\sigma=0\), and (12) at \(+\sigma\) gives \(a'=0\).

The paired equations at every other nonzero carrier now kill all \(c_k\) except the forced \(-\sigma\) coefficient. The zero equation gives \(F'=0\). Formula (10) shows \(Ex=0\). Thus every \(h\)-coefficient is \(E\)-invariant, as are \(g\) and \(f\) by their exact balance formulas. The metric has an excluded complex translation symmetry.

This proof does not divide by \(a\); its zeros cause no gap. The other width-three arguments hold first on the generic stratum and then extend as Laurent identities. The theorem follows.

## Moment countermodel

The following two algebraic families explain why the unaveraged positive equations were essential in the theorem. They are not balanced survivors and do not refute its conclusion.

### Unforced hierarchy

Put \(t=e^{ix_1}\), \(s=e^{ix_2}\), take \(R\in\mathbb R\setminus\{0\}\), \(A\in\mathbb C^\times\), and \(b=\sqrt5/6\). Define

\[
\begin{aligned}
f&=At s^{-4},\\
h&=ts+Rt^2s^5-3bRt^3+bt^4s^4,\\
g&=-ts-\frac{5R}{2}t^2s^5-bt^4s^4.
\end{aligned}
\tag{13}
\]

The first balance equation holds. The endpoints are coherent, \(f_1h_4=Ab\), and the required unforced moments satisfy

\[
M_3=0,\qquad M_4=b,\qquad M_1=\text{constant}.
\]

The Maurer norm is also constant. Its only possible nonconstant cross terms cancel because

\[
\operatorname{CT}\left[
\mathcal Ng\,\overline{f\mathcal Nh}
\right]
=(-5+36b^2)R\bar A\,s^8=0.
\]

But the first forced moment is

\[
M_2=\frac R6s^{-3}-5bR^2s^6.
\]

Its \(D=\partial_2\) derivative cannot equal the required \(i\bar A s^5\). Thus constant norm and every unforced high moment do not imply the forced equation.

### First forced moment

There is a stronger countermodel in which the first forced moment also holds. Let \(D s=s\), \(Es=0\), \(\partial_1t=(i/2)t\), and choose \(A\ne0\), \(|b|^2=9/20\). A finite cover clears the following fractional exponents:

\[
\begin{aligned}
u_3&=s^{6/7},&
u_4&=As^{15/7},\\
u_5&=-\frac53b\bar A s^{3/7},&
u_6&=bs^{12/7},\\
f_1&=-6ib\bar A^2s^{-12/7}.
\end{aligned}
\tag{14}
\]

Set \(h=\sum_{r=3}^6u_rt^r\) and \(g_r=\bar D u_r/(r\bar\zeta)\), \(\zeta=i/2\). After the coherent rephasing, the \(h\)-coefficients are
\((1,As,-\frac53b\bar A s^{-1},b)\). Direct coefficient extraction gives

\[
M_{5/3}=0,\qquad M_2=\bar b,\qquad
M_{4/3}=-2\bar bA^2s^2,
\]

and \(M_1\) is constant. The derivative of \(M_{4/3}\) is exactly its required forced source from \(f_1\). The negative transport coefficients also have the required support: \(Q_{-2}=Q_{-3}=0\), while \(Q_{-1}=\zeta\bar f_1\).

The full Maurer norm remains constant. Its only nonconstant coefficients, at transverse frequencies \(\pm3\), cancel between carrier orders \(4\) and \(6\); the coefficient at \(+3\) is

\[
\frac{-540+1200|b|^2}{7}\,\bar bA^3=0.
\]

Nevertheless the positive transport fails. In particular \(Q_1\) has the nonzero resonant coefficient

\[
\frac{15}{4}b\bar A^2s^{-12/7}.
\]

There is no \(h\)-carrier of order one to transport it. This is consistent with the broad exclusion \(N\le2m\), since here \(m=3,N=6\). It shows that the forward moments, including the first forced one, and the constant Maurer norm cannot replace the positive half of (3).

## Why averaged Gram positivity is insufficient

The constant Maurer norm is a vector-valued Laurent norm. Nonconstant unitary factors are possible, and their phases need not respect matrix slots or first-carrier orders. Even all transport-averaged balance coefficients can coexist with such behavior.

Here is an exact countermodel to an averaging-only argument. It is not a balanced metric. Put

\[
t=e^{ix_1},\qquad z=e^{2iy_2},\qquad w=e^{ix_3},
\qquad f=34iz^{-17}t,
\]

and let the nonzero \(h\)-coefficients be

| \(r\) | \(u_r\) |
| --- | --- |
| \(1\) | \(z\) |
| \(4\) | \(-\frac{113}{8}z^{17}w\) |
| \(5\) | \(w\) |
| \(8\) | \(\frac{61}{4}z^{170}w^2\) |
| \(9\) | \(z^{153}w^2\) |
| \(12\) | \(-\frac{41}{8}z^{459}w^3\) |
| \(13\) | \(z^{442}w^3\) |
| \(17\) | \(z^{17}\) |

Set \(g_r=\bar D u_r/(r\bar\zeta)\), with \(\zeta=i/2\). The first balance equation holds exactly. Averaging the other balance equations over \(z_3\) leaves only the three adjacent pairs \((4,5),(8,9),(12,13)\), and the coherent endpoints. Their products

\[
X=\left(-\frac{113}{8},\frac{61}{4},-\frac{41}{8}\right)
\]

obey

\[
\sum cX=1,\qquad
\sum\frac sr cX=0,\qquad
\sum\frac sr c^2X=1,
\qquad c=(1,2,3).
\]

These identities make every averaged balance shift vanish. The \(h\)-norm is constant, and every coefficient of

\[
V=(\mathcal Nf,\mathcal Nh,\mathcal Ng-f\mathcal Nh)
\]

is a single transverse character, so \(\operatorname{CT}|V|^2\) is constant too. The endpoints are coherent and \(f_1u_{17}=34i\).

The unaveraged equation fails at the negative carrier \(-13\):

\[
Q_{-13}
=13u_4\bar u_{17}
=-\frac{1469}{8}w\ne0.
\]

There is no \(f_{13}\) to absorb it. Thus this example cannot be promoted to a seed or used as evidence of existence. It shows exactly why the joint Gram structure, constant norms, and averaged equations cannot replace the unaveraged carrier equations.

## Remaining range

The complete positive-branch problem is now restricted to

\[
\boxed{
N>2m,\qquad N-m\ge4,\qquad 0<M<N-m,
}
\]

together with the top-unit condition, forced moment ladder, and constant positive Maurer norm from the preceding notes. The narrow-band proof succeeds because the moment and norm constraints reduce the interior mixing to one Laurent circle, whose opposite character cannot satisfy positive transport. Wider bands can mix several coefficient directions, and no corresponding general cancellation-free induction has been proved.

No full positive-branch exclusion or exact balanced survivor in this remaining range was obtained. No optimization or commit was performed.
