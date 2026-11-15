# Global curvature approximation barrier

Date: 2026-11-15. There is a sequence of smooth positive conformally balanced metrics on one fixed product complex three-torus, with one fixed full harmonic mean, for which total Chern curvature energy dominates mean curvature, torsion-derivative energy, and quartic torsion simultaneously. Thus the small curvature-symmetry and Ricci defects derived for actual solutions cannot by themselves close a global curvature estimate. The sequence is off shell and does not refute the signed estimate: its unweighted torsion cost makes the signed-defect ratio tend to zero. These exploration derivations await separate review.

## Statement

Use a fixed square product complex torus with fixed holomorphic volume form and flat reference
\(\omega_0=E_1+E_2+E_3\). There are smooth positive metrics \(\widehat\omega_j\) with

\[
d(f_j\widehat\omega_j^2)=0,\qquad
H_0\widehat\omega_j=\omega_0,\qquad
f_j=\|\Omega\|_{\widehat\omega_j},
\]

such that, writing all norms intrinsically,

\[
E_{C,j}=\int f_j|R_j|^2dV_j>0
\]

and

\[
\boxed{\quad
\frac{
\displaystyle\int f_j\left(
|\Lambda R_j|^2+|\operatorname{Tr}R_j|^2+
|\nabla^CT_j|^2+|T_j|^4
\right)dV_j
}{E_{C,j}}
\longrightarrow0.
\quad}
\tag{1}
\]

In particular there is no constant, even one depending on this fixed datum, for a proposed off-shell estimate

\[
E_C\leq C\left(
E_S+\int f|\nabla^CT|^2+\int f|T|^4
\right).
\tag{2}
\]

The additional first-Ricci term in (1) shows that adding it to (2) does not repair the estimate. The curvature identity
\(\bar\nabla T=\operatorname{Alt}_{\rm hol}R_C\) also makes the algebraic Kähler-symmetry defect small in this sequence.

On the other hand, with
\(E_T=\int f|T|^2dV\), \(M=\|R_C\|_\infty\), and
\(\mathcal I=E_C-E_S\), the same sequence satisfies

\[
\boxed{\quad
\frac{\mathcal I}{M E_T}\longrightarrow0.
\quad}
\tag{3}
\]

It is therefore not a counterexample to the target
\(\mathcal I\leq C M E_T\) in [signed curvature](signed-curvature.md).

## Ricci-flat core and compact metric

Use the construction in [Taub–NUT core](taub-nut-core.md). For every large \(R\), it supplies a square complex two-torus \(Y_R\), a smooth positive Kähler metric \(K_R\), and a cutoff \(\chi_R\), with the following properties:

* \(K_R\) agrees exactly with a fixed nonflat Ricci-flat Taub–NUT metric on \(\{r\leq3R\}\), with \(\rho_R:=\det K_R=1\) there.
* \(\chi_R=1\) on \(\{r\leq R\}\), vanishes outside \(\{r<2R\}\), and is constant zero throughout the compact gluing region.
* For \(0<\delta\leq1\), the functions
  \(a=\chi_R^4+\delta\) and \(v=-\log a\) satisfy
  \[
  \int a\left(|\nabla^2v|_{K_R}^2+|dv|_{K_R}^4\right)dV_{K_R}
  \leq C/R
  \tag{4}
  \]
  on the Taub–NUT transition, uniformly in the positive floor \(\delta\).
* The metric and cutoff are invariant under each coordinate sign involution and under interchange of the two base coordinates.

The underlying complete Taub–NUT metric has finite, positive curvature energy:

\[
0<\mathcal C_{\rm TN}:=\int_{\mathbb C^2}|R_{\rm TN}|^2dV_{\rm TN}<\infty.
\tag{5}
\]

For completeness, its Gibbons–Hawking description has
\(V=2m+(2r)^{-1}\). In a horizontal orthonormal frame the connection coefficients beyond the flat product have size \(O(r^{-2})\), and their derivatives have size \(O(r^{-3})\). Hence \(|R_{\rm TN}|=O(r^{-3})\). The volume of a radial shell is \(O(r^2dr)\), proving integrability at infinity; smoothness at the center and nonflatness give (5). The complete model, global holomorphic coordinates, and potential used for compact gluing are sourced explicitly in the companion note.

## Balanced extension

On \(Y_R\) times a fixed third elliptic curve, put

\[
h=a^{-1},\qquad
G_{R,\delta}=
\operatorname{diag}(hK_R,\rho_R).
\tag{6}
\]

This is conformally balanced for every smooth positive \(h\). Indeed

\[
\sqrt{\det G_{R,\delta}}\,G_{R,\delta}^{-1}
=\operatorname{diag}(\operatorname{adj}K_R,h);
\]

the Kähler cofactor is divergence free, and the last entry is independent of the third coordinate. Also

\[
f=(h\rho_R)^{-1},\qquad
f\,dV_G=h\,dV_{K_R}\,dV_{0,3}.
\tag{7}
\]

Suppress the fixed volume of the third elliptic factor.

## Transition error

Throughout the cutoff transition, \(\rho_R=1\) and \(K_R\) is Ricci-flat. There

\[
G=\operatorname{diag}(e^vK_R,1).
\]

The Chern curvature has blocks

\[
R_G=\operatorname{diag}
\left(R_{K_R}-\partial\bar\partial v\,I_2,\ 0\right).
\]

Since both Ricci contractions of \(R_{K_R}\) vanish,

\[
\begin{aligned}
E_C\big|_{\rm TN}
&=\int_{\rm TN}a\left(
|R_{K_R}|^2+2|\partial\bar\partial v|^2
\right)dV_{K_R},\\
E_S\big|_{\rm TN}
&=2\int_{\rm TN}a(\Delta_{K_R}v)^2dV_{K_R}.
\end{aligned}
\tag{8}
\]

The trace-curvature energy is
\(4\int_{\rm TN}a|\partial\bar\partial v|^2dV_{K_R}\).
The only torsion components are

\[
T^k{}_{ij}=v_i\delta^k_j-v_j\delta^k_i,
\qquad i,j,k\in\{1,2\}.
\]

Consequently

\[
|T|_G^2=h^{-1}|\partial v|_{K_R}^2,\qquad
\int_{\rm TN}f|T|^4dV_G
=\int_{\rm TN}a|\partial v|_{K_R}^4dV_{K_R}.
\tag{9}
\]

The Chern connection in the base differs from that of \(K_R\) by
\(\partial v\,I_2\). Differentiating the displayed torsion tensor therefore gives

\[
\int_{\rm TN}f|\nabla^CT|^2dV_G
\leq C\int_{\rm TN}a
\left(|\nabla^2v|_{K_R}^2+|dv|_{K_R}^4\right)dV_{K_R}.
\tag{10}
\]

No large coordinate connection enters (10); the Hessian is covariant for the actual Kähler metric. Equations (4) and (8)–(10) show that all four numerator terms in (1) contribute \(O(R^{-1})\) on the transition. They vanish in the inner region where \(\chi_R=1\).

## Suppression of the compact collar

Outside \(\{r<2R\}\), the function \(h=\delta^{-1}\) is spatially constant. The metric there is

\[
G=\operatorname{diag}(\delta^{-1}K_R,\rho_R).
\]

Its Chern connection coefficients are independent of \(\delta\): the base connection is that of \(K_R\), while the last line has connection \(\partial\log\rho_R\). All nonzero curvature form indices lie in the base. The torsion and its derivatives likewise have base derivative indices, and any fiber tensor indices occur in cancelling upper/lower pairs.

It follows that every curvature-squared, torsion-derivative-squared, and torsion-fourth weighted energy in question is exactly \(\delta\) times its value at \(\delta=1\) on this region. This can also be checked directly from (7): two inverse base metrics give \(\delta^2\), while \(f\,dV_G=\delta^{-1}dV_{K_R}\).

For each fixed \(R\), let \(C_R<\infty\) bound the sum of all these outer energies, including \(E_C\), at \(\delta=1\). Choose

\[
0<\delta_R\leq\min\{R^{-1},(RC_R)^{-1}\}.
\tag{11}
\]

Then every outer contribution is \(O(R^{-1})\). The choice is made after constructing the compact Kähler metric. No uniform bound on its gluing collar is assumed.

On a fixed inner Taub–NUT ball with nonzero curvature, \(a=1+\delta_R\), so (8) gives \(E_C\geq c_0>0\). Equations (5), (8), and dominated convergence also give

\[
E_C\longrightarrow\mathcal C_{\rm TN},\qquad
E_S+\int f|\operatorname{Tr}R_C|^2
+\int f|\nabla^CT|^2+\int f|T|^4
\leq C/R.
\tag{12}
\]

These statements are made before the final harmonic normalization. Their ratios will be preserved by it.

## One fixed complex torus

The intermediate square periods \(L_R\) vary, but
\[
D_R:(\mathbb C/\mathbb Z[i])^2\longrightarrow Y_R,
\qquad z\longmapsto L_Rz
\]
is a biholomorphism. Pull back (6) to the fixed base and retain the fixed third elliptic curve. The Jacobian determinant of \(D_R\) is constant. Relative to one fixed holomorphic volume form, this changes all of the weighted energies by the same spatially constant factor. Hence every ratio in (1) is unchanged.

The pulled-back metric remains independent of the third coordinate. By the sign and interchange symmetries, its full mean has the form

\[
\overline G_R=\operatorname{diag}(A_R,A_R,B_R),
\qquad A_R,B_R>0.
\tag{13}
\]

The off-diagonal base coefficient is odd under either coordinate sign involution. Interchange symmetry makes the two diagonal averages equal. These symmetries are preserved by compact gluing and the reciprocal cutoff.

## Exact harmonic normalization

Multiply the fiber coefficient by the positive constant
\[
c_R=A_R/B_R.
\]
This operation preserves conformal balance. More directly, for any block metric
\(\operatorname{diag}(hK,c\rho)\), its balanced matrix is
\[
\operatorname{diag}(\sqrt c\,\operatorname{adj}K,h/\sqrt c).
\]

Locally the operation is the holomorphic coordinate rescaling
\(\zeta\mapsto\sqrt c\,\zeta\) in the inactive fiber. Thus the pointwise norms of curvature, torsion, and their covariant derivatives do not change. The volume form gains a factor \(c\), while the norm of the fixed holomorphic volume form gains \(c^{-1/2}\). All weighted energies therefore gain the same factor \(\sqrt c\).

After this fiber adjustment, the mean is \(A_RI_3\). Define

\[
\widehat\omega_R
=A_R^{-1}
\left(\omega_R\ \text{with its fiber coefficient multiplied by }c_R\right).
\tag{14}
\]

It is positive, smooth, and conformally balanced, and

\[
\boxed{\quad
H_0\widehat\omega_R
=\overline{\widehat\omega_R}
=\omega_0
\quad\text{for every }R.
\quad}
\tag{15}
\]

Constant rescaling of a threefold metric by \(b\) multiplies each curvature-squared, torsion-derivative-squared, and torsion-fourth energy with weight \(f\) by \(b^{-1/2}\). Consequently all ratios in (1) survive (14). This proves the claimed counterexample with one fixed full harmonic mean.

The fixed normalized trivial line supplies the zero-curvature HYM metric. No corrected Aeppli class of an off-shell curvature expression is asserted; (15) is exactly the linear harmonic condition that is equivalent to the corrected class on actual solutions.

## The torsion cost remains visible

The weighted error estimate (4) suppresses derivatives of \(v\) by \(a=h^{-1}\). The torsion energy does not have that weight:

\[
E_T\big|_{\rm TN}
=\int_{\rm TN}|\partial v|_{K_R}^2dV_{K_R}.
\tag{16}
\]

This difference explains why the construction does not threaten the signed estimate.

The cutoff is radial in the Gibbons–Hawking radius. Up to fixed positive constants, the radial volume is \(V r^2dr\) and \(|dv|^2=V^{-1}|v'(r)|^2\). The factors \(V\) cancel in (16). Since

\[
v(R)=-\log(1+\delta_R),\qquad
v(2R)=-\log\delta_R,
\]

Cauchy–Schwarz on \([R,2R]\) gives

\[
\begin{aligned}
E_T
&\geq c\int_R^{2R}r^2|v'(r)|^2\,dr\\
&\geq cR
\left(\log\frac{1+\delta_R}{\delta_R}\right)^2.
\end{aligned}
\tag{17}
\]

The Chern-curvature supremum is bounded below by a fixed positive number on a fixed nonflat Taub–NUT core. Meanwhile (12) gives bounded \(E_C\) and \(E_S\), with
\(\mathcal I=E_C-E_S\to\mathcal C_{\rm TN}>0\).
Thus, before normalization,

\[
0\leq\frac{\mathcal I}{M E_T}
\leq
\frac{C}{
R\left(\log((1+\delta_R)/\delta_R)\right)^2}
\longrightarrow0.
\tag{18}
\]

Pullback by the fixed-torus biholomorphism and constant fiber rescaling multiply \(\mathcal I\) and \(E_T\) by the same factor, leaving \(M\) unchanged. A constant whole-metric rescaling by \(b\) multiplies \(\mathcal I\) by \(b^{-1/2}\), \(M\) by \(b^{-1}\), and \(E_T\) by \(b^{1/2}\). Hence (18) is unchanged by (14), proving (3).

## Consequence for the research route

The subsequent [recurrent-core argument](recurrent-core.md) tests a proposed replacement of Taub–NUT by an end with vanishing radial capacity. It identifies a positive determinant-energy cost for a fixed core with nonzero hyperkähler period and vanishing first Betti number, so such a replacement does not automatically make the unweighted torsion cost disappear.

The sequence has all the integrated curvature features in (1), on a compact torus with the exact fixed harmonic target. Therefore those features alone cannot force flatness or yield an estimate of the form (2). This is a global obstruction, rather than another pointwise curvature jet.

It does not approximate the scalar energy relation required at small dimensionless coupling. An actual solution would satisfy
\[
E_T=\alpha'\mathcal I,\qquad
\frac{\mathcal I}{M E_T}=\frac1{\alpha'M}.
\]
The left side tends to zero in this construction, rather than becoming large. Moreover, the inactive elliptic factor already excludes these nonconstant metrics as anomaly solutions at every coupling.

The remaining signed estimate is compatible with this example because \(M E_T\) detects the annular Dirichlet cost that the curvature-defect weights suppress. A proof controlling weighted projective curvature through this cost would need a genuinely different global argument. No such estimate or anomaly solution is constructed here.
