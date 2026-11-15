# Real continuation of the low-frequency normalized branch

Date: 2026-11-15. The jointly analytic single-mode branch from [tangential linearization](tangential-linear.md) continues to every finite real normal radius while its scaled parameter remains sufficiently small. All fixed spatial and parameter derivatives satisfy a polynomial bound times one universal exponential in the scaled radius. Consequently the frequency cutoff of this branch extends smoothly to parameter zero on a fixed real normal ball. This supplies the low-frequency component needed to combine with a global real inverse for the complementary frequencies. This is an exploration derivation awaiting separate review.

The proof below is an energy argument for an ordinary linear hyperbolic evolution on the angular circle. It uses no holomorphic extension across the complex divisor and no continuation through a singularity of the parameter series.

## Fixed scaled parameter interval

For the mode \(e^{iky_1}\), the normal equation is
\[
\left[L_\varepsilon^x-k^2(\varepsilon+x_1^2-3x_2^2)\right]p_k=1.
\tag{1}
\]
Set \(X=kx\), \(\lambda=k^2\varepsilon\), and let \(p(X,\lambda)\) be the normalized mode-one germ. The preceding analytic contraction gives a fixed normal complex neighborhood and \(|\lambda|<1/2\) on which \(p\) is jointly analytic. Choose a fixed radius \(b>0\) whose closed real circle lies strictly inside this normal neighborhood, and then choose
\[
0<\lambda_1<b^2,
\tag{2}
\]
small enough that the initial germ is analytic on a neighborhood of
\(\{|X|\leq b,\ 0\leq\lambda\leq\lambda_1\}\).
Its Cauchy data at \(\rho=|X|=b\), including every \(\lambda\) derivative, are bounded uniformly on this compact parameter interval. They are also holomorphic in an angular strip of some positive width.

In polar normal coordinates \((\rho,\theta)\), the equation for \(p\) is
\[
(\lambda+\rho^2)p_{\rho\rho}
+(\lambda/\rho+9\rho)p_\rho
+(\lambda/\rho^2-3)p_{\theta\theta}
+\left[12-\lambda+\rho^2(1-2\cos2\theta)\right]p=1.
\tag{3}
\]
For \(\rho\geq b\), put \(Q=\rho^2+\lambda\) and rewrite this as
\[
p_{\rho\rho}+Bp_\rho-c^2p_{\theta\theta}+Vp=f,
\tag{4}
\]
where
\[
B=\frac1\rho+\frac{8\rho}{Q}>0,\qquad
c^2=\frac4Q-\frac1{\rho^2}>0,
\]
\[
V=-1+\frac{12+4\rho^2\sin^2\theta}{Q},\qquad
f=Q^{-1}.
\tag{5}
\]
The angular speed satisfies \(c^2\asymp\rho^{-2}\), uniformly in the parameter interval, and
\[
\partial_\rho c^2
=\frac{2(\lambda-\rho^2)(\lambda+3\rho^2)}{\rho^3Q^2}<0.
\tag{6}
\]
Thus (4) is strictly hyperbolic on each finite exterior annulus, with positive damping and a decreasing angular energy coefficient.

## Energy with one exponential constant

For a solution \(w\) of the left side of (4) with forcing \(h\), define
\[
\mathcal E[w]^2
=\int_{S^1}\left(|w_\rho|^2+c^2|w_\theta|^2+|w|^2\right)d\theta.
\tag{7}
\]
Multiplication by \(\overline{w_\rho}\), integration by parts in \(\theta\), and (6) give
\[
\frac d{d\rho}\mathcal E[w]
\leq C\mathcal E[w]+\|h\|_{L^2(S^1)}.
\tag{8}
\]
Here the damping term and the derivative of \(c^2\) have favorable signs. The remaining potential contribution is bounded because \(V\) is uniformly bounded for \(\rho\geq b\). The constant \(C\) depends on the fixed choice of \(b,\lambda_1\), but not on a derivative order or on the outer radius.

For angular derivatives, only \(V\) fails to commute with \(\partial_\theta\). The commutator at angular order \(m\) contains only lower angular orders. Thus, writing \(\mathcal E_m=\mathcal E[\partial_\theta^mp]\),
\[
\mathcal E_m'
\leq C\mathcal E_m+C_m\sum_{j<m}\mathcal E_j+C_m.
\tag{9}
\]
The same leading constant \(C\) works for every \(m\). Induction and variation of constants yield
\[
\mathcal E_m(\rho)\leq C_m(1+\rho)^{N_m}e^{C\rho}.
\tag{10}
\]
Increasing the derivative order changes the polynomial, not the exponential constant. This distinction is needed when summing an analytic tangential spectrum and then taking arbitrarily many derivatives.

Parameter differentiation retains this structure. Let \(w_n=\partial_\lambda^np\). Its equation has the same left side as (4), and its forcing consists of parameter derivatives of \(f\) and terms
\[
(\partial_\lambda^jB)\partial_\rho w_{n-j},\quad
(\partial_\lambda^jc^2)\partial_\theta^2w_{n-j},\quad
(\partial_\lambda^jV)w_{n-j},\qquad j\geq1.
\tag{11}
\]
For \(\rho\geq b\),
\[
\partial_\lambda^jB=O_j(\rho^{-2j-1}),\qquad
\partial_\lambda^jc^2=4(-1)^jj!Q^{-j-1}=O_j(\rho^{-2j-2}),
\]
\[
\partial_\lambda^jV=O_j(\rho^{-2j}),\qquad
\partial_\lambda^jf=O_j(\rho^{-2j-2}).
\tag{12}
\]
The second angular derivative in (11) is controlled by the energy with one additional angular derivative, at the cost \(c^{-1}=O(\rho)\). Hence its full coefficient is only \(O_j(\rho^{-2j-1})\). In particular it is bounded, and even integrable, along the exterior radius.

Induct first on \(n\), and then on \(m\). Terms with extra angular derivatives in (11) have strictly smaller parameter order, so they have already been estimated. Terms at parameter order \(n\) arising from the angular commutator have strictly smaller angular order. Applying (8) at each step gives
\[
\mathcal E[\partial_\lambda^n\partial_\theta^mp](\rho)
\leq C_{n,m}(1+\rho)^{N_{n,m}}e^{C\rho},
\tag{13}
\]
with the same \(C\) for every fixed pair \((n,m)\). Higher radial derivatives follow from (4) and its differentiated equations; the coefficients and their derivatives cost only additional powers of \(1+\rho\). Cartesian derivatives follow from the polar differentiation formulas on \(\rho\geq b\), while the original analytic germ controls \(\rho\leq b\).

The linear hyperbolic Cauchy problem on every finite annulus therefore has a unique smooth solution, and (13) prevents a finite-radius breakdown. Smooth dependence on \(\lambda\in[0,\lambda_1]\) follows from the differentiated equation and the same estimate. The resulting continuation satisfies, for each normal multi-index \(\alpha\) and integer \(n\geq0\),
\[
\boxed{\quad
\sup_{|X|\leq T,\ 0\leq\lambda\leq\lambda_1}
|\partial_X^\alpha\partial_\lambda^np(X,\lambda)|
\leq C_{\alpha,n}(1+T)^{N_{\alpha,n}}e^{CT}.
\quad}
\tag{14}
\]

The continuation is real analytic in spatial variables for each fixed parameter. One direct justification retains a smaller complex angular strip from the initial data. For each shift \(\theta\mapsto\theta+i\sigma\), the principal coefficients in (4) remain real and unchanged, while the potential remains uniformly bounded on a fixed strip. The same energy argument constructs the shifted complex solution for every finite radius. Differentiating in \(\sigma\) and using uniqueness preserves the Cauchy–Riemann relation, so the solution stays holomorphic in \(\theta\). At each finite radius, analytic Cauchy–Kowalevski in the radial variable then gives local joint spatial analyticity; hyperbolic uniqueness identifies it with the constructed solution. This use of Cauchy–Kowalevski is the standard theorem already cited in [the positive-germ note](tangential-positive-germ.md).

## Consequence on a fixed real ball

Returning to physical variables gives an exact mode solution
\[
p_k(x,\varepsilon)=p(kx,k^2\varepsilon)
\]
on every finite real normal ball whenever \(0\leq k^2\varepsilon\leq\lambda_1\). Equation (14) yields
\[
\boxed{\quad
\sup_{|x|\leq R,\ 0\leq k^2\varepsilon\leq\lambda_1}
|\partial_x^\alpha\partial_\varepsilon^np_k(x,\varepsilon)|
\leq C_{\alpha,n}k^{|\alpha|+2n}(1+kR)^{N_{\alpha,n}}e^{CkR}.
\quad}
\tag{15}
\]
There is one fixed exponential constant for all derivative orders.

Let \(|b_k|\leq Ce^{-ak}\), choose a smooth cutoff \(\chi\) supported in \([0,\lambda_1)\) and equal to one near zero, and define
\[
P_{\mathrm{low}}(x,y,\varepsilon)
=\sum_{k\geq1}b_k\chi(k^2\varepsilon)
p_k(x,\varepsilon)\cos(ky).
\tag{16}
\]
For \(\varepsilon>0\), the sum is locally finite. At \(\varepsilon=0\), use the infinite sum with \(\chi(0)=1\). Choose a real normal radius \(R>0\) and tangential strip width \(a'>0\) so that
\[
CR+a'<a.
\tag{17}
\]
Every fixed spatial and parameter derivative of (16) is then dominated by a summable sequence of the form
\[
C_{\alpha,n,m}\,k^N e^{-(a-a'-CR)k}.
\]
Dominated convergence proves that (16) is \(C^\infty\) through \(\varepsilon=0\) on the fixed real normal ball \(|x|<R\), with values holomorphic in the narrower tangential strip. Its parameter derivatives at zero are the exact modewise derivatives of the normalized branch, continued to this real ball. The cutoff does not change these derivatives because it is constant near zero for each fixed mode.

The source of (16) is
\[
\mathcal L_\varepsilon P_{\mathrm{low}}
=\sum_{k\geq1}b_k\chi(k^2\varepsilon)\cos(ky).
\tag{18}
\]
The missing source is supported at frequencies \(k\geq c/\sqrt\varepsilon\), and is exponentially flat in \(\varepsilon\) in every narrower tangential strip. An exact real inverse for that complementary source with polynomial losses in \(\varepsilon^{-1},k\) and growth \(e^{C'kR}\) can therefore be added without changing any parameter jet, after reducing \(R\) so that \((C+C')R+a'<a\). The present note proves the low-frequency continuation and smooth matching on the entire fixed real ball; construction and estimates for that complementary inverse are a separate step.
