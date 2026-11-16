# Width-four triangular exclusion

Date: 2026-11-15. These working derivations await separate review.

Every positive-carrier branch of width four is excluded. The proof also gives the broader strip exclusion \(N\le2m+2\). These statements allow arbitrary finite Laurent amplitudes in all transverse variables and use the full, unaveraged transport equations. No balanced survivor was found, and the wider generic branch remains open.

The current batch stops here. A hypothetical survivor must satisfy

\[
\boxed{N-m\ge5,\qquad N>2m+2,\qquad 0<M<N-m.}
\]

## Normalized coefficient system

Use the established normalization from [positive triangular carrier](triangular-positive.md) and the coherent endpoint rephasing:

\[
h=\sum_{r=m}^{N}u_rt^r,\qquad
u_m=a(\tau),\qquad u_N=b\in\mathbb C^\times.
\]

After the known finite cover, take transverse coordinates \(w,\tau\) with
\[
D=\partial_w,\qquad E=\partial_\tau.
\]

The first character satisfies \(\partial_1t=\zeta t\). The top \(f\)-coefficient is a nonzero character annihilated by \(E\), with nonzero \(D\)-eigenvalue. The remaining range is \(0<M<N-m\).

The exact transport coefficients are

\[
Q_\ell=\sum_{r-s=\ell}
\left(\frac rsu_rD\bar u_s+\bar u_sDu_r\right),
\tag{1}
\]

and balance gives

\[
Eu_\ell+Q_\ell=0\quad(\ell>0),\qquad
Q_{-\ell}=\zeta\ell\,\bar f_\ell\quad(\ell>0).
\tag{2}
\]

The coherent rephasing does not change (1): its extra derivative terms cancel between the two summands. It does not change \(E\)-transport because the endpoint character is \(E\)-invariant.

We use the conserved high fractional moments and the positive norm

\[
\sum_r|u_r|^2=\mathcal C(\tau).
\tag{3}
\]

When a coefficient is expressed affinely in the conjugate of another, (3) gives a scalar circle. Laurent factorization then makes that coefficient a center plus one \(w\)-character, as in [the narrow-band proof](triangular-maurer.md). No generic-rank assumption on the moment map is made.

One elementary compactness fact will recur:

\[
a'=C\bar a,\quad C\ne0,
\quad\Longrightarrow\quad a\equiv0
\quad\text{on a compact elliptic factor}.
\tag{4}
\]

Indeed \(\partial_\tau\bar\partial_\tau a=|C|^2a\), and integration against \(\bar a\) equates a nonpositive Dirichlet term with a positive multiple of \(\|a\|^2\). The lower endpoint is not identically zero, so this alternative is forbidden. This argument does not divide by \(a\).

## The strip \(N\le2m+2\)

The range \(N\le2m\) was already excluded. For \(N=2m+1\), every coefficient \(u_r\), \(r\ge m+1\), is \(E\)-invariant: the only top quadratic difference is the endpoint pair, whose \(D\)-derivatives vanish. The remaining order-\(m\) equation is

\[
a'=-D\left(
\bar a\,u_{2m}+\frac{2m+1}{m+1}b\,\bar u_{m+1}
\right).
\]

Averaging over the \(w\)-torus gives \(a'=0\). Thus all coefficients are \(E\)-invariant.

Now let \(N=2m+2\), and write

\[
x=u_{m+1},\qquad y=u_{m+2},\qquad v=u_{2m+1}.
\]

Positive transport gives \(Eu_r=0\) for every \(r\ge m+2\), including \(Ey=Ev=0\). Put

\[
j=m+1,\qquad
\alpha=\frac{m}{2m+1},\qquad
\varepsilon=1-2\alpha=\frac1{2m+1}>0.
\]

Since \(M\le j\), the negative order-\(j\) equation is either zero or the top single-character forcing. Integrating it gives

\[
x=F(\tau)-\alpha\frac a{\bar b}\bar v+K\chi_\sigma,
\tag{5}
\]

where either \(K=0\), or \(K\ne0\), \(E\chi_\sigma=0\), and \(D\chi_\sigma=\lambda\chi_\sigma\) with \(\lambda\ne0\).

The positive order-\(j\) equation becomes

\[
F'-\alpha\frac{a'}{\bar b}\bar v
=-\varepsilon\bar aDv
+2b\bar K\lambda\chi_{-\sigma}.
\tag{6}
\]

Because \(Ev=0\), its nonzero Fourier coefficients in \(w\) are constants, say \(c_k\). Equation (6) at a nonzero carrier is

\[
\alpha\frac{a'}{\bar b}\overline{c_{-k}}
=\varepsilon\bar a\lambda_kc_k
-2b\bar K\lambda\,\mathbf1_{k=-\sigma}.
\tag{7}
\]

If \(K\ne0\), the paired \(\pm\sigma\) equations force \(c_{-\sigma}\ne0\). A nonzero \(c_\sigma\) would give the forbidden equation (4). Hence \(c_\sigma=0\), so (7) gives \(a'=0\). Its zero coefficient gives \(F'=0\), and \(Ex=0\).

If \(K=0\), any nonzero carrier of \(v\) either lacks its opposite, contradicting (7), or produces (4). Thus \(Dv=0\), and \(Ev=0\) makes \(v\) constant. The positive equation makes \(Ex=0\). The remaining order-\(m\) equation is

\[
a'=-D\left(
\bar a\,u_{2m}
+\frac{2m+2}{m+2}b\bar y
\right);
\]

its average gives \(a'=0\).

In either case all of \(h\), then \(g\) and \(f\), are \(E\)-invariant by their exact coefficient formulas. Elliptic-translation rigidity excludes the full solution.

This proves

\[
\boxed{N\le2m+2\quad\Longrightarrow\quad\text{no nonflat positive branch}.}
\tag{8}
\]

For width four, (8) leaves only \(m=1,N=5\).

## The remaining width-four band

Write

\[
h=a(\tau)t+x\,t^2+y\,t^3+z\,t^4+b\,t^5.
\tag{9}
\]

The positive equations needed below are

\[
Ez=0,
\tag{10}
\]

\[
Ey=-\bar aDz-\frac52bD\bar x,
\tag{11}
\]

\[
Ex=-\bar aDy-2zD\bar x-\bar xDz-\frac53bD\bar y.
\tag{12}
\]

The allowed \(f\)-orders are \(M=1,2,3\).

## The case \(M=1\)

The conserved moments at orders four and three give

\[
z=C(\tau)-\frac{4b}{\bar a}\bar x,
\tag{13}
\]

\[
\bar y+\frac{3\bar b}{a}y
=R_0(\tau)+R_1(\tau)x+\frac{9\bar b}{a^2}x^2.
\tag{14}
\]

The norm (3) completes to

\[
|y|^2+A(\tau)|x-x_0(\tau)|^2=R(\tau),
\qquad A>0.
\tag{15}
\]

These identities are first read on the generic stratum \(a\ne0\); the resulting Laurent conclusions extend across its zeros.

Suppose \(x\) has nonconstant \(w\)-dependence. Choose a generic transverse valuation and put

\[
X=\max(\deg x,\deg\bar x,0)>0,\qquad
Y=\max(\deg y,\deg\bar y,0).
\]

Orient the valuation so \(\deg x=X\). The nonzero quadratic term in (14) forces \(Y\ge2X\). Equation (15) gives
\(\operatorname{width}(y)\le2X\): otherwise the highest face of \(y\bar y\) would have no term with which to cancel.

If \(Y>2X\), the width bound makes \(y\) lie strictly on one side of zero. Its extreme cannot then cancel against \(\bar y\) in (14), whose right side has degree at most \(2X\) in either orientation. Hence \(Y=2X\).

Again using the width bound, \(y\) is one-sided. The two sides of (14) therefore have nonzero extreme coefficients at both \(+2X\) and \(-2X\), forcing \(x\) to have both extremes \(+X\) and \(-X\).

But (11) and (13) simplify to

\[
Ey=\frac32bD\bar x.
\tag{16}
\]

The right side has both nonzero extremes, since \(D\) annihilates no nonzero \(w\)-character. The left side cannot gain a character outside the one-sided support of \(y\). This is a contradiction.

Thus \(x\), and then \(z\), are independent of \(w\). Equation (15) makes \(|y|^2\) independent of \(w\), while (14) is a fixed real-linear constraint on \(y,\bar y\). Laurent factorization forces \(y\) independent of \(w\) too, including the singular real-linear case. Every negative \(Q\)-coefficient now vanishes, contradicting \(f_1\ne0\).

## The case \(M=3\)

The top negative forcing is \(Q_{-3}=C\chi_\sigma\), with \(C\ne0\), \(E\chi_\sigma=0\), and \(D\chi_\sigma=\lambda\chi_\sigma\), \(\lambda\ne0\). Let \(K=C/(\bar b\lambda)\). Integrating gives

\[
x=K\chi_\sigma-\frac a{4\bar b}\bar z+F(\tau).
\tag{17}
\]

Substitution in (11) gives

\[
Ey=-\frac38\bar aDz
+\frac52b\bar K\lambda\chi_{-\sigma}.
\tag{18}
\]

Project this equation onto the \(E\)-invariant Fourier modes. Since \(Ez=0\), it forces \(a_0=\langle a\rangle_\tau\ne0\) and

\[
z=z_0+Z\chi_{-\sigma},
\qquad
Z=-\frac{20}{3}\frac{b\bar K}{\bar a_0}\ne0.
\tag{19}
\]

Consequently

\[
x=X(\tau)\chi_\sigma+X_0(\tau),
\qquad
X=K\left(1+\frac{5a}{3a_0}\right),
\qquad
\langle X\rangle_\tau=\frac83K\ne0.
\tag{20}
\]

Equation (18) also writes
\[
y=Y(\tau)\chi_{-\sigma}+v(w),\qquad Ev=0,
\]

where
\[
Y'=\frac38\lambda Z(\bar a-\bar a_0).
\]

In (12), the quadratic terms have an additional coefficient
\(3\lambda\bar XZ\chi_{-2\sigma}\) on the right. If \(c_{\pm2\sigma}\) denote the corresponding fixed coefficients of \(v\), the \(+2\sigma\) equation is

\[
\bar a\,c_{2\sigma}+\frac53b\,\bar c_{-2\sigma}=0.
\]

If \(a\) varies, both coefficients vanish. The \(-2\sigma\) equation would then force \(\bar XZ=0\), contradicting (19)–(20). Therefore \(a\) is constant. Then \(Ey=0\), and the zero \(w\)-coefficient in (12) gives \(X_0'=0\). All coefficients are \(E\)-invariant, giving the excluded elliptic translation symmetry.

## The case \(M=2\)

Here \(Q_{-3}=0\), so

\[
x=F(\tau)-\frac a{4\bar b}\bar z,
\qquad
Ez=0,\qquad
Ey=-\frac38\bar aDz.
\tag{21}
\]

The top forcing \(Q_{-2}=C\chi_\sigma\), \(C\ne0\), integrates to

\[
\frac a3\bar y+\bar b y+\frac F2\bar z
-\frac{3a}{16\bar b}\bar z^2
=K\chi_\sigma+G(\tau),
\qquad K=C/\lambda\ne0.
\tag{22}
\]

As before \(E\chi_\sigma=0\), \(D\chi_\sigma=\lambda\chi_\sigma\), \(\lambda\ne0\).

If \(z\) is constant, \(x\) is independent of \(w\), and (3) makes \(|y|^2\) independent of \(w\). Since \(Ey=0\), \(y\) is a single \(w\)-character or a constant. The constant case makes \(Q_{-2}=0\); the nonconstant case makes
\[
Q_{-2}=\frac a3D\bar y+\bar bDy
\]
have two opposite nonzero characters. Neither can equal its required single-character forcing. Thus \(z\) is nonconstant.

Averaging the last equation of (21) in \(\tau\) gives \(\langle a\rangle_\tau=0\). Choose the mean-zero Laurent primitive \(v(\tau)\) satisfying

\[
v'=-\frac38\bar a.
\]

Then

\[
y=Y(w)+v(\tau)Dz.
\tag{23}
\]

Substitute (23) in (22), and project the vector space of Laurent functions of \(w\) modulo
\(\operatorname{span}_{\mathbb C}\{1,\bar z\}\). This removes the terms involving the unrestricted functions \(F,G\).

The functions \(a\) and \(\bar v\) have exactly the same nonzero \(\tau\)-support:
\[
a=-\frac83\bar\partial_\tau\bar v,
\]
and both have zero mean. Choose a generic \(\tau\)-valuation with
\[
A=\deg\bar v=\deg a>0,\qquad
A\ge B=\deg v,
\]
reversing its direction if needed. The projected term
\[
\frac13a\bar v\,\overline{Dz}
\]
has degree \(2A\). Every other projected term has degree at most \(A\) or \(B\le A\). Its nonzero leading Laurent product cannot cancel. Therefore

\[
\overline{Dz}\in\operatorname{span}_{\mathbb C}\{1,\bar z\}.
\]

The scalar Fourier equation implies

\[
z=z_0+c\chi_p,\qquad c\ne0,\quad D\chi_p=\lambda_p\chi_p,\quad\lambda_p\ne0.
\tag{24}
\]

Write
\[
y=Y(w)+T(\tau)\chi_p,\qquad Y_p=0.
\]

The \(\pm2p\) coefficients of (22), using that \(a\) is nonconstant with zero mean, force

\[
Y_{-2p}=0,\qquad
\bar Y_{2p}=\frac{9\bar c^2}{16\bar b}\ne0,\qquad
\sigma=2p.
\tag{25}
\]

The \(+p\) equation is consequently
\[
\frac a3\bar Y_{-p}+\bar bT=0.
\tag{26}
\]

On the other hand, positive transport in (21) gives
\[
T'=-\frac38\bar a\,\lambda_pc.
\]

If \(Y_{-p}=0\), these equations contradict each other immediately. Otherwise differentiating (26) gives
\[
a'=C_0\bar a,\qquad
C_0=\frac98\frac{\bar b\lambda_pc}{\bar Y_{-p}}\ne0,
\]
which is forbidden by (4). This excludes \(M=2\).

The \(M=2,3\) arguments do not divide by \(a\). The generic-stratum identities in \(M=1\) extend across zeros as Laurent identities.

## Scope and stopping point

All width-four positive branches are now excluded: \(m=2,N=6\) and \(m=3,N=7\) lie in the general strip (8), while \(m=1,N=5\) is covered above for \(M=1,2,3\). Larger \(m\) at width four were already inside the strip.

The proof does not classify the wider branch. It gives the necessary survivor range
\[
N-m\ge5,\qquad N>2m+2,\qquad 0<M<N-m.
\]

No optimization, numerical rerun, or commit was performed. Higher bands were not pursued in this bounded batch.
