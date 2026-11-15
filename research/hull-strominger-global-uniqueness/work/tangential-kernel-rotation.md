# Kernel rotation at a simple sonic surface

Positivity, divergence freedom, and cofactor structure do not imply a relative tangential derivative bound for a matrix with a simple zero eigenvalue, even when the sonic hypersurface is already flat. Explicit real and Hermitian Hessian cofactors demonstrate the failure. Adapted coordinates repair the examples in the unrestricted smooth category. The Hermitian repair mixes normal and tangential variables, however, and does not preserve the class of functions smooth in the normal variables and analytic in the tangential variables.

These are structural obstructions to the previously proposed coordinatewise estimate and its direct transfer to the mixed regularity class. They do not establish nonexistence of a different right inverse. This new derivation awaits independent review.

## Meaning of the relative bound

For a nonnegative matrix \(A\), the assertion

\[
|D A|\le C A
\]

means the two quadratic-form inequalities \(-CA\le DA\le CA\). If \(A\) has a kernel at a boundary point, this implies

\[
(DA)\ker A=0.
\]

Indeed, a positive quadratic form vanishing on a vector annihilates that vector; apply this to \(CA\pm DA\).

The obstruction from a rotating eigenspace can also be read off spectrally. Suppose

\[
A=R\Lambda R^*,\qquad
\Lambda=\operatorname{diag}(s\alpha,\beta),
\qquad \alpha,\beta>0,
\]

where \(s=0\) is the sonic surface and \(D\) is tangent to it. If \(\Omega=R^*DR\), then

\[
R^*(DA)R=D\Lambda+[\Omega,\Lambda].
\]

The off-diagonal term in

\[
\Lambda^{-1/2}R^*(DA)R\Lambda^{-1/2}
\]

is proportional to

\[
\frac{\beta-s\alpha}{\sqrt{s\alpha\beta}}\Omega_{12}.
\]

Unless the mixing component of the connection vanishes at the sonic surface, this grows like \(s^{-1/2}\). A covariant derivative that subtracts the frame rotation removes this matrix term, but realizing that covariant derivative in a scalar PDE requires control of the corresponding differential frame and its commutators.

## Real Hessian cofactor

Let \((s,t)\) be two real normal coordinates. Here \(t\) is tangent to the sonic curve inside the normal plane; it is not one of the separate analytic tangential variables. For a small nonzero real constant \(\delta\), put

\[
a(s)=\frac1{1-\delta s},\qquad
\phi(s,t)=\frac{t^2}{2(1-\delta s)}+\frac{s^3}{6}-\frac{\delta s^4}{12}.
\]

On a neighborhood with \(1-\delta s>0\), its Hessian cofactor is

\[
A=\operatorname{cof}D^2\phi
=\begin{pmatrix}
a&-\delta t a^2\\
-\delta t a^2&\delta^2t^2a^3+s/a
\end{pmatrix}.
\]

Direct calculation gives

\[
\det A=s,\qquad \operatorname{div}A=0.
\]

Thus \(A\ge0\) for \(s\ge0\), is positive definite for \(s>0\), and has a simple rank drop on the already flat sonic curve \(s=0\). At that curve,

\[
A(0,t)=
\begin{pmatrix}1&-\delta t\\-\delta t&\delta^2t^2\end{pmatrix},
\qquad
\ker A(0,t)=\operatorname{span}(\delta t,1).
\]

The kernel rotates with \(t\). In particular,

\[
\partial_tA(0,t)(\delta t,1)=(-\delta,\delta^2t)\ne0,
\]

so no bounded relative tangential derivative estimate holds.

The interior blowup is explicit. At \(t=0\), use \(v=(\sqrt s/a,1)\). Then

\[
v^*Av=\frac{2s}{a},\qquad
|v^*(\partial_tA)v|=2|\delta|a\sqrt s,
\]

and their ratio is \(|\delta|a^2/\sqrt s\).

This example is nevertheless exactly repairable by a change of normal coordinates. Set

\[
S=s,\qquad T=\frac{t}{1-\delta s}.
\]

If \(H(s,t)=h(S,T)\), then

\[
A:D^2H=a(s)\bigl(h_{SS}+s h_{TT}\bigr).
\]

There is no first-order correction: \(A:D^2S=A:D^2T=0\). The transformation involves only the two normal variables and therefore preserves arbitrary smooth dependence on them. Kernel rotation alone is consequently not an obstruction to a real smooth inverse.

## Hermitian Hessian cofactor

Write \(z_j=x_j+iy_j\), set \(s=x_2\), \(\theta=y_2\), and consider the real analytic potential

\[
\Phi(z)=\left|z_1+\frac\delta2z_2^2\right|^2+\frac23s^3.
\]

With the convention \(G_{i\bar j}=\partial_{z_i}\partial_{\bar z_j}\Phi\),

\[
G=
\begin{pmatrix}
1&\delta\bar z_2\\
\delta z_2&\delta^2|z_2|^2+s
\end{pmatrix},
\qquad \det G=s.
\]

The determinant-linearization cofactor, with its indices placed for contraction against \(\partial_{z_i}\partial_{\bar z_j}\), is

\[
C^{i\bar j}=
\begin{pmatrix}
\delta^2|z_2|^2+s&-\delta z_2\\
-\delta\bar z_2&1
\end{pmatrix}.
\]

It is Hermitian, satisfies \(\det C=s\), is nonnegative for \(s\ge0\), and obeys the exact complex divergence identity

\[
\sum_i\partial_{z_i}C^{i\bar j}=0.
\]

Its kernel on \(s=0\) is \(\operatorname{span}(1,\delta\bar z_2)\), which rotates with the analytic tangent variable \(\theta\).

At \(z_2=s>0\),

\[
\partial_\theta C=
\begin{pmatrix}0&-i\delta\\i\delta&0\end{pmatrix}.
\]

For \(v=(1,i\sqrt s)\),

\[
v^*Cv=2s+\delta^2s^2,\qquad
v^*(\partial_\theta C)v=2\delta\sqrt s.
\]

Thus the relative derivative norm again grows like \(|\delta|/\sqrt s\). The perturbation can be arbitrarily small, is an actual complex Hessian cofactor, and has a flat simple sonic surface.

## Exact shear and the mixed regularity class

The Hermitian operator also has an exact diagonalization. Let

\[
w_1=z_1+\frac\delta2z_2^2,\qquad w_2=z_2,
\qquad
L=\partial_{z_2}-\delta z_2\partial_{z_1}.
\]

The holomorphic Jacobian has determinant one, and

\[
\sum_{i,j}C^{i\bar j}\partial_{z_i}\partial_{\bar z_j}
=s\partial_{z_1}\partial_{\bar z_1}+L\bar L
=s\partial_{w_1}\partial_{\bar w_1}
+\partial_{w_2}\partial_{\bar w_2}.
\]

No lower-order correction occurs. This is a valid repair when arbitrary smooth coordinate changes, or fully analytic functions, are allowed.

It is not a repair within the fixed class of functions smooth in \(x\) and analytic in \(y\). The new normal coordinate is

\[
\operatorname{Re}w_1=x_1+\frac\delta2(x_2^2-y_2^2),
\]

which depends on the tangent variable \(y_2\). To see the class failure directly, let \(f\) be the smooth flat nonanalytic function defined by \(f(0)=0\) and \(f(t)=e^{-1/t^2}\) for \(t\ne0\). The function \(f(\operatorname{Re}w_1)\), restricted to \(x_1=x_2=0\), is

\[
\begin{cases}
\exp\bigl(-4/(\delta^2y_2^4)\bigr),&y_2\ne0,\\
0,&y_2=0,
\end{cases}
\]

which is smooth but not analytic in \(y_2\). Thus pullback by the exact shear does not preserve the mixed regularity class for arbitrary smooth normal dependence.

The same issue appears in the adapted differential frame. The new analytic tangent derivative includes

\[
\partial_{Y_2}
=\partial_{y_2}+\delta y_2\partial_{x_1}
-\delta x_2\partial_{y_1}.
\]

Its \(m\)-th power contains \((\delta y_2)^m\partial_{x_1}^m\). Hence controlling all adapted analytic tangent derivatives would require arbitrarily high normal derivatives with analytic-type growth. A finite-order application preserves smoothness, but this frame does not give a bounded change of analytic tangent norms with a fixed finite loss of normal derivatives.

## Normal block and permitted coordinate change

The real normal block of the Hermitian principal symbol, up to the common factor \(1/4\), is

\[
U=\operatorname{Re}C
=\begin{pmatrix}
s+\delta^2(s^2+\theta^2)&-\delta s\\
-\delta s&1
\end{pmatrix},
\qquad
\det U=s+\delta^2\theta^2.
\]

At the full sonic surface \(s=0\), this normal block is strictly positive whenever \(\theta\ne0\). It remains positive in the exterior collar \(-\delta^2\theta^2<s<0\).

For a class-preserving triangular coordinate change

\[
X=\Psi(x),\qquad Y=\Theta(x,y),
\]

the normal block changes by the congruence \(U\mapsto\Psi_xU\Psi_x^\top\). Its inertia is unchanged. Consequently the normal elliptic collar cannot be removed by such a change of variables. This blocks direct restoration of the earlier radial normal hyperbolic-energy structure in that coordinate class. It does not rule out a construction that treats the mixed operator by a different method.

## Periodic tangent variant

The same mechanism occurs with periodic tangential coefficients. Replace the potential by

\[
\Phi_{\mathrm{per}}(z)=|z_1+\delta e^{z_2}|^2+\frac23s^3.
\]

Its cofactor is

\[
C_{\mathrm{per}}=
\begin{pmatrix}
s+\delta^2e^{2s}&-\delta e^{s+i\theta}\\
-\delta e^{s-i\theta}&1
\end{pmatrix}.
\]

The coefficients are \(2\pi\)-periodic in \(\theta\), \(\det C_{\mathrm{per}}=s\), and the complex divergence vanishes. Moreover,

\[
\det(\operatorname{Re}C_{\mathrm{per}})
=s+\delta^2e^{2s}\sin^2\theta.
\]

At \(s=0\), the normal block is strictly positive wherever \(\sin\theta\ne0\), with a normal elliptic collar on the exterior side. The exact diagonalizing shear is \(w_1=z_1+\delta e^{z_2}\), whose real part \(x_1+\delta e^s\cos\theta\) again depends on the analytic tangent variable. The same mixed-regularity obstruction therefore persists with periodic coefficients.
