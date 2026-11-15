# Normal plane-wave control for the normalized low-frequency inverse

Date: 2026-11-15. A cutoff in the combined normal and tangential frequency permits a low-frequency inverse with a fixed parabolic derivative loss. In the estimate below, normal oscillation causes only a fixed polynomial factor; exponential growth depends on the tangential frequency alone. This extends the low-frequency construction to normal-smooth Fourier sources without imposing normal analyticity on the whole source.

This is a new exploration derivation awaiting separate review. It establishes the low-frequency estimate, not a tame theorem for the complementary real inverse or for a perturbed nonlinear principal operator.

## Uniform plane-wave family

Let \(\beta\in\mathbb R^2\), \(|\beta|\le1\), and \(0\le\nu\le1\). Write \(X=(\rho\cos\theta,\rho\sin\theta)\). Consider the normalized analytic germ solving
\[
\begin{aligned}
(\lambda+\rho^2)p_{\rho\rho}
+(\lambda/\rho+9\rho)p_\rho
+(\lambda/\rho^2-3)p_{\theta\theta}
+\left[12-\nu\lambda+\nu\rho^2(1-2\cos2\theta)\right]p
=e^{i\beta\cdot X}.
\end{aligned}
\tag{1}
\]
Choose \(b>0\) inside the fixed complex normal neighborhood of the analytic contraction and choose \(0<\lambda_1<b^2\) sufficiently small. The same contraction as in [tangential-linear.md](tangential-linear.md) applies uniformly for the compact sets \(|\beta|\le1\), \(0\le\nu\le1\): the potential is multiplied by \(\nu\), and the analytic plane-wave source has a uniform norm on that fixed neighborhood. All Cauchy data and their spatial and \(\lambda\) derivatives at \(\rho=b\) are therefore uniformly bounded.

**Lemma.** There is one constant \(C\), independent of derivative order, such that the normalized family continues over every finite real normal ball and satisfies
\[
\boxed{\quad
\sup_{|X|\le T,\ 0\le\lambda\le\lambda_1}
|\partial_X^\alpha\partial_\lambda^np(X,\lambda;\beta,\nu)|
\le C_{\alpha,n}(1+T)^2e^{C\sqrt\nu T}.
\quad}
\tag{2}
\]
The constants are uniform in \(\beta,\nu\) in the stated compact sets. In particular, the polynomial degree two does not increase with \(|\alpha|\) or \(n\).

## Weighted angular equation

Put
\[
Q=\rho^2+\lambda,\qquad
B=\frac1\rho+\frac{8\rho}{Q},\qquad
c^2=\frac4Q-\frac1{\rho^2},
\]
\[
V=-1+\frac{4\rho^2\sin^2\theta}{Q}.
\]
For \(\rho\ge b\), equation (1) is
\[
p_{\rho\rho}+Bp_\rho-c^2p_{\theta\theta}
+\left(\frac{12}{Q}+\nu V\right)p
=Q^{-1}e^{i\beta\cdot X}.
\tag{3}
\]
Here \(B>0\), \(c^2>0\), and \(\partial_\rho c^2<0\), uniformly over the parameter interval.

Define
\[
W_{j,n}=\rho^{-j}\partial_\theta^j\partial_\lambda^np,
\qquad
m_j^2=\frac{j^2}{\rho^2}+\frac{8j+12}{Q}+\nu,
\tag{4}
\]
and
\[
\mathscr P_j
=\partial_\rho^2+\left(B+\frac{2j}{\rho}\right)\partial_\rho
-c^2\partial_\theta^2+m_j^2+\nu(V-1).
\tag{5}
\]
For \(n=0\), direct differentiation gives the exact triangular equation
\[
\mathscr P_jW_{j,0}
=\rho^{-j}Q^{-1}\partial_\theta^j e^{i\beta\cdot X}
-\nu\sum_{\ell=1}^j\binom j\ell\rho^{-\ell}
(\partial_\theta^\ell V)W_{j-\ell,0}.
\tag{6}
\]
The factor \(\rho^{-\ell}\) in the commutator is essential. It offsets the growth of angular derivatives of a normal plane wave.

For general \(n\), differentiate (6) \(n\) times in \(\lambda\). Apart from the same-parameter angular sum
\[
-\nu\sum_{\ell=1}^j\binom j\ell\rho^{-\ell}
(\partial_\theta^\ell V)W_{j-\ell,n},
\]
the additional terms have strictly smaller parameter order. They are
\[
-\sum_{h=1}^n\binom nh
(\partial_\lambda^h\mathscr P_j)W_{j,n-h}
\tag{7}
\]
and the terms obtained by putting at least one \(\lambda\) derivative on \(\partial_\theta^\ell V\) in the angular sum. The differentiated source is
\[
(-1)^nn!\rho^{-j}Q^{-n-1}\partial_\theta^je^{i\beta\cdot X}.
\tag{8}
\]

## Energy with fixed polynomial degree

For \(\mathscr P_jw=G\), use
\[
E_j[w]^2
=\|w_\rho\|_2^2+c^2\|w_\theta\|_2^2+m_j^2\|w\|_2^2,
\tag{9}
\]
where all norms are on the angular circle. The damping coefficient \(B+2j/\rho\) is positive. Both \(\partial_\rho c^2\) and \(\partial_\rho m_j^2\) are negative. Finally,
\[
|V-1|\le2,\qquad m_j^2\ge\nu.
\]
The standard energy identity therefore gives
\[
\frac d{d\rho}E_j[w]
\le C\sqrt\nu\,E_j[w]+\|G\|_2,
\tag{10}
\]
with one \(C\) for every \(j\). For \(\nu=0\), the potential contribution vanishes, so the first term on the right can be omitted.

Uniformly in the compact parameter set,
\[
m_j\ge\frac c\rho,
\qquad c(\rho,\lambda)\ge\frac c\rho.
\tag{11}
\]
Thus an energy bound \(E_j[w]\le A\) controls both \(\|w\|_2\) and \(\|w_\theta\|_2\) by \(C\rho A\).

Write \(E_{j,n}=E_j[W_{j,n}]\). The claim proved by induction is
\[
E_{j,n}(\rho)
\le C_{j,n}(1+\rho)e^{C\sqrt\nu\rho}.
\tag{12}
\]
Induct first on \(n\), with all angular orders available at each lower parameter order, and then on \(j\) at the current parameter order.

The plane-wave source in (8) is \(O_{j,n}(\rho^{-2n-2})\) in \(L^2\), since \(\rho^{-j}\partial_\theta^je^{i\beta\cdot X}\) is bounded for \(\rho\ge b\). For the same-parameter angular commutator, use \(m_{j-\ell}\ge\sqrt\nu\) when \(\nu>0\):
\[
\nu\rho^{-\ell}\|W_{j-\ell,n}\|_2
\le\sqrt\nu\rho^{-\ell}E_{j-\ell,n}
\le C_{j,n}e^{C\sqrt\nu\rho}.
\tag{13}
\]
For \(\nu=0\), this commutator is zero.

For parameter commutators, the coefficient bounds for \(h\ge1\) are
\[
\partial_\lambda^hB=O_h(\rho^{-2h-1}),\qquad
\partial_\lambda^hc^2=O_h(\rho^{-2h-2}),
\]
\[
\partial_\lambda^hm_j^2=O_{j,h}(\rho^{-2h-2}),\qquad
\partial_\lambda^hV=O_h(\rho^{-2h}).
\tag{14}
\]
The apparently largest term is the second angular derivative in (7). The identity
\[
\partial_\theta^2W_{j,n-h}=\rho^2W_{j+2,n-h}
\]
and the lower-parameter estimates give
\[
\|\partial_\theta^2W_{j,n-h}\|_2
\le C_{j,n}\rho^4e^{C\sqrt\nu\rho}.
\]
Multiplication by \(\partial_\lambda^hc^2\) leaves at most
\(C\rho^{2-2h}e^{C\sqrt\nu\rho}\), which is bounded by a constant times the same exponential for \(h\ge1\). The other parameter commutators are no larger. Mixed angular and parameter commutators contain an additional negative power of \(\rho\).

Consequently all forcing in the current equation is bounded by \(C_{j,n}e^{C\sqrt\nu\rho}\). Variation of constants in (10) adds at most the single factor \(1+\rho\). This proves (12), without increasing its polynomial degree as the derivative order increases.

## Cartesian derivative recovery

From (11)–(12),
\[
\|W_{j,n}\|_{H^1(S^1)}
\le C_{j,n}(1+\rho)^2e^{C\sqrt\nu\rho}.
\tag{15}
\]
For the radial velocity, use
\[
\partial_\theta\partial_\rho W_{j,n}
=W_{j+1,n}+\rho\partial_\rho W_{j+1,n}.
\]
Together with the velocity part of the energy, this gives the same \(H^1\) bound for \(\partial_\rho W_{j,n}\).

Rewrite the equation for the second radial derivative using
\[
c^2\partial_\theta^2W_{j,n}
=(\rho^2c^2)W_{j+2,n}.
\]
Every resulting coefficient and all its radial derivatives are bounded on \(\rho\ge b\), with constants depending on the chosen derivative orders. The weighted plane-wave forcing and its radial derivatives have \(H^1\) norm at most a fixed multiple of \(1+\rho\), before division by \(Q\), so they are harmless in this estimate. Induction in radial derivative order therefore preserves (15) for every \(\partial_\rho^\ell W_{j,n}\).

The Cartesian differentiation formulas express \(\partial_X^\alpha\partial_\lambda^np\) as a finite sum of these weighted angular and radial derivatives multiplied by bounded trigonometric functions and nonpositive powers of \(\rho\). One-dimensional Sobolev embedding on the angular circle then proves (2) on \(\rho\ge b\). The original analytic germ supplies the same bound on \(\rho\le b\).

On each finite exterior annulus the equation is strictly hyperbolic in radial time. The energy estimates imply smooth continuation and parameter dependence; no finite-radius breakdown occurs. This is the same radial Cauchy construction used in [tangential-low-frequency.md](tangential-low-frequency.md), now with weighted angular derivatives and a mass adapted to \(\nu\).

## Combined-frequency consequence

For a physical Fourier source \(e^{i\eta\cdot x+i\xi\cdot y}\), take
\[
K=(1+|\eta|^2+|\xi|^2)^{1/2},\qquad
\beta=\eta/K,\qquad \nu=|\xi|^2/K^2,
\qquad X=Kx,\quad\lambda=K^2\varepsilon.
\]
For \(\xi\ne0\), first rotate the normal coordinate to align its first axis with \(\xi\); this preserves \(|\beta|\) and all constants. The case \(\xi=0\) needs no rotation. The source and equation then have exactly the form (1).

For \(K^2\varepsilon\le\lambda_1\), equation (2) gives
\[
\boxed{\quad
\sup_{|x|\le R}
|\partial_x^\alpha\partial_\varepsilon^np_{\eta,\xi}(x,\varepsilon)|
\le C_{\alpha,n,R}
K^{|\alpha|+2n+2}e^{C|\xi|R}.
\quad}
\tag{16}
\]
The additional polynomial degree is the fixed number two. The normal frequency \(|\eta|\) does not enter the exponential.

If \(\chi(K^2\varepsilon)\) is a smooth cutoff supported inside this interval and equal to one near zero, parameter differentiation of the cutoff preserves exactly the exponent \(|\alpha|+2n+2\) in (16). Tangential derivatives add their usual powers of \(|\xi|\le K\). Thus this low-frequency operator has a fixed loss two in a Fourier Wiener scale that counts a parameter derivative as two spatial derivatives. A smaller tangential analytic strip absorbs \(e^{C|\xi|R}\); normal Fourier decay need only be smooth, not exponential.

This does not by itself establish the corresponding estimate for the high-frequency real inverse. Nor does it give a right inverse for arbitrary principal-coefficient perturbations. Those are separate requirements for a nonlinear tame construction.
