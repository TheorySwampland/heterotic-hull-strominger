# Positive-parameter analytic germ and smooth core realization

Date: 2026-11-15. This note separates fixed-positive-parameter spatial analytic solvability from joint analyticity at the limiting core. It supplies exact local solutions for every positive parameter, an explicit flat homogeneous freedom, and a frequency cutoff construction realizing all the forced core jets by exact solutions on a shrinking normal tube. None of these statements supplies a solution on one fixed normal neighborhood down to parameter zero, or a holomorphic solution across the entire moving complex divisor. This is an exploration derivation awaiting separate review.

The operator and the convergent single-mode joint germ are established in [tangential linearization](tangential-linear.md). Write
\[
q=\varepsilon+|x|^2,\qquad
A_\varepsilon=(\varepsilon-3|x|^2)I+4xx^T,
\]
\[
\mathcal L_\varepsilon P
=12P+12x\cdot\partial_xP+
A_\varepsilon:(D_x^2P+D_y^2P).
\tag{1}
\]
The source considered below is independent of \(y_2\), and the constructed solution is also independent of \(y_2\).

## Cauchy construction for every positive parameter

Put \(t=x_1\), \(z=x_2\), and \(y=y_1\). Then (1) is
\[
(\varepsilon+t^2-3z^2)(P_{tt}+P_{yy})
+8tzP_{tz}+(\varepsilon-3t^2+z^2)P_{zz}
+12tP_t+12zP_z+12P=g(y).
\tag{2}
\]
On the initial surface \(t=0\), the coefficient of \(P_{tt}\) is \(\varepsilon-3z^2\). It is nonzero near \(z=0\) at every \(\varepsilon_*>0\). Analytic Cauchy–Kowalevski therefore supplies a unique spatial analytic germ with any prescribed analytic pair \((P,P_t)|_{t=0}\); treating \(\varepsilon\) as an extra transverse variable gives analytic dependence near each positive parameter. The theorem and its majorant proof are stated in Leon Simon's [*Lectures on PDE*, Lecture 3](https://math.stanford.edu/~lms/lecs-on-pde.pdf). This application requires only a noncharacteristic initial surface, not an elliptic inverse or a spectral condition.

In particular, let \(C_\varepsilon(g)\) denote the solution with
\[
P(0,z,y,\varepsilon)=P_t(0,z,y,\varepsilon)=0.
\tag{3}
\]
Its recurrence is explicit. Write \(P=\sum_{m\geq0}f_m(z,y,\varepsilon)t^m\), put
\(A=\varepsilon-3z^2\), \(B=\varepsilon+z^2\), and set \(f_m=0\) for \(m<0\). Then
\[
\begin{aligned}
A(m+2)(m+1)f_{m+2}
={}&\delta_{m0}g
-\left[m^2+11m+12+(8m+12)z\partial_z
+B\partial_z^2+A\partial_y^2\right]f_m\\
&-(\partial_y^2-3\partial_z^2)f_{m-2}.
\end{aligned}
\tag{4}
\]
The initial coefficients are \(f_0=f_1=0\). There is no frequency-dependent parameter denominator in (4). In particular,
\[
f_2=\frac{g(y)}{2(\varepsilon-3z^2)},\qquad
C_\varepsilon(g)(0,y)=0,\qquad
\partial_{x_1}^2C_\varepsilon(g)(0,y)=\frac{g(y)}\varepsilon.
\tag{5}
\]
For a nonzero source, this particular solution does not extend smoothly to \(\varepsilon=0\), and cannot extend analytically across the real points \(t=0\), \(z=\pm\sqrt{\varepsilon/3}\): the required second derivative in (5), before setting \(z=0\), has a pole there.

The Cauchy germs for different positive parameter intervals agree wherever their sufficiently small initial neighborhoods overlap, by the same recurrence and analytic uniqueness. They therefore define an analytic solution on an open variable tube containing the entire positive-parameter core. If \(g\) is periodic analytic in a tangential strip, uniqueness also makes the solution periodic. Every compact parameter interval \([\varepsilon_0,\varepsilon_1]\subset(0,\infty)\) admits a common positive normal radius.

A useful scale estimate follows directly from the Cauchy theorem's majorant proof. Suppose \(g\) is bounded and holomorphic on \(|\operatorname{Im}y|<a\), and shrink this strip once if necessary. There is \(c>0\) such that the zero-data solution exists on a tube containing
\[
|x|<c\min(\sqrt\varepsilon,a),\qquad y\in\mathbb R/2\pi\mathbb Z,
\qquad \varepsilon>0.
\tag{6}
\]
Here \(c\) may depend on the chosen strip margin, but is independent of \(\varepsilon\). To see the uniformity, put \(\delta=\min(\sqrt\varepsilon,a/4)\), \(\tau=\delta^2/\varepsilon\in[0,1]\), \(x=\delta X\), and \(y=y_0+\delta Y\). After multiplication by \(\tau\), the equation has second-order coefficient
\[
I+\tau\bigl(-3|X|^2I+4XX^T\bigr),
\]
first- and zeroth-order coefficients \(12\tau\), and source \(\tau g(y_0+\delta Y)\). On a fixed small complex \(X,Y\) polydisk, the coefficient of \(\partial_{X_1}^2\) stays uniformly nonzero. The coefficient family and the source have uniform analytic majorants for the compact parameter range \(\tau\in[0,1]\), \(\delta\in[0,a/4]\), and periodic \(y_0\). The Cauchy majorant hence gives a common scaled radius. Dependence on the original \(\varepsilon>0\) is analytic by the unscaled construction, regardless of the piecewise choice of \(\delta\) used for this estimate.

Thus an infinite analytic tangential spectrum does not force a discrete obstruction in the category of unrestricted spatial analytic germs at each positive parameter.

## Exact homogeneous freedom flat at zero

The conjugation identity is
\[
\mathcal L_\varepsilon P
=q^{-3}A_\varepsilon:
\left[D_x^2(q^3P)+D_y^2(q^3P)\right].
\tag{7}
\]
For example,
\[
H_k(x,y)=\cosh(kx_1)\cos(ky_1)
\]
satisfies \(D_x^2H_k+D_y^2H_k=0\). More generally, any spatial analytic \(H\) with this matrix identity gives
\[
\mathcal L_\varepsilon(q^{-3}H)=0.
\]
Define, on a fixed real normal neighborhood,
\[
P_{\mathrm{flat}}(x,y,\varepsilon)
=\begin{cases}
e^{-1/\varepsilon^2}\left(\dfrac{\varepsilon}{q}\right)^3H(x,y),&\varepsilon>0,\\
0,&\varepsilon\leq0.
\end{cases}
\tag{8}
\]
It solves the homogeneous equation for every \(\varepsilon>0\), is spatial analytic there, and is jointly \(C^\infty\) in the real variables through \(\varepsilon=0\), with every parameter jet zero. Indeed, on real \(x\), \(q\geq\varepsilon\); every derivative of \((\varepsilon/q)^3\) has at most a fixed power of \(\varepsilon^{-1}\) on a bounded normal neighborhood, and the exponential dominates every such power. Its core is
\[
P_{\mathrm{flat}}(0,y,\varepsilon)
=e^{-1/\varepsilon^2}H(0,y).
\tag{9}
\]
This also works for an infinite analytic spectrum. If \(|b_k|\leq Ce^{-ak}\), then
\[
H(x,y)=\sum_{k\geq1}b_k\cosh(kx_1)\cos(ky_1)
\tag{10}
\]
converges normally, with all derivatives on smaller domains, whenever
\(|\operatorname{Re}x_1|+|\operatorname{Im}y_1|<a\). Therefore smoothness at parameter zero and analyticity in spatial variables for each positive parameter do not eliminate homogeneous freedom that is invisible to every formal parameter coefficient.

The complex extension of (8) generally has poles at \(q=0\). This freedom is excluded by a separate requirement that \(P\) extend holomorphically across the entire moving divisor. A real spatial analytic germ, whose complex neighborhood may shrink with the parameter, does not impose that requirement.

## An exact cutoff family with the forced smooth core jet

Let
\[
g(y)=\sum_{k\geq1}b_k\cos(ky),\qquad |b_k|\leq Ce^{-ak}.
\]
Denote by \(J_{k,\varepsilon}(x,y)=p_k(x,\varepsilon)\cos(ky)\) the unique jointly analytic single-mode solution from [the preceding note](tangential-linear.md). Its core is \(F(k^2\varepsilon)\cos(ky)\), and the established joint convergence region includes \(|k^2\varepsilon|<1/2\) and a fixed neighborhood in \(kx\).

Choose
\[
0<\lambda_0<\lambda_1<\tfrac12,
\qquad \chi\in C^\infty([0,\infty)),
\]
with \(\chi=1\) on \([0,\lambda_0]\) and \(\chi=0\) on \([\lambda_1,\infty)\). Set
\[
P_\varepsilon
=C_\varepsilon(g)
+\sum_{k\geq1}b_k\chi(k^2\varepsilon)
\left[J_{k,\varepsilon}-C_\varepsilon(\cos ky)\right].
\tag{11}
\]
For each positive parameter, the sum is finite, and it is locally finite in the parameter. Every bracket is an exact homogeneous solution. Consequently (11) solves \(\mathcal L_\varepsilon P_\varepsilon=g\), is \(C^\infty\) in \(\varepsilon>0\), and is spatial analytic. It is defined on a tube of the form (6), after reducing \(c\) if needed. For the active joint branches, \(k\sqrt\varepsilon\leq\sqrt{\lambda_1}\), so \(|x|<c\sqrt\varepsilon\) lies inside their common scaled convergence domain. The active Cauchy mode solutions have a common scaled domain as well: their scaled equation depends analytically on \(\lambda=k^2\varepsilon\in[0,\lambda_1]\), a compact parameter range.

The core is particularly simple:
\[
f(\varepsilon,y):=P_\varepsilon(0,y)
=\sum_{k\geq1}b_k\chi(k^2\varepsilon)F(k^2\varepsilon)\cos(ky).
\tag{12}
\]
Let \(G(\lambda)=\chi(\lambda)F(\lambda)\), interpreted as zero past the cutoff. Every derivative of \(G\) is bounded on \([0,\infty)\). For every \(a'<a\),
\[
\sum_{k\geq1}|b_k|k^{2n}e^{a'k}<\infty.
\]
Termwise differentiation in (12), including the one-sided limit at zero, is therefore justified by uniform dominated convergence in the narrower tangential strip. It gives
\[
\partial_\varepsilon^nf(0,y)
=n!c_n\sum_{k\geq1}b_k k^{2n}\cos(ky).
\tag{13}
\]
Thus the exact family realizes the forced divergent core Taylor series as a \(C^\infty\) parameter jet, with values holomorphic in every narrower tangential strip. It avoids the positive singularities of the normalized joint branch by switching branches before reaching them.

All normal jets at the core satisfy the same smooth-realization statement. For a fixed normal multi-index \(\alpha\), scaling and the finite Cauchy recurrence imply
\[
\partial_x^\alpha C_\varepsilon(\cos ky)(0,y)
=\varepsilon^{-|\alpha|/2}d_\alpha(k^2\varepsilon)\cos(ky),
\tag{14}
\]
where \(d_\alpha\) is a polynomial. Polynomial dependence follows by taking finitely many normal Taylor coefficients of the scaled mode equation at \(\varepsilon=1\), starting from zero Cauchy data. The complementary high-frequency Cauchy contribution to (11) is supported on \(k\geq\sqrt{\lambda_0/\varepsilon}\). On any strip \(|\operatorname{Im}y|\leq a'<a\), every fixed parameter or tangential derivative of this contribution is bounded by
\[
C\varepsilon^{-N}e^{-c/\sqrt\varepsilon}
\tag{15}
\]
for suitable constants depending on the derivative. The factors in (14), derivatives of the cutoff, and polynomial frequency weights cost only powers; the exponential Fourier tail supplies (15). Hence this contribution is flat at zero. The low-frequency joint branch has normal jet
\[
k^{|\alpha|}F_\alpha(k^2\varepsilon)\cos(ky)
\]
with \(F_\alpha\) analytic on the fixed cutoff interval. The same dominated-convergence argument as for (13) yields all its smooth parameter jets. They are exactly the normal jets of the unique formal solution.

This is an exact PDE realization on a shrinking tube, with smooth extension of every normal jet along its core. No assertion of an exact \(C^\infty\) extension on a fixed normal neighborhood follows from this argument. Likewise, the constructed branches need not extend holomorphically across \(q=0\). Those stronger domains can retain genuine compatibility or resonance conditions.
