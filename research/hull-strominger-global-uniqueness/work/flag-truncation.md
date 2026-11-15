# Flag truncation and weighted transport

Date: 2026-11-15. The logarithmic loss in [positive potential](positive-potential.md) can be localized to the torsion distribution by retaining the favorable sign of the second fundamental form. This gives upper-level and exponential-weight estimates, but does not remove the loss altogether. On a Kähler two-torus, the remaining diagonal problem reduces to one explicit weighted Cauchy–Riemann inequality. The natural fiber entropy cancels the uncontrolled term and therefore does not close that inequality. These are exploration derivations awaiting separate review.

## Weighted flag equation

Let \(\omega\) be a conformally balanced tangent metric on a complex three-torus. Use

\[
f=\|\Omega\|_\omega,\qquad u=\log f,\qquad
E_T=\int f|T|^2dV_\omega.
\]

Fix a constant holomorphic subspace of rank \(r=1\) or \(2\), with orthogonal projection \(P\), second fundamental form \(\beta\), and determinant-section log norm \(v\). The identities from the preceding note are

\[
\Delta v=|\beta|^2-\operatorname{Tr}(PS),
\qquad
S_{k\bar\ell}=u_{k\bar\ell}
-g^{i\bar j}\nabla_{\bar j}T_{ik\bar\ell},
\qquad \nabla''P=\beta^*.
\tag{1}
\]

Conformal balance makes \(f\,dV_\omega\) an exact measure for Chern covariant integration by parts, and \(|\partial u|\leq\sqrt2|T|\).

Applying the product rule to the second formula in (1), contracted with \(P\), writes

\[
\operatorname{Tr}(PS)=\operatorname{Re}\operatorname{div}''J+Q,
\qquad
|J|\leq C|T|,\qquad |Q|\leq C|\beta||T|.
\tag{2}
\]

For example, in a unitary frame at the point, the contracted components of \(J\) are

\[
J_i=\sum_kP^{k\bar i}u_k
-\sum_{k,\ell}P^{k\bar\ell}T_{ik\bar\ell}.
\]

The remaining product-rule terms contain one derivative of \(P\), contracted with \(\partial u\) or \(T\). Equation (2) follows directly from (1), rather than assuming a bound on \(\nabla T\).

## Nonlinear multiplier estimate

Let \(F\) be a smooth nonnegative nondecreasing function on the range of \(v\). Multiply the flag equation by \(F(v)\), use (2), and integrate. The exact integration by parts gives

\[
\begin{aligned}
&\int fF'(v)|\partial v|^2dV_\omega
+\int fF(v)|\beta|^2dV_\omega\\
&\qquad\leq
C\int fF'(v)|\partial v||T|dV_\omega
+C\int fF(v)|\beta||T|dV_\omega.
\end{aligned}
\]

Young's inequality absorbs half of each term on the left. Thus

\[
\boxed{\quad
\int f\left(F'(v)|\partial v|^2+F(v)|\beta|^2\right)dV_\omega
\leq C\int f\left(F'(v)+F(v)\right)|T|^2dV_\omega.
\quad}
\tag{3}
\]

The constant is dimensional and independent of the values of \(v\). Nonnegativity of both \(F\) and \(F'\) is essential to this absorption.

For \(F(v)=e^{pv}\), \(p>0\), this gives the oscillation-free weighted estimate

\[
\int f e^{pv}\left(p|\partial v|^2+|\beta|^2\right)dV_\omega
\leq C(p+1)\int f e^{pv}|T|^2dV_\omega.
\tag{4}
\]

The same weight occurs on the torsion side. Removing it would require an additional argument.

## Upper-level localization

Use monotone smooth approximation to \(F(v)=(v-t)_+\) in (3). The Lipschitz chain rule and dominated convergence give

\[
\boxed{\quad
\int_{\{v>t\}}f\left(|\partial v|^2+(v-t)|\beta|^2\right)dV_\omega
\leq C\int_{\{v>t\}}f(1+v-t)|T|^2dV_\omega.
\quad}
\tag{5}
\]

Possible positive-measure level sets cause no difficulty: the gradient of a smooth function vanishes almost everywhere on such a level set. A capped multiplier \(\min\{(v-t)_+,L\}\) similarly gives

\[
\int_{\{t<v<t+L\}}f|\partial v|^2dV_\omega
\leq C(1+L)\int_{\{v>t\}}f|T|^2dV_\omega.
\tag{6}
\]

Taking \(t=\min v\) in (5) yields

\[
\int f|\partial v|^2dV_\omega
\leq C\int f(1+v-\min v)|T|^2dV_\omega.
\tag{7}
\]

For the two flags of a Cholesky frame, put

\[
\mathcal W(x)=1+\sum_{r=1}^2\left(v_r(x)-\min_Xv_r\right).
\]

Together with the already established off-diagonal estimate and \(v_3=-2u+\mathrm{constant}\), equation (7) gives the refinement

\[
\boxed{\quad
E_\Pi=\int f\Lambda_\omega\Pi_h\,dV_\omega
\leq C\int f\mathcal W|T|^2dV_\omega.
\quad}
\tag{8}
\]

Thus the logarithmic contrast matters where torsion is present, rather than merely at its global maximum. For an actual nonflat flat-reference solution, the same anomaly pairing as in [positive potential](positive-potential.md) consequently implies

\[
1\leq C\varepsilon(1+\varepsilon)
\frac{\int f\mathcal W|T|^2dV_\omega}{E_T},
\qquad \varepsilon=\alpha'\|R_\omega\|_\infty.
\tag{9}
\]

This is a necessary condition, not a bound for the torsion-weighted average on its right. The analogous lower-tail test lacks the favorable sign of the \(F(v)|\beta|^2\) term. Neither (5) nor the fixed harmonic mean removes that issue.

## Kähler two-dimensional reduction

There is a concrete scalar transport formulation of the remaining diagonal problem. Let \(K\) be the physical tangent-bundle matrix of a Kähler metric on a product complex two-torus, so its Kähler form has coefficient matrix \(K^T\). Write

\[
K=
\begin{pmatrix}1&0\\\bar b&1\end{pmatrix}
\begin{pmatrix}a&0\\0&p\end{pmatrix}
\begin{pmatrix}1&b\\0&1\end{pmatrix},
\qquad a,p>0,
\]

\[
v=\log a,\qquad q=\log p,\qquad u=\log\det K=v+q,
\qquad Z_2=\partial_2-b\partial_1.
\]

Here \(q\) is a scalar log Schur complement, unrelated to a reciprocal core variable. The Kähler identities give exactly

\[
Z_2v=\partial_1b,\qquad
Z_2\bar b=\frac pa\partial_1q.
\tag{10}
\]

The unitary tangent frame is \(a^{-1/2}\partial_1,p^{-1/2}Z_2\), and \(dV_K=ap\,dV_0\). For

\[
\phi_{21}=\sqrt{a/p}\,\partial\bar b,
\]

the off-diagonal energy is

\[
\mathcal B:=\int|\phi|_K^2dV_K
=\int\left(a|\partial_1\bar b|^2+p|\partial_1q|^2\right)dV_0.
\tag{11}
\]

Bochner for the holomorphic line generated by \(\partial_1\), using the Kähler Ricci identity, gives

\[
\mathcal B
=-\int p\,u_{1\bar1}\,dV_0
=\operatorname{Re}\int p\,q_1u_{\bar1}\,dV_0.
\]

Therefore Cauchy–Schwarz proves

\[
\boxed{\quad
\mathcal B\leq\mathcal F,
\qquad
\mathcal F=\int|\partial u|_K^2dV_K.
\quad}
\tag{12}
\]

The remaining term is

\[
\mathcal C=\int a|\partial_1b|^2dV_0.
\tag{13}
\]

Indeed, (10) gives

\[
\int|\partial v|_K^2dV_K
=\int p|\partial_1v|^2dV_0+\mathcal C.
\]

Put \(E_{\Pi_K}=\int\Lambda_K\Pi_K\,dV_K\). Using \(u=v+q\), (11), and (12), the diagonal and off-diagonal terms in the rank-two positive potential satisfy

\[
\mathcal C\leq E_{\Pi_K},\qquad
E_{\Pi_K}\leq9\mathcal F+3\mathcal C.
\tag{14}
\]

Thus a dimension-only estimate for this potential energy is equivalent, up to numerical constants, to controlling \(\mathcal C\) by \(\mathcal F\). The derivative in (13) is \(\partial_1b\), whereas the controlled term in (11) contains \(\partial_1\bar b\). An unweighted Wirtinger identity cannot interchange them with the variable factor \(a\).

For the conformally balanced threefold metric \(G\) whose physical tangent matrix is \(h_G=\operatorname{diag}(\rho K,\rho)\), where \(\rho=\det K\), the exact energy relations are

\[
E_T(G)=2\mathcal F,
\qquad E_\Pi(G)=E_{\Pi_K}+5\mathcal F.
\tag{15}
\]

The latter follows by shifting the three diagonal Cholesky logarithms to \(u+v,u+q,u\), while leaving \(\phi\) unchanged. The conformal factor in the base covector norm cancels that in the weighted volume. Thus the same weighted transport question is already necessary in this broad Kähler product family.

## Exact entropy cancellation

Define the fiber entropy as a function of the second elliptic variable:

\[
\mathcal E(z_2)=\int_{T^2_{z_1}}a\log a\,dV_{0,1}.
\]

The Kähler identities are

\[
\partial_2a=\partial_1(ab),\qquad
\partial_2(a\bar b)=\partial_1(p+a|b|^2).
\tag{16}
\]

Differentiate the entropy twice and integrate by parts in the first elliptic variable. Substituting (16), or equivalently (10) and its conjugate, gives

\[
\boxed{\quad
\partial_2\bar\partial_2\mathcal E
=\int_{T^2_{z_1}}a|\bar\partial_1b|^2dV_{0,1}
-\operatorname{Re}\int_{T^2_{z_1}}p\,v_1q_{\bar1}\,dV_{0,1}.
\quad}
\tag{17}
\]

For clarity, the intermediate \(\partial_1b\) energy cancels by the exact weighted Wirtinger commutator

\[
\begin{aligned}
&\int a\left(|\partial_1b|^2-|\bar\partial_1b|^2\right)dV_{0,1}\\
&\quad=\operatorname{Re}\int ab
\left(v_{\bar1}(\bar b)_1-v_1(\bar b)_{\bar1}\right)dV_{0,1}.
\end{aligned}
\tag{18}
\]

Integrating (17) over the second elliptic curve yields

\[
\int a|\partial_1\bar b|^2dV_0
=\operatorname{Re}\int p\,v_1q_{\bar1}\,dV_0.
\]

Adding \(\int p|\partial_1q|^2\) reproduces the Bochner identity preceding (12), and contains no \(\mathcal C\). Thus this natural entropy supplies no new control of (13); it recovers the already controlled off-diagonal energy.

## Remaining issue

The multiplier calculation replaces a global logarithmic oscillation by a torsion-weighted height and gives exact upper-level estimates. It does not bound that height by the fixed datum. In the Kähler product reduction, the unknown estimate is precisely (13) relative to \(\mathcal F\), and the most direct fiber-entropy argument cancels it.

No dimension-only positive-potential estimate, fixed-mean counterexample to that estimate, or new anomaly solution is obtained here. The weighted transport identity and its full compatibility with the Kähler condition remain the relevant unresolved step.
