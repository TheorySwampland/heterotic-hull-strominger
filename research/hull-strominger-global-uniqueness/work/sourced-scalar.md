# Sourced scalar equation

Date: 2026-11-15. Status: comparison arguments force collapse, curvature of order the inverse coupling, and a change of ellipticity type on every additional branch in the product ansatz. An explicit noncompact profile exhibits such a type change. The full problem remains unresolved. These are exploration results, not independently reviewed theorems.

## Equation and normalization

Following [the product reduction](k3-product.md), let \((S,\kappa)\) be a connected compact Kähler surface, put \(D=i\partial\bar\partial\), and fix a smooth real top-degree form \(\psi\) with integral zero. The equation is

\[
Dv\wedge\kappa+2(D\log v)^2=\psi,\qquad v>0.
\tag{1}
\]

Write \(\langle v\rangle\) for the average with respect to \(\kappa^2\). For the original product problem,

\[
f=\alpha'v,\qquad \langle f\rangle=1,\qquad
\langle v\rangle=(\alpha')^{-1}.
\]

On \(K3\times C\), \(\psi=\operatorname{Tr}R_S^2-\operatorname{Tr}F_{h_0}^2\) is fixed by the datum. The following argument only uses smoothness and zero integral of \(\psi\).

## Necessary collapse of an additional branch

**Proposition.** There exist \(M_0,C>0\), depending only on \((S,\kappa,\psi)\), and a smooth family \(V_M\) of positive solutions of (1), defined for \(M\geq M_0\), with \(\langle V_M\rangle=M\), such that:

* \(V_M=M+\phi+O(M^{-1})\) in every fixed Hölder norm, where \(\langle\phi\rangle=0\) and \(D\phi\wedge\kappa=\psi\).
* The family is pointwise strictly increasing in \(M\).
* Every positive smooth solution \(v\) of (1) with \(\min_S v\geq C\) equals one member of this family.

In particular, any additional solution at prescribed mean \(M\geq M_0\) satisfies \(\min_S v<C\). No ellipticity or derivative bound is assumed for this additional solution.

### Large-mean family

Set \(\varepsilon=M^{-1}\) and solve

\[
Df\wedge\kappa+2\varepsilon(D\log f)^2
=\varepsilon\psi,\qquad \langle f\rangle=1
\tag{2}
\]

near \((\varepsilon,f)=(0,1)\). On mean-zero Hölder functions the derivative in \(f\) is

\[
q\longmapsto Dq\wedge\kappa,
\]

an isomorphism onto mean-zero top-degree forms. The elliptic implicit-function theorem therefore gives a smooth branch

\[
f_\varepsilon=1+\varepsilon\phi+O(\varepsilon^2).
\]

Then \(V_M=Mf_{1/M}\) solves (1), and

\[
V_M=M+\phi+O(M^{-1}),\qquad
\partial_M V_M=1+O(M^{-2}).
\]

Increase \(M_0\) so that \(\partial_M V_M>0\) everywhere and

\[
\Theta_M:=V_M\kappa+4D\log V_M>0
\tag{3}
\]

for all \(M\geq M_0\). These follow directly from the expansion. This construction does not require a global Fu–Yau theorem.

### Tangency from below

Suppose \(V\) and \(v\) solve (1), \(V\leq v\) everywhere, and equality holds at a point \(p\). Assume

\[
\Theta_V=V\kappa+4D\log V>0.
\]

Let \(U=\log V\), \(u=\log v\), and \(w=u-U\geq0\). At the contact point,

\[
w(p)=0,\qquad dw(p)=0,\qquad H:=Dw(p)\geq0.
\]

Subtracting the two equations at \(p\), where \(v=V\) and \(du=dU\), gives

\[
H\wedge\Theta_V+2H^2=0.
\tag{4}
\]

Both terms are nonnegative, and positivity of \(\Theta_V\) forces \(H=0\).

For \(u_t=U+tw\), the linearization of the operator

\[
\mathcal F(u)=D(e^u)\wedge\kappa+2(Du)^2
\]

has principal form \(e^{u_t}\kappa+4Du_t\). At \(p\), all these forms equal \(\Theta_V(p)>0\). They remain uniformly positive on a sufficiently small neighborhood, uniformly for \(t\in[0,1]\). Integrating the linearization along \(t\) shows that \(w\) satisfies a linear uniformly elliptic equation there with smooth lower-order coefficients.

The strong minimum principle applies to the nonnegative solution \(w\) vanishing at \(p\). An arbitrary bounded zeroth-order coefficient causes no difficulty: replace it by its nonpositive part, making \(w\) a supersolution of the appropriate sign. Hence \(w=0\) near \(p\).

Every point of the contact set admits this argument. The contact set is therefore nonempty, closed, and open, so connectedness gives \(v=V\) everywhere. Global ellipticity of \(v\) was never used.

### Sliding argument

Choose

\[
C=\max_S V_{M_0}.
\]

If \(\min_S v\geq C\), then \(V_{M_0}\leq v\). Increase \(M\) while this ordering persists. Since \(V_M\to+\infty\) uniformly, there is a finite last parameter \(M_*\). Continuity and compactness give a contact point between \(V_{M_*}\) and \(v\); if the inequality were strict everywhere, it would persist for slightly larger \(M\).

The tangency argument forces \(v=V_{M_*}\). Taking the mean identifies \(M_*=\langle v\rangle\), proving the proposition.

### Consequence for the original coupling

For any additional normalized product solution at sufficiently small \(\alpha'\),

\[
\boxed{\quad \min_S f<C\alpha'.\quad}
\tag{5}
\]

Thus an additional branch cannot merely remain uniformly positive while developing a large Hessian. It must collapse to scale \(O(\alpha')\) somewhere in the base factor. Since \(\max_S f\geq1\),

\[
\operatorname{osc}_S\log f
>\log\frac{1}{C\alpha'}
\]

whenever the right-hand side is positive. In particular, both the background gradient and complex Hessian of \(\log f\) cannot stay uniformly bounded along such a sequence. The gradient assertion follows by integrating along a path of bounded length; the Hessian assertion follows from the fixed-background Poisson estimate for a function modulo constants.

This is a necessary condition, not a construction of a collapsing branch or an exclusion of one.

## Contact from above and change of ellipticity type

There is a complementary conclusion requiring no lower bound on \(v\).

**Proposition.** Every solution \(v\) of (1) with sufficiently large mean \(M\), other than \(V_M\), has a point \(p\) such that

\[
v(p)\geq M-C_0,\qquad
D\log v(p)<-\frac{v(p)}4\kappa.
\tag{6}
\]

Here \(C_0\) depends only on the fixed scalar datum. At that point the principal form

\[
\Theta_v=v\kappa+4D\log v
\]

is negative definite. At a global minimum of \(v\), the same form is positive definite. Therefore its determinant vanishes somewhere.

To prove this, start with \(V_N>v\) for sufficiently large \(N\), and decrease \(N\) to the first contact while retaining \(V_N\geq v\). For \(M>M_0\) the contact parameter \(N_*\) lies above \(M_0\), since integration of the ordering gives \(N_*\geq M\). At a contact point, put

\[
A_V=D\log V_{N_*},\qquad
A_v=D\log v,\qquad
K=A_V-A_v\geq0,\qquad
B=V_{N_*}\kappa+4A_V>0.
\]

Subtracting the equations gives exactly

\[
K\wedge B=2K^2.
\tag{7}
\]

If \(K=0\), the same local strong-comparison argument as before gives equality in a neighborhood. This equality propagates: the set where the difference and its complex Hessian both vanish is closed, and it is open by local comparison, since the interpolated principal form equals \(B>0\) at each such point. Connectedness then gives \(v=V_{N_*}\) globally.

For an additional solution, \(K\neq0\) at contact. Let \(x,y\geq0\) be its eigenvalues relative to \(B\). Equation (7) reads

\[
x+y=4xy.
\]

Neither eigenvalue can vanish, and \(1/x+1/y=4\) implies \(x,y>1/4\). Consequently

\[
K>\frac14B,\qquad
\Theta_v=B-4K<0,\qquad
A_v=A_V-K<-\frac14V_{N_*}\kappa.
\]

Since \(V_{N_*}=N_*+\phi+O(N_*^{-1})\) and \(N_*\geq M\), this proves (6).

Thus every smooth positive solution of (1) whose principal form stays nonsingular everywhere, at sufficiently large mean, is the standard branch. This conclusion is specific to this surface equation with \(\rho=0\); it does not remove hypotheses in the general Fu–Yau results cited below.

For an additional normalized product branch \(f=\alpha'v\), (6) gives a point \(p\) with

\[
f(p)\geq1-C_0\alpha',\qquad
D\log f(p)<-\frac{f(p)}{4\alpha'}\kappa.
\tag{8}
\]

The background complex Hessian therefore grows at least as \(1/\alpha'\). The tangent Chern curvature has block \(R_S+iD\log f\,\mathrm{Id}_2\); its trace part cannot cancel against the trace-free \(R_S\). At this point its norm in the solution metric is also bounded below by a positive constant times \(1/\alpha'\). In particular, \(\alpha'|R_\omega|_\omega\) cannot converge uniformly to zero along a hypothetical additional branch.

## Ellipticity diagnostic

Write

\[
\psi=s\,\frac{\kappa^2}{2},\qquad u=\log v,\qquad
A=Du,\qquad q=|\partial u|_\kappa^2.
\]

If \(\lambda_1,\lambda_2\) are the eigenvalues of \(A\) relative to \(\kappa\), equation (1) reads

\[
v(\lambda_1+\lambda_2+q)+4\lambda_1\lambda_2=s.
\]

Its linearization in \(u\) has principal form \(\Theta=v\kappa+4A\), and

\[
\det_\kappa\Theta
=v^2+4s-4vq
=v^2+4s-\frac{4|\partial v|_\kappa^2}{v}.
\tag{9}
\]

At every global minimum of \(v\), \(A\geq0\), so \(\Theta>0\). If the expression in (9) is strictly positive everywhere, continuity keeps \(\Theta\) in the positive cone throughout connected \(S\). Conversely, any solution that leaves that cone must pass through a point satisfying

\[
|\partial v|_\kappa^2=\frac{v^3}{4}+sv.
\tag{10}
\]

Thus loss of ellipticity at a point where \(v\) is large requires a gradient of order \(v^{3/2}\). Neither a large average nor the fixed source alone establishes the strict inequality in (9). The sliding argument avoids having to establish it for a competing solution.

## Noncompact profile

On \(\mathbb C^2\), take

\[
\kappa=i\sum_{a=1}^2dz_a\wedge d\bar z_a,\qquad
s=|z_1|^2+|z_2|^2,\qquad
v(s)=\frac{2}{s+c},\quad c>0.
\tag{11}
\]

This is a smooth positive solution of the source-free version of (1). For a radial function \(u=\log v\), the complex Hessian eigenvalues are \(u'\) and \(u'+su''\), and the scalar equation is

\[
2v'+sv''+4u'(u'+su'')=0.
\]

For (11), these two terms are respectively \(-4c/(s+c)^3\) and \(+4c/(s+c)^3\). Equivalently, the radial equation integrates to

\[
s^2\bigl(v'+2(u')^2\bigr)=0
\]

for a solution smooth at the origin; the nonconstant branch obeys \(v'=-v^2/2\), yielding (11).

The principal form has eigenvalues

\[
-\frac{2}{s+c},\qquad
\frac{2(s-c)}{(s+c)^2}.
\]

It is negative definite near the origin, degenerates at \(s=c\), and has mixed signature outside that sphere. Smooth positivity of the unknown therefore does not by itself prohibit a change of ellipticity type, even when the source vanishes.

This is not a compact counterexample: it has no attained minimum and cannot be inserted into a compact source-free solution, by the minimum principle in [the product note](k3-product.md). It also does not by itself meet the large-mean requirement. Its integral over a fixed radius-\(R\) ball is proportional to

\[
R^2-c\log\left(1+\frac{R^2}{c}\right),
\]

which remains bounded as \(c\downarrow0\). Any use as a local model for a compact branch requires an actual matching construction with the one fixed admissible bundle source and the prescribed normalization.

## Literature boundary

The following are primary-source statements checked on 2026-11-15. They support the local family and conditional uniqueness context but are not used to prove the sliding proposition.

### Phong–Picard–Zhang

[Fu–Yau Hessian Equations, Theorem 1](https://arxiv.org/html/1801.09842#S1.Thmtheorem1) proves uniqueness at sufficiently large prescribed \(\int e^u\kappa^2\) within its restricted set \(\Upsilon_1\). In its introductory convention, equation (1) corresponds to slope \(2\), \(\rho=0\), and \(\mu\kappa^2=-\psi\). The restrictions become

\[
v^{-2}<\delta,\qquad
2v^{-1}|D\log v|_\kappa<\tau.
\]

Section 2 redefines coefficients, so its later slope parameter is \(4\) in this specialization. Numerical constants should not be transferred between these conventions without conversion. The theorem does not claim uniqueness among arbitrary positive functions.

### Chu–Huang–Zhu

[The Fu–Yau equation in higher dimensions, Theorem 1.4](https://arxiv.org/html/1801.09351) assumes the elliptic cone, a pointwise inverse bound, a Hessian bound, and a small inverse-integral normalization tied to that bound. For (1), take complex dimension two, slope \(+1\), \(\rho=0\), and \(\mu\kappa^2/2=-\psi\). Its normalization fixes \(\int v^{-1}\), not our positive mean. Conjecture 5.3 proposes removing the extra estimates while retaining the elliptic setting.

[The Fu–Yau equation on compact astheno-Kähler manifolds, Theorem 1.2](https://arxiv.org/html/1803.01475) removes extra estimates for negative slope, still with ellipticity and a small inverse norm. The sign does not match (1).

## Remaining obstruction

The comparison result improves the necessary condition for a hypothetical extra product branch: after removing the coupling, its mean diverges while its minimum stays bounded. It also has a negative-definite principal form somewhere, a positive-definite principal form elsewhere, and curvature of order \(1/\alpha'\) in the original variables.

A proof of a lower bound \(f_{\min}/\alpha'\to\infty\) for all normalized solutions would now settle uniqueness within this ansatz, without separately proving global ellipticity. No such bound has been derived here. A counterexample would require a smooth positive sequence realizing this collapse for the one fixed curvature source supplied by an allowed stable bundle; arbitrary sign-changing sources or a single finite-mean solution would not suffice.

For a possible singular-limit formulation, the reciprocal \(w=1/v\), with \(P=i\partial w\wedge\bar\partial w\), satisfies the equivalent polynomial equation

\[
2(wDw-2P)\wedge\left(Dw-\frac{\kappa}{2}\right)=w^3\psi.
\]

The local profile (11) is \(w=(s+c)/2\) and satisfies \(Dw=\kappa/2\). This algebra identifies a possible local model near \(w=0\); it does not supply a global gluing argument.
