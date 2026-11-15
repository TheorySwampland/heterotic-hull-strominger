# Parameter jet loss and normal-frequency amplification

Date: 2026-11-15. This note identifies two different restrictions on a right inverse for the full flat normalized linear operator. First, every jointly smooth solution family has core parameter jets that cost two spatial derivatives per parameter derivative. This excludes a fixed-loss tame estimate in the ordinary isotropic smooth grading. Second, the canonical jointly analytic branch for a purely normal oscillatory source has exponential amplification at each fixed positive parameter. That second restriction concerns the canonical branch and can be avoided in principle by a different selection with frequency-dependent flat corrections. Neither restriction proves nonexistence of smooth solutions or excludes every analytic-scale iteration. This is an exploration derivation awaiting separate review.

## Finite differential structure of the core jet

Write
\[
\mathcal L_\varepsilon=A+B+\varepsilon(C+D),
\]
where
\[
A=L_0^x,\qquad
B=\left[-3|x|^2I+4xx^T\right]:D_y^2,
\qquad C=\Delta_x,\qquad D=\Delta_y.
\tag{1}
\]
The operator \(A\) preserves normal polynomial degree and is invertible at every such degree. In normal complex coordinates \(\zeta=x_1+ix_2\), \(\eta=x_1-ix_2\), its eigenvalues are
\[
\lambda_{ab}=4(a^2-ab+b^2+2a+2b+3)>0.
\]
The operator \(B\) raises normal degree by two and differentiates tangentially twice; \(C\) lowers normal degree by two; \(D\) preserves normal degree and differentiates tangentially twice.

Let \(P_{d,n}\) and \(f_{d,n}\) denote the homogeneous normal-degree-\(d\), parameter-degree-\(n\) Taylor coefficients of a smooth solution and source. The equation gives
\[
A_dP_{d,n}
=f_{d,n}-BP_{d-2,n}-CP_{d+2,n-1}-DP_{d,n-1},
\tag{2}
\]
with negative indices interpreted as zero. Induction first on \(n\), then on \(d\), determines each coefficient. In particular, \(P_{d,n}\) depends only on source coefficients \(f_{e,j}\) with
\[
0\leq j\leq n,\qquad
e\leq d+2(n-j),\qquad e\equiv d\pmod2,
\]
and uses tangential derivatives of total order exactly \(d+2(n-j)-e\). Thus
\[
\left.\partial_x^\alpha\partial_\varepsilon^nP\right|_{x=0,\varepsilon=0}
\]
is a finite constant-coefficient differential expression in source jets of weighted order
\[
|\gamma|+|\beta|+2j=|\alpha|+2n,
\tag{3}
\]
where \(\gamma,\beta,j\) are respectively the source's normal, tangential, and parameter derivative orders. The numerical coefficients include the factorial conversion between Taylor coefficients and derivatives. This conclusion requires joint smoothness at the limiting core, not analyticity.

For example, direct evaluation of the first two weighted degrees gives
\[
P(0,y,0)=\frac{f(0,y,0)}{12},
\]
\[
\partial_\varepsilon P(0,y,0)
=\frac{\partial_\varepsilon f(0,y,0)}{12}
-\frac{\Delta_x f(0,y,0)}{384}
-\frac{\Delta_y f(0,y,0)}{128}.
\tag{4}
\]
For a source \(g(y_1)\) independent of \(x,\varepsilon\), the previously computed core coefficients give the exact formula
\[
\partial_\varepsilon^nP(0,y,0)
=n!c_n(-\partial_{y_1}^2)^ng(y_1),
\qquad c_n\geq12^{-n-1}.
\tag{5}
\]

## Failure of a fixed loss in the ordinary smooth grading

Suppose a solution selection \(S\) for sources independent of \(\varepsilon\) satisfied, on fixed real neighborhoods reaching \(\varepsilon=0\),
\[
\|Sg\|_{C^m}\leq C_m\|g\|_{C^{m+r}}
\tag{6}
\]
for one fixed finite loss \(r\), with all variables assigned ordinary derivative order one. The source may be restricted to trigonometric polynomials. Take \(g(y)=\cos(ky)\) and \(m=n>r\). Formula (5) forces the left side to be at least \(n!c_n k^{2n}\), whereas the right side is at most a constant times \(k^{n+r}\). Letting \(k\to\infty\) contradicts (6).

The obstruction applies to every jointly smooth solution selection with these core jets, including selections modified by homogeneous terms flat in the parameter. It is not only a defect of the particular cutoff construction. Likewise, in a separate grading, controlling the \(n\)-th parameter derivative necessarily requires up to \(2n\) tangential derivatives, so one fixed tangential loss independent of \(n\) cannot suffice.

A parabolic grading that assigns weight two to \(\partial_\varepsilon\) and weight one to spatial derivatives removes this counting contradiction: both sides of (3) then have the same weighted order. This observation does not establish a tame inverse in that grading, nor does it supply a nonlinear iteration theorem.

## Explicit analytic-strip cost and factorial growth

Let \(\mathcal A_a\) be the periodic Fourier Wiener space with norm
\[
\|g\|_a=\sum_{k\in\mathbb Z}|\widehat g_k|e^{a|k|}.
\]
For a strip loss \(\delta>0\),
\[
\|(-\partial_y^2)^ng\|_{a-\delta}
\leq\sup_{t\geq0}t^{2n}e^{-\delta t}\,\|g\|_a
\leq(2n)!\delta^{-2n}\|g\|_a.
\tag{7}
\]
The contraction used in [tangential linearization](tangential-linear.md), at normal radius one and parameter radius \(1/2\), has norm at most \(19/24\). Its unit-source solution therefore has Wiener norm at most \((1/12)/(1-19/24)=2/5\). Consequently
\[
c_n\leq\frac25\,2^n.
\]
Combining this with (5) and (7) gives
\[
\boxed{\quad
\|\partial_\varepsilon^nP(0,\cdot,0)\|_{a-\delta}
\leq\frac25\left(\frac2{\delta^2}\right)^n n!(2n)!\,\|g\|_a.
\quad}
\tag{8}
\]
Thus a positive analytic strip margin can absorb each fixed derivative order, but the cost is not uniform in that order.

The factorial scale is sharp up to geometric factors. For
\[
g(y)=\sum_{k\geq1}e^{-ak}\cos(ky),
\]
the \(n\)-th core Taylor coefficient at \(y=0\) is
\(A_n=c_n\sum_{k\geq1}e^{-ak}k^{2n}\). Comparison with the gamma integral gives
\[
e^{-a}\frac{(2n)!}{a^{2n+1}}
\leq\sum_{k\geq1}e^{-ak}k^{2n}
\leq e^a\frac{(2n)!}{a^{2n+1}}.
\]
Hence
\[
\frac{e^{-a}}{12a}\left(\frac1{12a^2}\right)^n(2n)!
\leq A_n
\leq\frac{2e^a}{5a}\left(\frac2{a^2}\right)^n(2n)!.
\tag{9}
\]
In the convention that a formal series is Gevrey of order \(s\) when its coefficients are bounded by a geometric factor times \((n!)^s\), this is exact order two. In the convention for functions, which bounds their actual \(n\)-th derivatives by a geometric factor times \((n!)^s\), any realization of these jets needs order at least three, since the derivatives are \(n!A_n\). Equation (9) states the convention-independent content. It does not assert a Gevrey bound for a particular exact PDE realization away from zero.

## Entire normal source with exponential core amplification

Now take the source \(f_N(x)=\cos(Nx_1)\), independent of the tangential variables. Consider its canonical jointly analytic solution of
\[
(L_0^x+4\varepsilon\partial_\zeta\partial_\eta)P_N=f_N.
\tag{10}
\]
Only the source monomial \(\zeta^n\eta^n\) can reach the core after \(n\) pair-lowering derivatives. Its coefficient is
\[
\frac{(-1)^nN^{2n}}{4^n(n!)^2}.
\]
The signs cancel those of the inverse's \(n\) lowering steps, and the derivative factors cancel \(4^n(n!)^2\). Since
\[
\lambda_{jj}=4(j+1)(j+3),\qquad
\prod_{j=0}^n\lambda_{jj}
=\frac{4^{n+1}(n+1)!(n+3)!}{2},
\]
the exact core series is
\[
P_N(0,\varepsilon)
=\sum_{n\geq0}\frac{2(N^2\varepsilon)^n}
{4^{n+1}(n+1)!(n+3)!}.
\tag{11}
\]

This is an actual entire jointly analytic solution branch, not only a formal core computation. To verify convergence of the full branch, split the cosine into homogeneous source terms
\(f_m=(-1)^mN^{2m}x_1^{2m}/(2m)!\). On a normal complex Wiener radius \(r>0\) and parameter radius \(E\), the operator
\(T=(L_0^x)^{-1}4\varepsilon\partial_\zeta\partial_\eta\)
has norm at most \(E/r^2\), and is nilpotent of index \(m+1\) on the weighted-degree-\(2m\) space. Therefore its finite inverse gives
\[
\|P_m\|_{r,E}
\leq\frac{(m+1)N^{2m}\max(r^2,E)^m}{12(2m)!}.
\tag{12}
\]
The sum converges for every finite \(r,E\). It solves (10) and agrees with the unique joint germ.

With \(z=N\sqrt\varepsilon\), the defining series of the modified Bessel function gives
\[
P_N(0,\varepsilon)=\frac{8I_2(z)-z^2}{z^4},
\tag{13}
\]
with removable value \(1/12\) at \(z=0\). See [NIST DLMF, equation 10.25.2](https://dlmf.nist.gov/10.25.E2) for the defining series. The standard positive-real asymptotic of \(I_2\) then yields
\[
P_N(0,\varepsilon)
\sim\frac8{\sqrt{2\pi}}\frac{e^{N\sqrt\varepsilon}}
{(N\sqrt\varepsilon)^{9/2}}
\quad(N\to\infty,\ \varepsilon>0\text{ fixed}).
\tag{14}
\]
This uses [NIST DLMF, equation 10.40.1](https://dlmf.nist.gov/10.40.E1). An exponential lower bound sufficient for the conclusion also follows directly from one positive term of (11) with \(n\) proportional to \(N\sqrt\varepsilon\).

For every finite \(s\), the real \(C^s\) norm of \(f_N\) grows only like \(N^s\). Equation (14) therefore rules out a bounded map from any finite real normal derivative norm to even the core \(C^0\) norm at fixed positive parameter, for this canonical analytic branch. It also shows a necessary normal analytic radius threshold in this test: an input holomorphic norm of radius \(r\) grows like \(e^{Nr}\), so no such norm can bound the canonical core uniformly when \(r<\sqrt\varepsilon\).

This fixed-positive-parameter amplification is not an invariant of all smooth solution selections. The subsequent [general-source construction](tangential-general-source.md) switches normal frequencies before \(N^2\varepsilon\) becomes large and uses exact homogeneous corrections flat at parameter zero for each fixed smooth source. It supplies a continuous smooth inverse, but does not settle uniform finite parabolic loss. The unconditional obstruction is the core-jet derivative count in (5)–(6); the Bessel amplification rules out a finite-normal-derivative estimate for the canonical jointly analytic selection itself.
