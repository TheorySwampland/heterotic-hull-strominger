# A periodic analytic reciprocal limit

The finite complex extension radius left open in [analytic scalar](analytic-scalar.md) is a real escape from the entire-periodic obstruction. There exists a nonnegative real-analytic periodic reciprocal \(w\), with one quadratic zero, for which

\[
N(w)=4\sigma w^3
\]

holds with a nonzero real-analytic source \(\sigma\) of integral zero. Its inverse is an exact positive singular solution on the punctured real torus. The construction uses holomorphic interpolation on a thin Stein neighborhood, not an entire periodic formula.

A parameter-dependent version also gives smooth positive \(v_\varepsilon\) with logarithmically divergent mean, strictly positive closed coefficient, and sources \(\sigma_\varepsilon\to\sigma\) holomorphic and uniformly bounded on a common complex neighborhood. These sources may vary with \(\varepsilon\). For the fixed analytic limit source the residual is exponentially small in the mean, but exact fixed-source solvability is not established. No allowed geometric K3 source is constructed. The derivations await separate review.

## Scalar model

Work on the square real torus

\[
T=(\mathbb R/2\pi\mathbb Z)^2
\]

with coordinates \(x,y\). It represents functions depending on two real coordinates of the flat Kähler surface used in the earlier scalar model. Put

\[
N(w)=w(\det D^2w-\Delta w)+2|\nabla w|^2
-\nabla w^T\operatorname{cof}(D^2w)\nabla w.
\tag{1}
\]

Where \(w>0\), \(v=1/w\) satisfies

\[
\Delta v+\det D^2\log v
=\frac{N(w)}{w^3}=4\sigma.
\tag{2}
\]

The divergence form is

\[
4\sigma=\operatorname{div}
\left[
\operatorname{cof}\left(I-\frac12D^2w\right)\nabla(1/w)
\right].
\tag{3}
\]

The local residue calculation in [analytic scalar](analytic-scalar.md) implies the following sufficient condition: if, near the zero,

\[
s=x^2+y^2,\qquad
w=s\exp(s^N G),\qquad N\geq2,
\tag{4}
\]

with \(G\) real analytic, then \(N(w)/(4w^3)\) extends real analytically across the zero. The construction below realizes (4) on a compact torus without forcing the complexification of \(w\) to be entire.

## Thin Stein neighborhood

Use independent complex coordinates \(X,Y\) and the complexification

\[
U_\delta=
\{(X,Y)\in\mathbb C^2:|\operatorname{Im}X|<\delta,\
|\operatorname{Im}Y|<\delta\}/(2\pi\mathbb Z)^2.
\tag{5}
\]

Under \(Z_1=e^{iX}\), \(Z_2=e^{iY}\), this is a product of two annuli. It is Stein. The antiholomorphic involution

\[
\tau(X,Y)=(\bar X,\bar Y)
\]

has fixed set \(T\).

Start with the theta norm from [analytic scalar](analytic-scalar.md), normalized to have quadratic term \(x^2+y^2\):

\[
\Theta(\zeta)=
\sum_{n\in\mathbb Z}(-1)^n
e^{-\pi(n+1/2)^2}e^{i(n+1/2)\zeta},
\]

\[
W_0(x,y)=
\frac{e^{-y^2/(2\pi)}}{|\Theta'(0)|^2}
|\Theta(x+iy)|^2.
\tag{6}
\]

This is a constant multiple of the usual \(\theta_1\) norm for the square elliptic lattice. Its quasi-periods and zero lattice follow from the theta identities in [NIST DLMF, §20.2](https://dlmf.nist.gov/20.2). They can also be read directly from the series: shifting by \(2\pi\) changes its sign, and shifting by \(2\pi i\) multiplies it by \(-e^{\pi-i\zeta}\). The argument principle applied to these quasi-periods counts one zero with multiplicity per fundamental cell; the zero at the origin is therefore simple.

Consequently \(W_0\) is nonnegative and periodic, with its only real zero at the origin. Its entire complexification is

\[
W_0(X,Y)=
\frac{e^{-Y^2/(2\pi)}}{|\Theta'(0)|^2}
\Theta(X+iY)\Theta^*(X-iY),
\qquad
\Theta^*(\eta)=\overline{\Theta(\bar\eta)}.
\tag{7}
\]

The complex zero divisor consists of the lines

\[
X+iY\in2\pi(\mathbb Z+i\mathbb Z)
\quad\text{or}\quad
X-iY\in2\pi(\mathbb Z+i\mathbb Z).
\tag{8}
\]

Choose \(\delta>0\) sufficiently small. In a real fundamental cell, a zero in \(U_\delta\) must have both real coordinates within \(O(\delta)\) of the origin modulo \(2\pi\). For example, writing \(X=x+i\xi\), \(Y=y+i\upsilon\), the first condition in (8) reads \(x-\upsilon=2\pi m\), \(y+\xi=2\pi n\). Since \(|\xi|,|\upsilon|<\delta\), its entire intersection with \(U_\delta\) lies in a single coordinate chart \(V\) around the origin. The same holds for the other branch.

Thus the divisor

\[
D=\{W_0=0\}\subset U_\delta
\]

is closed analytic relative to \(U_\delta\), even though its two branches reach the boundary of the tube. In \(V\) it is the reduced normal-crossing divisor \(s=X^2+Y^2=0\), and

\[
W_0=s\,a_0,\qquad a_0(0)=1.
\tag{9}
\]

After shrinking the chart and tube if necessary, \(a_0\) is a nonvanishing holomorphic unit on a neighborhood of all of \(D\). It has a holomorphic logarithm there, chosen real on the real slice. The globally principal ideal sheaf of \(D\) is \(\mathcal I_D=(W_0)\).

## Interpolation along the divisor

Fix an integer \(N\geq2\). Prescribe the section

\[
-\log a_0\pmod{\mathcal I_D^N}
\]

of \(\mathcal O_{U_\delta}/\mathcal I_D^N\). This is a global section of the quotient sheaf: its representative is defined on a neighborhood of the whole divisor, while the quotient sheaf is zero off that divisor.

The exact sequence

\[
0\longrightarrow\mathcal I_D^N
\longrightarrow\mathcal O_{U_\delta}
\longrightarrow\mathcal O_{U_\delta}/\mathcal I_D^N
\longrightarrow0
\]

and Cartan's theorem B give surjectivity on global sections. Here the ideal is principal, hence coherent; the normal crossing causes no exception. The quotient-section argument is given explicitly in [Serre, Cartan seminar 1951–52, exposé 20, §I.1](https://www.numdam.org/article/SHC_1951-1952__4__A20_0.pdf). Only that standard extension theorem is imported.

There is therefore a holomorphic \(F_0\) on \(U_\delta\) with

\[
F_0+\log a_0\in\mathcal I_D^N
\quad\text{near }D.
\]

Replace it by

\[
F=\frac12\bigl(F_0+\overline{F_0\circ\tau}\bigr).
\tag{10}
\]

Both summands are holomorphic. The ideal and prescribed section are invariant under this real involution, so (10) preserves the interpolation while making \(F\) real on \(T\).

Set

\[
\boxed{\quad w=W_0e^F\big|_T.\quad}
\tag{11}
\]

The factor \(e^F\) is strictly positive on the real torus. Hence \(w\) is real analytic, nonnegative, and vanishes exactly at the origin. Near that point the interpolation gives

\[
F=-\log a_0+s^N G,
\qquad
w=s\exp(s^N G)=s+s^{N+1}H
\tag{12}
\]

for real-analytic \(G,H\). This proves the required local form (4). The extension theorem supplies a function on the finite tube \(U_\delta\); it does not supply an entire function. The entire-periodic obstruction shows that an extension to the whole complexified plane would be impossible for the resulting \(w\).

## Analytic source and zero flux

Define \(\sigma=N(w)/(4w^3)\) away from the origin. To check analytic removability, put

\[
\zeta=X+iY,\qquad \eta=X-iY,\qquad s=\zeta\eta,\qquad
b=s/w=e^{-s^N G},\qquad h=\log b=-s^N G.
\]

The residue numerator from [analytic scalar](analytic-scalar.md) is

\[
\mathcal P=
b-1-\zeta b_\zeta-\eta b_\eta+\zeta\eta b_{\zeta\eta}
-\zeta^2h_{\zeta\zeta}-\eta^2h_{\eta\eta}.
\]

Every term is divisible by \(s^N\). Since \(N\geq2\), \(\mathcal P/(\zeta^2\eta^2)\) is holomorphic. The remaining source terms \(h_{\zeta\eta}^2-h_{\zeta\zeta}h_{\eta\eta}\) are holomorphic too. Thus \(\sigma\) extends real analytically over the zero and obeys

\[
\sigma=s^{N-2}c(x,y)
\tag{13}
\]

for an analytic \(c\) near the origin. Equation \(N(w)=4\sigma w^3\) holds on all of \(T\).

The integral compatibility condition is also exact. From (12),

\[
B:=I-\frac12D^2w=O(r^{2N}),\qquad
\nabla(1/w)=O(r^{-3}).
\]

In two dimensions the cofactor is linear, so the flux in (3) is \(O(r^{2N-3})\). Its integral over a circle of radius \(r\) is \(O(r^{2N-2})\to0\). Integrating (3) over the punctured torus and taking the limit gives

\[
\boxed{\quad \int_T\sigma\,dx\,dy=0.\quad}
\tag{14}
\]

The source cannot vanish identically. If it did, \(v=1/w\) would solve the source-free scalar equation on the connected punctured torus. It tends to \(+\infty\) at the puncture and therefore achieves a finite positive global minimum elsewhere. The local minimum principle used in [the source-free product argument](k3-product.md) makes its minimum set open and closed in the punctured torus. It would be constant, contradicting its blow-up.

We have therefore constructed a nonzero analytic source with the required integral compatibility and an exact singular reciprocal solution. The inverse \(1/w\sim r^{-2}\) has logarithmically divergent mass. This is not a smooth solution at the puncture, and no approximation by exact solutions for this same \(\sigma\) has been established.

## Joint deformation of the divisor

There is a stronger regularization than simply adding \(\varepsilon\) to a fixed \(w\). It preserves analytic cancellation along the moving complex zero divisor and therefore gives a common analytic radius for the sources.

Let \(E=\{|\varepsilon|<\varepsilon_0\}\) be a small complex parameter disk and put

\[
q=s+\varepsilon.
\]

For sufficiently small \(\delta,\varepsilon_0\), the equation \(q=0\) in \(U_\delta\times E\) stays inside the same coordinate chart. Indeed its real part implies \(x^2+y^2\leq2\delta^2+|\varepsilon|\). Choose \(r\) with \(\sqrt{2\delta^2+\varepsilon_0}<r<\pi/4\), and in the coordinate lift around the origin put

\[
V_{\rm small}=\{x^2+y^2<r^2\}\cap U_\delta,\qquad
V_1=\{x^2+y^2<4r^2\}\cap U_\delta,\qquad
V_2=U_\delta\setminus\overline{V_{\rm small}}^{\,U_\delta}.
\]

All moving zeros lie in \(V_{\rm small}\), and \(V_1,V_2\) cover the tube. Their overlap has \(|s|\geq\operatorname{Re}s\geq r^2-2\delta^2>0\). The relative closure of \(V_{\rm small}\) need not be compact inside the tube: the divisor still reaches its boundary.

On that overlap,

\[
\log(1+\varepsilon/s)=\varepsilon K
\]

for a jointly holomorphic \(K\), including at \(\varepsilon=0\). The additive Cousin problem on the Stein product \(U_\delta\times E\) gives
\(K=C_1-C_2\), with \(C_i\) holomorphic on the corresponding chart times \(E\). Averaging with the involution \((X,Y,\varepsilon)\mapsto(\bar X,\bar Y,\bar\varepsilon)\) makes both \(C_i\) real on the real slice and preserves the difference. Define

\[
\mathcal W_\varepsilon=
\begin{cases}
q\,a_0e^{-\varepsilon C_1}&\text{on }V_1,\\
W_0e^{-\varepsilon C_2}&\text{on }V_2.
\end{cases}
\tag{15}
\]

The two expressions agree because their ratio is
\((1+\varepsilon/s)e^{-\varepsilon(C_1-C_2)}=1\).
They define one jointly holomorphic periodic function with
\(\mathcal W_0=W_0\). For real \(\varepsilon>0\), both expressions are positive on the real torus. Near its moving divisor the holomorphic unit has the explicit logarithm

\[
\log a_0-\varepsilon C_1.
\]

Apply the same quotient-sheaf extension argument on \(U_\delta\times E\), now for the principal ideal of \(\mathcal W_\varepsilon\). For a small fixed \(c>0\), prescribe

\[
F_\varepsilon=
-\log a_0+\varepsilon C_1+\log(1-cq^2)
\pmod{(\mathcal W_\varepsilon)^3}.
\tag{16}
\]

Symmetrize as before. This gives a jointly holomorphic function \(F_\varepsilon\), real on the real slice. The resulting positive reciprocal
\(\mathcal W_\varepsilon e^{F_\varepsilon}\) has the local form

\[
w_\varepsilon=q(1-cq^2)e^{q^3G_\varepsilon}
=q-cq^3+O(q^4),
\tag{17}
\]

where \(G_\varepsilon\) is jointly holomorphic. The next paragraph arranges its closed coefficient globally. It adds only a multiple of \((\mathcal W_\varepsilon)^3\) to \(F_\varepsilon\), so (17) persists.

## Positive closed coefficient

Let \(u\) be the smooth periodic reference from [compact approximate concentration](scalar-global-bound.md): it is nonnegative, vanishes only at the origin, equals \(s\) near the origin, and satisfies \(D^2u\leq2I\). Choose \(c>0\) so small that \(1-3cu^2>0\) everywhere, and set

\[
w_{\rm ref}=u-cu^3.
\]

Composition with the increasing concave function \(t-ct^3\) gives

\[
D^2w_{\rm ref}
\leq2(1-3cu^2)I,\qquad
I-\frac12D^2w_{\rm ref}\geq3cu^2I.
\tag{18}
\]

This reference is positive away from the origin, has local form \(s-cs^3\), and has a strict coefficient margin everywhere else.

At \(\varepsilon=0\), the prescribed jet in (16) ensures that

\[
Q=
\frac{\log(w_{\rm ref}/W_0)-F_0}{W_0^3}
\tag{19}
\]

extends smoothly across the origin. Near that point, the numerator is divisible by \(s^3\), while \(W_0^3=s^3a_0^3\). Away from the origin the denominator is nonzero.

Choose a real trigonometric polynomial \(P\) arbitrarily close to \(Q\) in \(C^2(T)\), and replace the whole joint extension by

\[
F_\varepsilon\longmapsto
F_\varepsilon+(\mathcal W_\varepsilon)^3P.
\tag{20}
\]

This is still jointly holomorphic and real on the real slice, and it preserves (16). At zero parameter its reciprocal is

\[
w_0=w_{\rm ref}\exp\bigl(W_0^3(P-Q)\bigr).
\]

There is a constant \(C\), independent of sufficiently accurate approximations \(P\), such that

\[
\bigl|D^2(w_0-w_{\rm ref})\bigr|
\leq C\|P-Q\|_{C^2}\,u^2.
\tag{21}
\]

Near the origin this follows from \(w_{\rm ref}=O(r^2)\), \(W_0^3=O(r^6)\), and two differentiations; the left side is \(O(\|P-Q\|_{C^2}r^6)\). On the compact complement it is an ordinary \(C^2\) estimate and \(u^2\) has a positive lower bound. Choosing the approximation sufficiently close in (21) and using (18) gives

\[
B_0:=I-\frac12D^2w_0\geq c u^2I.
\tag{22}
\]

For positive parameter, the local formula (17), with \(p=\nabla q=2(x,y)\), gives

\[
I-\frac12D^2w_\varepsilon
=3c(q^2I+q\,p\otimes p)+O(q^3).
\tag{23}
\]

The remainder is uniform for small parameters, since all its coefficients are jointly analytic and \(|p|^2=4s\leq4q\) on the real slice. Thus (23) is positive definite near the origin for every sufficiently small \(\varepsilon>0\). Away from the origin, positivity follows from (22) and continuity. Consequently

\[
\boxed{\quad B_\varepsilon=I-\frac12D^2w_\varepsilon>0
\quad\text{on }T,\quad 0<\varepsilon\ll1.\quad}
\tag{24}
\]

In the Kähler-surface formulation this is positivity of the closed form \(\kappa-2Dw_\varepsilon\). Its class stays \([\kappa]\). There is no uniform positive lower bound as \(\varepsilon\to0\); at the concentrating point the smallest eigenvalue is of order \(\varepsilon^2\).

## A common analytic source radius

Set \(v_\varepsilon=1/w_\varepsilon\) and define its source by (2). The local cancellation is joint in the spatial variables and \(\varepsilon\). Indeed, (17) can be written

\[
w_\varepsilon=q\,e^{q^2H_\varepsilon},\qquad
v_\varepsilon=q^{-1}+qA_\varepsilon,\qquad
\log v_\varepsilon=-\log q+q^2Z_\varepsilon,
\tag{25}
\]

with holomorphic \(H_\varepsilon,A_\varepsilon,Z_\varepsilon\). The pure profile \(q^{-1}\) solves the source-free equation exactly. All new terms are holomorphic except potentially the Hessian-determinant cross term. The real differential expressions are complexified algebraically here, so \(p\cdot p=p_1^2+p_2^2\). Since \(D^2q=2I\), a direct contraction gives

\[
\begin{aligned}
\operatorname{cof}D^2(-\log q):D^2(q^2Z)
={}&-16Z-8p\cdot\nabla Z-2q\Delta Z\\
&+(p\cdot p)\Delta Z-p^T(D^2Z)p,
\end{aligned}
\tag{26}
\]

which is holomorphic even on \(q=0\). The remaining terms \(\Delta(qA)\) and \(\det D^2(q^2Z)\) are holomorphic too. Thus

\[
\Sigma(X,Y,\varepsilon):=
\frac{N(w_\varepsilon)}{4w_\varepsilon^3}
\tag{27}
\]

extends jointly holomorphically across the whole moving divisor. Outside the chart its denominator is nonzero. It is therefore holomorphic on one common product neighborhood, after shrinking the tube and parameter disk if needed.

Let \(\sigma_\varepsilon=\Sigma|_{T\times\{\varepsilon\}}\). All sources are real analytic. For every positive parameter, periodicity and (3) give \(\int_T\sigma_\varepsilon=0\). Their common analytic limit \(\sigma_0\) has the same zero integral. Its value at the puncture is \(\sigma_0(0)=-3c\), as follows from the coefficient \(w_0=s-cs^3+O(s^4)\), so it is nonzero.

Choose any smaller tube \(U_{\delta'}\Subset U_\delta\) and a smaller parameter disk. Holomorphy and compactness give

\[
\boxed{\quad
\sup_{U_{\delta'}}|\Sigma(\cdot,\varepsilon)-\Sigma(\cdot,0)|
\leq C|\varepsilon|.
\quad}
\tag{28}
\]

The sources therefore have a common analytic extension radius and uniformly bounded analytic norm. Cauchy estimates also give
\(\|\sigma_\varepsilon-\sigma_0\|_{C^k(T)}\leq C_k\varepsilon\)
for every fixed \(k\), in one and the same family.

## Concentration and the fixed-source residual

For positive parameter, \(v_\varepsilon\) is an exact smooth positive solution with source \(\sigma_\varepsilon\). Formula (25) gives

\[
M_\varepsilon:=\langle v_\varepsilon\rangle
=\frac1{4\pi}\log(1/\varepsilon)+O(1).
\tag{29}
\]

The minima of \(v_\varepsilon\) stay bounded above and below by positive constants, because \(w_\varepsilon\to w_0\) uniformly and \(w_0\) has a positive maximum. Thus inverse mass diverges despite the common analytic source bounds, exact integral compatibility, and positivity (24) of the closed coefficient.

For the one fixed analytic limit source \(\sigma_0\), the same functions satisfy only the approximate equation

\[
\Delta v_\varepsilon+\det D^2\log v_\varepsilon-4\sigma_0
=4(\sigma_\varepsilon-\sigma_0).
\]

Equations (28)–(29) make this residual \(O(e^{-4\pi M_\varepsilon})\), in the common analytic norm and every fixed smooth norm. This strengthens the earlier nonanalytic-limit construction: even a fixed analytic source can have exponentially accurate compact remote approximate solutions. It still supplies no inverse estimate or exact correction to that source.

## Scope

The later [radial matching construction](radial-matching.md) gives an exact compact branch for one fixed smooth nonanalytic source. It does not make the analytic source in this note fixed or geometrically realizable.

The finite-radius analytic reciprocal mechanism is now realized, not merely unexcluded. Its smooth regularization preserves a common analytic source radius, zero total source, bounded positive minimum, and a positive closed coefficient. Consequently those uniform conditions alone cannot yield a mean bound across sources.

Two essential gaps remain for the research proposition. First, the exact source in this global smooth family is \(\sigma_\varepsilon\). The subsequent [fixed-source deformation](fixed-source-deformation.md) converges locally for arbitrary analytic sources, but its global periodic range problem is unresolved. Exponentially small residual for \(\sigma_0\) is not exact solvability, and the singular inverse \(1/w_0\) is not an admissible metric. Second, the source is freely constructed on a flat model. The allowed compact torus bundle has zero source, and no realization of \(\sigma_0\) as the curvature difference of one allowed K3 datum has been supplied. Analyticity and integral compatibility alone do not provide that realization.
