# Triangular Fourier face

The generic complex Laurent chain remains open. This batch improves the Newton argument at its stated gaps: balance gives a width bound that permits transverse ties; Laurent factorization handles opposite faces with one first-coordinate carrier; and the full anomaly excludes a one-sided joint spectrum whenever \(f\) straddles the origin. Adjacent faces with several first-coordinate carriers still require coupled coefficient equations. An explicit face-level example shows why a standalone reciprocity argument cannot simply be extended to them. No new balanced family evading every known obstruction, and no compact seed, was obtained.

## Convention

Use the exact triangular system in [the global note](triangular-global.md), with

\[
L=\begin{pmatrix}1&f&g\\0&1&h\\0&0&1\end{pmatrix},
\qquad H=LL^*,\qquad G=H^{-1},
\qquad
\mathcal D(\omega-2\alpha'\kappa)=0.
\]

All functions here are finite Laurent in the six real torus coordinates. A first-coordinate carrier means the pair of integer frequencies in \(x_1,y_1\); its coefficient is allowed to be a Laurent polynomial in the other four variables. For a full frequency \(k\),

\[
\partial_j\chi_k=a_j(k)\chi_k,\qquad
a_j(k)=\tfrac12(im_j+n_j).
\]

Let \(S=\operatorname{supp}g\cup\operatorname{supp}h\). The balance equations are

\[
\begin{aligned}
\partial_1\bar g+\partial_2\bar h&=0,\\
\partial_1\bar f
&=-\partial_3h-\bar g\,\partial_1h-\bar h\,\partial_2h,\\
\partial_1(|f|^2+|g|^2)
&=-\partial_2(f+g\bar h)-\partial_3g.
\end{aligned}
\tag{1}
\]

The last two equations already incorporate the first where appropriate.

## A width bound from balance

Put

\[
Q_0=\operatorname{conv}\bigl(\{0\}\cup S\bigr).
\]

**Proposition.** For every direction \(N\) supported in the \(x_1,y_1\) frequency plane,

\[
\boxed{
\operatorname{width}_N\operatorname{Newt}(f)
\le \operatorname{width}_N Q_0.
}
\tag{2}
\]

This is balance-only and allows arbitrary ties in the transverse frequencies.

Write the projected joint interval as \([B,A]\), and set

\[
W_0=\max(0,A)-\min(0,B).
\]

Suppose \(f\) had width \(W_f>W_0\). Choose \(N\) or \(-N\) so the maximum growth of the linear \(f\) term is strictly less than \(W_f\). In the last equation of (1), every term except \(\partial_1|f|^2\) then has growth below \(W_f\): the terms \(|g|^2\) and \(g\bar h\) have growth at most \(W_0\), and the linear \(g\) term has growth at most \(W_0\).

For generic \(N\) in this two-dimensional plane, \(f\) has a unique maximal and minimal first-coordinate carrier. The corresponding transverse face polynomials are nonzero. Their product in the leading coefficient of \(|f|^2\) is nonzero because the Laurent ring is an integral domain. Its first-coordinate difference has positive \(N\)-growth \(W_f\), so its \(\partial_1\) eigenvalue is nonzero. It cannot be canceled by the lower terms. This contradiction proves (2) for generic \(N\), and continuity of support functions proves it for all \(N\).

In particular, the previously obtained opposite modes \(f_K,f_{-K}\), of growth \(\pm w\) when the joint \(g,h\) width is \(w\), already contradict balance. The anomaly comparison in that earlier argument remains valid, but is unnecessary in that configuration.

## Opposite faces with one first-coordinate carrier

Choose generic \(N\) in the first frequency plane and suppose the joint projection straddles zero, \(A>0>B\). Let its extreme first-coordinate carriers be \(p,t\), with transverse amplitudes

\[
h_p=u(z_2,z_3),\qquad h_t=v(z_2,z_3).
\]

These amplitudes may contain arbitrarily many transverse Fourier modes. Put \(a=a_1(p)\), \(b=a_1(t)\); both are nonzero. The first balance equation gives

\[
g_p=\frac{\bar\partial_2u}{\bar a},
\qquad
g_t=\frac{\bar\partial_2v}{\bar b}.
\]

The second equation has opposite quadratic forcings

\[
\begin{aligned}
T_+&=\frac ab\,u\,\partial_2\bar v+\bar v\,\partial_2u,\\
T_-&=\frac ba\,v\,\partial_2\bar u+\bar u\,\partial_2v.
\end{aligned}
\tag{3}
\]

The difference carriers \(p-t\) and \(t-p\) lie strictly beyond the joint interval, so no linear \(h\) term contributes at them. If both forcings were nonzero, they would generate both opposite \(f\)-carriers and violate (2).

For finite Laurent amplitudes, in fact,

\[
\boxed{T_+=0\quad\Longleftrightarrow\quad T_-=0.}
\tag{4}
\]

Consequently both forcings vanish in this straddling configuration.

To prove (4), work in the transverse Laurent UFD, let \(D=\partial_2\), and set \(w=\bar v\). The first identity is

\[
b\,\frac{Du}{u}+a\,\frac{Dw}{w}=0.
\tag{5}
\]

A Laurent irreducible \(P\) with \(P\mid DP\) is independent of \(z_2\), up to a Laurent monomial. Indeed \(DP/P\) must be constant: differentiation does not enlarge a Newton polytope, while multiplication adds Newton polytopes. The \(\partial_2\) eigenvalues distinguish every \(x_2,y_2\) carrier, so an eigenpolynomial has only one such carrier.

For any other irreducible factor \(P\), comparison of the pole of the logarithmic derivatives in (5) gives

\[
b\,m_P(u)+a\,m_P(w)=0.
\tag{6}
\]

The two multiplicities are nonnegative integers. Thus a factor depending nontrivially on \(z_2\) can occur only in both polynomials, and it forces \(a/b\) to be a negative rational real number. Conjugating the factor changes its multiplicities in \(v=\bar w,\bar u\) to \(m_P(w),m_P(u)\); the same scalar relation (6) cancels their contribution to

\[
a\,\frac{Dv}{v}+b\,\frac{D\bar u}{\bar u}.
\]

The factors independent of \(z_2\) contribute zero. The remaining monomial carriers reverse under conjugation, so their weighted eigenvalues also cancel by (5). The displayed expression is zero, which is \(T_-=0\). Interchanging the roles proves the converse.

This describes the residual face freedom more concretely. If \(a/b\) is not negative rational real, both amplitudes are a single \(z_2\) character times a Laurent function of \(z_3\). If \(a/b=-m/n\), with coprime positive integers \(m,n\), their factors depending on \(z_2\) occur in the fixed multiplicity ratio \(m:n\); after absorbing \(z_2\)-independent factors, they are powers of a common Laurent polynomial. This does not itself propagate a common factor through every adjacent face.

## One-sided support and the full anomaly

**Proposition.** Suppose the joint \(g,h\) support lies strictly on one side of zero in a direction \(N\) supported in \(x_1,y_1\). Then a full positive-coupling solution cannot have \(f\)-support on both sides of zero in that direction.

Orient \(N\) so the joint interval is

\[
0<B\le A.
\]

Write the extreme \(f\) growths as \(a>0>b\), and \(W_f=a-b\). The first balance equation ensures that \(h\) itself has the joint extreme carriers: at a nonzero first carrier, a nonzero \(g\)-coefficient cannot occur without an \(h\)-coefficient.

Set \(w=fh-g\). Its extreme growths are exactly

\[
a+A,\qquad b+B.
\]

The product dominates \(g\) strictly at both ends, so no leading cancellation is possible. In the inverse Gram matrix,

\[
G=
\begin{pmatrix}
1&-f&w\\
-\bar f&1+|f|^2&-\bar f w-h\\
\bar w&-f\bar w-\bar h&1+|h|^2+|w|^2
\end{pmatrix},
\]

the uniquely highest entry is

\[
G_{2\bar3}\sim-\bar f_{\min}f_{\max}h_{\max},
\qquad\text{growth }W_f+A.
\tag{7}
\]

The face product is nonzero in the Laurent ring. All other entries have strictly lower growth; in particular,

\[
\begin{aligned}
\operatorname{growth}G_{3\bar3}&\le W_f+A-B,\\
\operatorname{growth}G_{3\bar2}&\le W_f-B,\\
\operatorname{growth}G_{2\bar2}&=W_f,\\
\operatorname{growth}G_{1\bar3}&=a+A<W_f+A,\\
\operatorname{growth}G_{3\bar1}&=-b-B<W_f+A.
\end{aligned}
\]

Every coefficient of \(\kappa\) has growth at most \(W_f+A-B\): its three squared one-form terms have widths at most \(W_f\), \(A-B\), and \(W_f+A-B\).

Therefore the highest coefficient of the anomaly equation, with holomorphic indices \(\{1,2\}\) and antiholomorphic indices \(\{1,3\}\), is solely the \(\partial_1\bar\partial_1\) derivative of (7). Every frequency on that face has positive first-plane growth, hence a nonzero first covector component. The derivative cannot annihilate its nonzero face polynomial. This is a contradiction.

The proposition permits transverse ties. It does not cover a joint spectrum whose boundary contains the zero first-coordinate carrier, nor the case in which \(f\) lies entirely on one side along with the joint spectrum.

## Zero-carrier transport

The zero first-coordinate coefficient of \(h\) is always constant, already for smooth periodic balanced fields. Averaging the first balance equation over \(z_1\) makes it independent of \(z_2\). Averaging the second equation over \(z_1,z_2\) then makes its \(\partial_3\) derivative zero. Denote this constant by \(h_0\).

This simplifies an extreme equation when a one-sided projected support has zero as its lower endpoint. Suppose \(p\ne0\) is the upper carrier, \(h_p=u\), and no other pair reaches that extreme difference. Let \(g_0\) be the zero first-coordinate coefficient of \(g\), and put \(a=a_1(p)\). Then

\[
a\,\overline{f_{-p}}
=-\left(\partial_3+\bar h_0\partial_2\right)u
-a\,\bar g_0u.
\tag{8}
\]

If a separate extreme constraint forces \(f_{-p}=0\), the right side becomes a scalar Laurent divisibility equation. For any constant-coefficient Euler derivation \(D\), a relation \(DP=QP\) with nonzero Laurent \(P\) forces the Laurent multiplier \(Q\) to be constant, by the same Newton-polytope argument used above. Thus (8) would force \(g_0\) constant.

The conditional clause is essential. An uncanceled \(f_{-p}\) is allowed by the current argument, and other first-row terms can occupy its difference frequency. One cannot drop the transport term in (8) or assume its cancellation without using additional equations.

The entire branch \(\partial_1g=0\) admits a complete reduction. Write \(g=v(z_2,z_3)\). The first equation makes \(h=h(z_1,z_3)\), and its \(z_1\)-average is the constant \(h_0\) above. Let

\[
w=-\overline{\partial_1^{-1}\partial_3h},
\]

with zero \(z_1\)-average. The second balance equation gives

\[
f=w-v\bar h+F(z_2,z_3).
\]

The last equation and its \(z_1\)-average become

\[
\partial_2F+\partial_3v=0,\qquad
\partial_1|f|^2=0.
\]

Over the fraction field of the transverse Laurent variables, \(f\bar f\) is constant in the two \(z_1\) Laurent variables. Thus \(f\) is a unit in that Laurent ring, hence a single first-coordinate monomial \(\chi_p A(z_2,z_3)\).

If \(p=0\) and \(h\) has a nonzero carrier, comparing that carrier in \(w-v\bar h+F\), then differentiating in \(z_2\), gives \(\partial_2v=0\). Averaging \(\partial_2F+\partial_3v=0\) in \(z_2\) then makes \(v\) constant. If \(h\) has no such carrier, it is already constant. Both cases are excluded.

Suppose \(p\ne0\) and \(v\) is nonconstant. The same averaging argument shows \(\partial_2v\ne0\). Comparing every carrier other than \(0,p\) and differentiating in \(z_2\) now forces

\[
h=h_0+\chi_p^{-1}u(z_3),\qquad
F=v\bar h_0,\qquad
\partial_3v+\bar h_0\partial_2v=0.
\]

A nonconstant Laurent mode of \(v\) has nonzero second covector component and gives \(\bar h_0=-a_3/a_2\in\mathbb Q(i)\). The rational shear

\[
z_2'=z_2-\bar h_0z_3,\qquad
L'=(I-h_0E_{23})L
\]

therefore preserves a product lattice after a finite isogeny. It makes \(v=v(z_2')\), replaces \(h\) by \(\chi_p^{-1}u(z_3)\), and leaves

\[
f=\chi_p\left(
\frac{\bar\partial_3\bar u}{\overline{a_1(p)}}-v\bar u
\right).
\]

This is exactly the excluded coherent elliptic diagonal-gauge family. Thus every finite-Laurent solution of the full positive-coupling Chern system with \(\partial_1g=0\) is flat. This resolves that whole-support boundary branch; it does not resolve an isolated zero-carrier face attached to nonzero \(g\)-carriers.

## Why adjacent faces need the coupled equations

The reciprocity (4) requires one first-coordinate carrier on each face. It fails if a face contains several distinct \(x_1,y_1\) carriers, even when divergence holds on both faces.

For an exact example, put

\[
X=e^{ix_1},\qquad Y=e^{iy_1},\qquad Z=e^{ix_2},
\qquad W=YZ,
\]

and expose in the \(x_1\) direction. Take

\[
\begin{aligned}
h_+&=X+XW^{-1},&
g_+&=\frac{1+i}{2}XW^{-1},\\
h_-&=\frac i2X^{-1}+\frac{1+i}{2}X^{-1}W,&
g_-&=\frac i2X^{-1}W.
\end{aligned}
\tag{9}
\]

Both faces satisfy \(\bar\partial_1g_\pm+\bar\partial_2h_\pm=0\). Their opposite quadratic forcings satisfy

\[
T_+=0,\qquad T_-=\frac{-1+i}{8}X^{-2}W\ne0.
\]

For example, if \(P=h_+\), then \(\bar g_-=\partial_2P\) and \(\bar h_-=-\partial_1P\), which makes the first cancellation immediate.

This is not a balanced metric or seed. Completing the second balance row forces

\[
f=AW^{-1}+BX^2W^{-1}+CW+F(z_2,z_3),
\]

where

\[
A=\frac{-3+3i}{4},\qquad
B=\frac{3-i}{20},\qquad
C=\frac{5i}{4}.
\]

The last balance row then has the unavoidable \(X^2\) coefficient

\[
iB\bar A=\frac3{40}-\frac{3i}{20}\ne0.
\]

No transverse \(F\) contributes at that first-coordinate frequency. Thus the missing balance row rules out this completion. The example establishes the need for a coupled adjacent-face argument; it does not disprove the sought full rigidity.

## Euler analogy and remaining step

The finite-mode Euler proof is informative at the level of strategy: it classifies two-mode interactions, controls uniquely generated adjacent boundary outputs, and then excludes interior modes. These steps are described in the primary paper [Kishimoto–Yoneda, Section 1](https://arxiv.org/pdf/2110.08039). Its Euler interaction law is not the mixed-conjugate balance law (1), which also contains the nonlinear \(f\)-stress. No Euler classification theorem is imported here.

The remaining problem is to propagate the valid scalar-carrier cancellation through adjacent faces using all of (1) and the anomaly equation. The unresolved configurations include an interior \(h\)-carrier whose \(z_3\) derivative cancels a generated difference mode, zero-carrier transport as in (8), and several first-coordinate carriers tied on an adjacent face. The width theorem and one-sided anomaly comparison constrain these configurations, but do not yet eliminate them.

No broad numerical search, optimization, or commit was performed.
