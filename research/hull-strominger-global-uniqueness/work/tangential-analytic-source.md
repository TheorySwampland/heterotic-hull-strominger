# Normal-dependent analytic source and the available inverse scale

Date: 2026-11-15. The real fixed-ball construction extends to sources analytic in both normal variables and periodic tangential variables, including families smooth in the parameter with values in a fixed analytic source space. The resulting right inverse is bounded into smooth normal functions and a narrower tangential analytic strip. This is a mixed input/output estimate, not a closed normal-analytic inverse scale and not a fixed-loss inverse in the usual isotropic smooth grading. The distinction is supported by explicit jet and normal-frequency obstructions in [tangential jet loss](tangential-jet-loss.md). This is an exploration derivation awaiting separate review.

## Source and output norm

The subsequent [general-source inverse](tangential-general-source.md) removes normal analyticity from the input by adding a normal-frequency cutoff. It gives a continuous smooth right inverse, while uniform finite parabolic loss and nonlinear principal perturbations remain open. The analytic-input estimate below remains valid as a separate quantitative specialization.

Let \(y\in\mathbb T^2\), \(x\in\mathbb R^2\), and
\[
\zeta=x_1+i x_2,\qquad \eta=x_1-i x_2.
\]
For a normal holomorphic power series \(h=\sum_{p,q}h_{pq}\zeta^p\eta^q\), use the Wiener norm
\[
\|h\|_{\mathcal A_\rho}
=\sum_{p,q\geq0}|h_{pq}|\rho^{p+q}.
\tag{1}
\]
It controls all real normal derivatives on a smaller ball by Cauchy estimates. Rotation of the real normal plane multiplies the coefficients by phases, so it preserves this norm.

For \(f(x,y)=\sum_{k\in\mathbb Z^2}f_k(x)e^{ik\cdot y}\), put
\[
\|f\|_{\mathcal A_{\rho,a}}
=\sum_k e^{a|k|}\|f_k\|_{\mathcal A_\rho}.
\tag{2}
\]
Here \(|k|\) is Euclidean. This norm gives a holomorphic extension to the tangential tube \(|\operatorname{Im}y|_2<a\). For the output define
\[
\|P\|_{\mathcal X^m_{R,a'}}
=\sum_k e^{a'|k|}\|P_k\|_{C^m(\overline B_R)}.
\tag{3}
\]
This requires only real normal smoothness. Tangential derivatives can be included by additional factors \(|k|^s\), or estimated on a further smaller strip.

Consider
\[
\mathcal L_\varepsilon P
=12P+12x\cdot\partial_xP+
\left[(\varepsilon-3|x|^2)I+4xx^T\right]:
\left(D_x^2P+D_y^2P\right).
\tag{4}
\]
For each \(k\ne0\), rotate the normal plane so its first axis is parallel to \(k\). The mode equation is then exactly
\[
\left[L_\varepsilon^x-|k|^2(\varepsilon+x_1^2-3x_2^2)\right]p_k=f_k.
\tag{5}
\]
Every estimate below is invariant under this rotation, and hence is uniform in the direction of \(k\).

## Uniform low-frequency initial inverse

Fix \(\rho>0\) and set
\[
K_k=\frac2\rho+|k|,\qquad
X=K_kx,\qquad
\lambda=K_k^2\varepsilon,\qquad
\nu=\frac{|k|^2}{K_k^2}\in[0,1].
\tag{6}
\]
The scaled equation is
\[
\left[L_\lambda^X-\nu(\lambda+X_1^2-3X_2^2)\right]p
=F_k(X),\qquad F_k(X)=f_k(X/K_k),
\tag{7}
\]
with the preceding rotation understood. Since \(K_k\rho\geq2\), the source has a fixed complex \(X\)-neighborhood and
\[
\|F_k\|_{\mathcal A_1}\leq\|f_k\|_{\mathcal A_\rho}.
\tag{8}
\]

The contraction in [tangential linearization](tangential-linear.md) applies uniformly for \(\nu\in[0,1]\). In the transformed normal coefficient variables its operator norm is bounded by
\[
\frac E{r^2}+\nu\frac{E+3r^2}{12}.
\]
At \(r=1\), \(E=1/2\), this is at most \(19/24\). Thus (7) has a unique normalized analytic solution on a fixed smaller normal neighborhood and parameter disk, with norm bounded by a constant times (8). Each fixed \(\lambda\) or normal derivative on a smaller neighborhood has the same source norm bound, with an order-dependent constant.

Choose once and for all a small initial normal radius \(b\), then fixed
\[
0<\lambda_0<\lambda_1<b^2
\tag{9}
\]
inside that parameter disk. These constants are independent of \(k,\rho\), and the source. The Cauchy data at \(|X|=b\), together with all their parameter derivatives, are bounded by \(C_n\|f_k\|_{\mathcal A_\rho}\).

## Real continuation with a normal-dependent source

The energy proof in [low-frequency continuation](tangential-low-frequency.md) extends directly to (7). With scaled radius \(r=|X|\), \(Q=r^2+\lambda\), its exterior equation is
\[
p_{rr}+Bp_r-c^2p_{\theta\theta}+V_\nu p=F_k/Q,
\tag{10}
\]
where
\[
B=\frac1r+\frac{8r}{Q},\qquad
c^2=\frac4Q-\frac1{r^2},\qquad
V_\nu=\frac{12}{Q}-\nu+
\frac{4\nu r^2\sin^2\theta}{Q}.
\tag{11}
\]
On \(r\geq b\), the favorable signs \(B>0\) and \((c^2)'<0\) remain unchanged. The potential and its derivatives have the same bounds uniformly for \(\nu\in[0,1]\).

Suppose \(R<\rho/4\). Along the physical real ball \(|x|\leq R\), the complex angular shift \(|\operatorname{Im}\theta|<\log2\) stays strictly inside the normal polydisk of radius \(\rho\). Therefore
\[
\sup_{b\leq r\leq K_kR}
|\partial_r^j\partial_\theta^mF_k|
\leq C_{j,m}\|f_k\|_{\mathcal A_\rho}.
\tag{12}
\]
Normal radial differentiation introduces \(K_k^{-j}\), which offsets the Cauchy scale \(\rho^{-j}\) because \(K_k\rho\geq2\). Angular differentiation is controlled by the fixed angular strip. No additional source derivative seminorm is needed beyond (1).

In the energy induction, the new source term in (10) is consequently bounded at every fixed angular and radial order by (12). Parameter derivatives of the equation differentiate \(Q^{-1}\), and the same lower-parameter-order induction applies. It follows that the low branch satisfies
\[
\boxed{
\begin{aligned}
&\|\partial_\varepsilon^nS^{\mathrm{low}}_{k,\varepsilon}f_k\|_{C^m(\overline B_R)}\\
&\qquad\leq C_{m,n}K_k^{m+2n}(1+K_kR)^{N_{m,n}}
e^{CK_kR}\|f_k\|_{\mathcal A_\rho},
\qquad 0\leq K_k^2\varepsilon\leq\lambda_1.
\end{aligned}}
\tag{13}
\]
The exponential constant \(C\) is independent of \(m,n\). This is the substantive source extension of the previous low-frequency result. It includes \(k=0\), where \(\nu=0\).

For a source family smooth in \(\varepsilon\) with values in \(\mathcal A_\rho\), applying this linear operator at each parameter and differentiating gives a sum involving only \(\partial_\varepsilon^jf_k\), \(j\leq n\). The factor \(K_k^{2n}\) in (13) becomes \(K_k^{2(n-j)}\) on the term with \(j\) source derivatives, apart from the fixed polynomial factor supplied by the energy estimate.

## Exact gluing and the bounded mixed-space inverse

The real high-frequency inverse in [tangential source estimate](tangential-source-estimate.md) accepts arbitrary smooth normal source. For each fixed output derivative order, its estimates have polynomial losses in \(\varepsilon^{-1}\) and \(|k|\), a factor \(e^{6|k|R}\), and finitely many source normal derivatives. Its fixed-positive-parameter spatial Sobolev estimate has a loss of two normal derivatives; parameter differentiation introduces further finite losses. Cauchy estimates on \(R<\rho/4\) bound all the needed source normal derivatives by \(\|f_k\|_{\mathcal A_\rho}\).

Choose a smooth cutoff \(\chi\) equal to one on \([0,\lambda_0]\) and supported in \([0,\lambda_1)\). For \(\varepsilon>0\), define the linear selection
\[
\begin{aligned}
(T_\varepsilon f)_k={}&
\chi(K_k^2\varepsilon)S^{\mathrm{low}}_{k,\varepsilon}f_k\\
&+\left[1-\chi(K_k^2\varepsilon)\right]
S^{\mathrm{high}}_{k,\varepsilon}f_k.
\end{aligned}
\tag{14}
\]
Both branches solve the same mode equation, so \(\mathcal L_\varepsilon T_\varepsilon f=f\) exactly. No parameter derivative occurs in \(\mathcal L_\varepsilon\), so the cutoff produces no error term.

Let \(C_*\) be the maximum of the low- and high-branch exponential constants. Take
\[
0<R<\rho/4,\qquad
\delta:=a-a'-C_*R>0,
\qquad
0<\varepsilon_*\leq\lambda_0\rho^2/16.
\tag{15}
\]
For every \(m,n\), there are finite constants and finite polynomial exponents, depending on these fixed choices, such that
\[
\boxed{\quad
\sup_{0\leq\varepsilon\leq\varepsilon_*}
\|\partial_\varepsilon^n[T_\varepsilon f(\varepsilon)]\|_{\mathcal X^m_{R,a'}}
\leq C_{m,n,\rho,R,\delta}
\sum_{j=0}^n
\sup_{0\leq\varepsilon\leq\varepsilon_*}
\|\partial_\varepsilon^jf(\varepsilon)\|_{\mathcal A_{\rho,a}}.
\quad}
\tag{16}
\]
The value at zero is defined by the low branch. The proof gives the following precise loss accounting.

* The unavoidable exponential tangential cost in this construction is bounded by \(C_*R\). The extra positive margin \(\delta\) absorbs the finite frequency powers associated with any fixed derivative order.
* Every fixed source derivative order needed by the real inverse is controlled by the single normal analytic norm at radius \(\rho\); this does not mean that finitely many real normal derivatives control that norm.
* At output parameter order \(n\), only source parameter derivatives through order \(n\) are used. The constants in (16) are not asserted to be uniform or merely exponential in \(m,n\).

For the high branch, its support satisfies \(K_k^2\varepsilon\geq\lambda_0\). Hence
\[
\varepsilon^{-N}\leq\lambda_0^{-N}K_k^{2N},
\tag{17}
\]
so every polynomial parameter loss becomes a frequency power. The remaining multiplier is bounded by a constant times \(K_k^D e^{-\delta|k|}\), whose supremum is finite. This proves the uniform bound in (16), including cutoff derivatives.

The choice of \(\varepsilon_*\) also makes every high-branch frequency satisfy
\[
|k|\geq\frac{\sqrt{\lambda_0}}{2\sqrt\varepsilon}.
\]
Consequently its contribution and every fixed spatial or parameter derivative are \(O(\varepsilon^{-N}e^{-c/\sqrt\varepsilon})\) after using the remaining tangential strip margin. This part is flat at zero. The low branch converges with all fixed derivatives by (13), and its cutoff equals one near zero for every fixed frequency. Thus (14) extends jointly \(C^\infty\) in the real normal, tangential, and parameter variables through \(\varepsilon=0\) on the fixed ball. Its core jets agree with the unique normalized formal recursion, also for parameter-dependent source.

## Limit for an iteration

Equation (16) is a bounded right inverse from a normal-analytic source space to a normal-smooth output space with a narrower tangential strip. The current high-branch proof does not control its normal derivative constants by factorial bounds across the sonic circle. It therefore does not establish normal real analyticity of the output, even for an individual mode across that circle. In particular, a nonlinear residual formed from this output is not yet known to lie in the input space \(\mathcal A_{\rho,a}\). The present estimate alone does not close an analytic iteration.

There is also a rigorous obstruction to an ordinary fixed-loss smooth estimate for any selection with the required normalized jets. For source \(\cos(ky_1)\), the core has
\[
\partial_\varepsilon^nP(0,y,0)
=n!c_n k^{2n}\cos(ky_1),\qquad c_n>0.
\]
An isotropic bound of the form \(\|Tf\|_{C^m}\leq C_m\|f\|_{C^{m+d}}\), with fixed \(d\), would require \(k^{2m}\lesssim k^{m+d}\) and fails for \(m>d\). Counting a parameter derivative as two spatial derivatives removes this counting obstruction, but does not itself prove a right-inverse estimate. The finite differential-jet formula and explicit factorial strip bounds are given in [tangential jet loss](tangential-jet-loss.md).

Finally, the canonical analytic branch at fixed positive parameter has a separate normal-frequency amplification. For normal-only source \(\cos(Nx_1)\), its exact core is
\[
\frac{8I_2(N\sqrt\varepsilon)-N^2\varepsilon}{N^4\varepsilon^2},
\]
with removable value \(1/12\) at zero, and grows like \(e^{N\sqrt\varepsilon}\) times a negative power of \(N\sqrt\varepsilon\). Thus no finite collection of real normal derivative seminorms bounds that canonical analytic selection at a fixed positive parameter. This last obstruction is specific to that selection: a normal-frequency cutoff followed by a different real inverse could change it by terms flat at zero. It is not a nonexistence theorem for every smooth normalized selection.
