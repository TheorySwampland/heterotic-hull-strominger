# Tangential obstruction to parameter analyticity

Date: 2026-11-15. The local analytic deformation theorem for two real normal coordinates does not extend unchanged to arbitrary tangential dependence. Already the full flat linearized operator has analytic forcing for which no solution is jointly analytic in the normal coordinates, tangential coordinates, and core parameter at zero. A single tangential Fourier mode has a finite parameter radius proportional to the inverse square of its frequency. Infinite spectra can make the common radius zero, even for an entire tangential source. This is an exploration derivation awaiting separate review.

The statement is about the linearized normalized family. It does not exclude smooth families for positive parameter, nonanalytic dependence on the parameter, or nonlinear branches without analytic dependence on source amplitude.

The subsequent [resonance analysis](tangential-resonance.md) identifies the finite radius as a simple positive Fredholm pole on fixed complex normal domains. It also constructs exact shrinking-domain solutions with smooth prescribed core jets, keeping the analytic-domain obstruction distinct from the unresolved smooth real-domain problem.

## Full flat linearization

On flat \(\mathbb C^2\), write
\[
z_j=x_j+i y_j,\qquad
s=x_1^2+x_2^2,\qquad q=s+\varepsilon.
\]
For a reciprocal variation \(\delta w=q^3P\), the linearized four-times scalar source operator is
\[
\mathcal L_\varepsilon P
=12P+12x\cdot\nabla_xP+
\left[(\varepsilon-3s)I+4x\otimes x\right]:
\left(D_x^2P+D_y^2P\right).
\tag{1}
\]
Restricting to functions independent of \(y\) recovers the operator in [fixed-source deformation](fixed-source-deformation.md). The additional \(\varepsilon\Delta_y\) term is material to parameter analyticity.

For the geometric normalization, take \(\kappa=i\sum_jdz_j\wedge d\bar z_j\), \(D=i\partial\bar\partial\), and write \(Dv\wedge\kappa+2(D\log v)^2=\sigma\,\kappa^2/2\). Since \(Dq=\kappa/2\), the closed-coefficient identity gives, at \(v=q^{-1}\),
\[
\delta\bigl[Dv\wedge(\kappa-2Dw)\bigr]=-2Dv\wedge D(\delta w).
\]
Writing \(H_{\mathbb C}\) for the complex Hessian,
\[
\operatorname{cof}H_{\mathbb C}(q^{-1})
=\frac{(3s-\varepsilon)I-4x\otimes x}{2q^3}.
\]
Its contraction with the imaginary antisymmetric part of \(H_{\mathbb C}(\delta w)\) vanishes. Therefore
\[
4\delta\sigma
=q^{-3}\left[(\varepsilon-3s)I+4x\otimes x\right]:
\left[D_x^2(\delta w)+D_y^2(\delta w)\right].
\]
Substitution of \(\delta w=q^3P\) gives (1), including its zeroth-order coefficient and the tangential term.

Consider the forcing \(e^{ik y_1}\), with \(k>0\), and write
\(P=p_k(x,\varepsilon)e^{ik y_1}\). Equation \(\mathcal L_\varepsilon P=e^{ik y_1}\) becomes
\[
\left[L_\varepsilon^x-k^2(\varepsilon+x_1^2-3x_2^2)\right]p_k=1,
\tag{2}
\]
where
\[
L_\varepsilon^x
=12+12x\cdot\nabla_x+
(\varepsilon-3s)\Delta_x+
4x^T(D_x^2)x.
\]
Scaling gives
\[
p_k(x,\varepsilon)=p_1(kx,k^2\varepsilon)
\tag{3}
\]
for the unique formal joint germ.

## Positive coefficient recurrence

Complexify the normal variables and put
\[
\zeta=x_1+i x_2,\qquad \eta=x_1-i x_2.
\]
The zero-parameter normal operator is diagonal:
\[
L_0^x(\zeta^a\eta^b)
=\lambda_{ab}\zeta^a\eta^b,\qquad
\lambda_{ab}=4(a^2-ab+b^2+2a+2b+3)>0.
\]
Also
\[
\Delta_x=4\partial_\zeta\partial_\eta,\qquad
x_1^2-3x_2^2=\zeta^2-\zeta\eta+\eta^2.
\]

For \(k=1\), make the further linear complex substitution
\(\zeta=u,\ \eta=-v\). Equation (2) becomes
\[
\left[
L_0-4\varepsilon\partial_u\partial_v
-\varepsilon-u^2-uv-v^2
\right]p=1.
\tag{4}
\]
This substitution is used only for analytic coefficients; it is not an assertion about positivity on the physical real slice.

Assign weights
\(\deg u=\deg v=1\), \(\deg\varepsilon=2\), and write
\[
p=\sum_{n\geq0}Q_n,\qquad \deg Q_n=2n.
\]
Then
\[
Q_0=\frac1{12},\qquad
(L_0-4\varepsilon\partial_u\partial_v)Q_n
=(\varepsilon+u^2+uv+v^2)Q_{n-1}.
\tag{5}
\]
At each fixed weight, \(L_0^{-1}4\varepsilon\partial_u\partial_v\) is nilpotent: it lowers the \(u,v\) degree by two. Its inverse is a finite Neumann series with nonnegative coefficients. Multiplication on the right of (5) has nonnegative coefficients as well. Therefore every coefficient of every \(Q_n\) is nonnegative.

Define the core coefficients by
\[
p_1(0,\varepsilon)=F(\varepsilon)
=\sum_{n\geq0}c_n\varepsilon^n.
\]
The path that chooses only the multiplier \(\varepsilon\) and no normal differentiation in (5) yields
\[
\boxed{\qquad c_n\geq12^{-n-1}.\qquad}
\tag{6}
\]
There is no cancellation of this contribution.

The exact recurrence and its first coefficients are preserved in [tangential-series.py](tangential-series.py):
\[
c_0=\frac1{12},\quad c_1=\frac1{128},\quad
c_2=\frac{197}{253440},\quad
c_3=\frac{64013}{802897920}.
\]
These values are exact rational calculations. No numerical spectral claim is needed below.

The same weighted-degree argument proves formal uniqueness: the lowest nonzero weighted part of a homogeneous joint germ would be annihilated by the invertible finite operator on the left of (5). Odd-weight parts vanish as well. For general analytic tangential forcing, this argument works with analytic functions of \(y\) as the coefficients of the weighted normal expansion.

## Positive but finite radius for one mode

There is also a uniform positive convergence radius. On power series in \(u,v,\varepsilon\), use
\[
\|h\|_{r,E}
=\sum_{a,b,n\geq0}|h_{abn}|\,r^{a+b}E^n.
\]
The inequality
\[
\frac{\lambda_{ab}}4-(a+1)(b+1)
=(a-b)^2+a+b+2>0
\]
gives
\[
\left\|L_0^{-1}4\varepsilon\partial_u\partial_v\right\|
\leq\frac E{r^2}.
\]
Since \(\lambda_{ab}\geq12\), multiplication by
\(\varepsilon+u^2+uv+v^2\), followed by \(L_0^{-1}\), has norm at most
\[
\frac{E+3r^2}{12}.
\]
Thus the fixed-point form of (4) is a contraction whenever
\[
\frac E{r^2}+\frac{E+3r^2}{12}<1.
\tag{7}
\]
For example \(r=1,\ E=1/2\) makes the left side \(19/24\). This proves convergence of the formal joint germ on a fixed polydisk.

Let \(R\) be the radius of the scalar core series \(F\). The preceding estimate and (6) imply
\[
\boxed{\qquad \frac12\leq R\leq12.\qquad}
\tag{8}
\]
The upper bound follows because the terms of the series at \(\varepsilon=12\) do not tend to zero. It does not assert a pole or identify the first singularity.

By (3), the single-mode core response is
\[
p_k(0,\varepsilon)=F(k^2\varepsilon),
\]
so its parameter radius is exactly
\[
\boxed{\qquad R_k=\frac R{k^2}.\qquad}
\tag{9}
\]
The zero tangential mode is different: its constant response is \(1/12\).

## An analytic forcing with zero common parameter radius

Choose \(a>0\) and the real periodic analytic function
\[
g(y_1)=\sum_{k\geq1}e^{-ak}\cos(k y_1).
\tag{10}
\]
It has zero average and is holomorphic for \(|\operatorname{Im}y_1|<a\). Consider the full linear equation
\[
\mathcal L_\varepsilon P=g(y_1).
\tag{11}
\]

If a jointly analytic germ existed near \(x=0,y=0,\varepsilon=0\), its weighted normal expansion would be the unique formal expansion already described. At normal core \(x=0\), its coefficient of \(\varepsilon^n\), evaluated at \(y_1=0\), is necessarily
\[
A_n=c_n\sum_{k\geq1}e^{-ak}k^{2n}.
\tag{12}
\]
Termwise differentiation is legitimate at each fixed order because the source is analytic. Equivalently, the core coefficient is \(c_n(-\partial_{y_1}^2)^ng(0)\).

Taking only \(k=n\) in (12), equation (6) gives
\[
A_n\geq12^{-n-1}e^{-an}n^{2n}.
\]
Hence \(A_n^{1/n}\to\infty\), contradicting any positive radius of analyticity in \(\varepsilon\). This proves:

**Proposition.** There are real-analytic tangential sources for which (11) has no solution jointly real analytic in \(x,y,\varepsilon\) at the limiting core, even locally.

The phenomenon does not depend on a finite tangential extension radius. For example,
\[
g_{\mathrm{ent}}(y_1)=\sum_{k\geq1}e^{-k^2}\cos(k y_1)
\tag{13}
\]
extends to an entire function of the complex variable \(y_1\), by uniform convergence on compact sets. Its formal core coefficient still has zero parameter radius. More generally, for nonnegative coefficients \(b_k\) with unbounded support and enough decay that all the source derivatives exist,
\[
A_n=c_n\sum_k b_k k^{2n}
\]
satisfies, for each fixed supported \(k\),
\[
\liminf_{n\to\infty}A_n^{1/n}\geq\frac{k^2}{12}.
\]
Unbounded support makes this lower bound arbitrarily large. Positivity of the Fourier coefficients at \(y_1=0\) prevents cancellation, regardless of how rapidly they decay.

No periodicity of the unknown is used in this contradiction. Formal uniqueness with analytic coefficient functions of \(y\) fixes its local germ already. Allowing dependence on \(y_2\) cannot repair (12): the recursion starting from a source independent of \(y_2\) produces no such dependence.

## Scope for the scalar construction

The two-normal-variable theorem remains valid in its stated setting. What fails is an automatic extension of its joint parameter analyticity to general tangential source dependence. A finite tangential Fourier band has a positive common linear radius, but that radius degenerates as its largest frequency increases.

This calculation does not establish nonexistence for a fixed \(\varepsilon>0\), for a discrete sequence \(\varepsilon_j\downarrow0\), or for a family whose dependence on \(\varepsilon\) is smooth but nonanalytic. It also does not exclude nonlinear families at individual nonzero source amplitudes. It does rule out a general nonlinear solution map jointly analytic in the source amplitude and core parameter at the source-free tube: differentiating such a map in amplitude would produce the forbidden linear solution.

Curved backgrounds and tangential dependence therefore need a parameter framework beyond the unchanged two-variable analytic contraction. The original research problem requires smooth metrics at each coupling, not an analytic extension through the singular limit, so this obstruction is a limitation of that method rather than a counterexample or a global rigidity theorem.
