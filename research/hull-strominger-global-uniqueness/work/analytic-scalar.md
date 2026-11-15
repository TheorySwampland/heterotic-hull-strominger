# Analytic scalar route and parameter obstruction

The fixed real-analytic source problem remains open. This note adds a compact obstruction to a larger class of parameter-dependent concentration models, excludes periodic reciprocals with zeros and an entire complexification in the flat two-real-coordinate model, and derives a reciprocal contact transform. The second exclusion includes finite Fourier reciprocals. It uses a hypothesis on the reciprocal, which does not follow merely from analyticity of a source in this mixed-type problem. The transform does not make the full equation elliptic. These are exploration derivations awaiting separate review.

## Positive fractional regularization

Let \((S,\kappa)\) be a compact connected Kähler surface, put \(D=i\partial\bar\partial\), and consider

\[
\mathcal F(v)=Dv\wedge\kappa+2(D\log v)^2.
\tag{1}
\]

The earlier additive obstruction excluded a family \(v_t=(w+t)^{-1}\) with one fixed source. A variable positive amplitude and a fixed additive term do not rescue that concentration mechanism.

**Proposition.** Let \(a,b,w\) be smooth real functions on \(S\), with \(a>0\). Suppose

\[
v_t=b+\frac{a}{t+w}
\tag{2}
\]

is smooth and positive, and solves \(\mathcal F(v_t)=\psi\) for one fixed smooth source \(\psi\), for infinitely many distinct real parameters \(t\) for which the denominator is nowhere zero. Then \(w\) and \(a\) are constant. Moreover

\[
\psi=Db\wedge\kappa,\qquad
(Db)^2=0,\qquad
Db\wedge i\partial b\wedge\bar\partial b=0.
\tag{3}
\]

Conversely, if \(a,w\) are constant and (3) holds, every positive member of (2) solves the same equation. Thus this ansatz permits only an additive-constant solution family; it cannot produce a localized reciprocal concentration with nonconstant \(w\).

The assertion is not that every additive-constant family is constant in space. For example, on a product surface \(b\) may depend on just one complex factor, in which case the two wedge conditions in (3) hold. Such a family has uniformly vanishing relative oscillation as its mean tends to infinity, rather than the bounded-minimum concentration needed for an additional branch.

### Pole coefficient

First take \(b=0\) and write

\[
q=t+w,\qquad A=Dw,\qquad P=i\partial w\wedge\bar\partial w,
\qquad C=D\log a,
\]

\[
R=i\bigl(\partial a\wedge\bar\partial w+
\partial w\wedge\bar\partial a\bigr).
\]

Direct differentiation gives

\[
D(a/q)=q^{-1}Da-q^{-2}(aA+R)+2a q^{-3}P,
\]

\[
D\log(a/q)=C-q^{-1}A+q^{-2}P.
\]

Since \(P^2=0\),

\[
\begin{aligned}
\mathcal F(a/q)
={}&2C^2
+q^{-1}\bigl(Da\wedge\kappa-4C\wedge A\bigr)\\
&+q^{-2}\bigl[-(aA+R)\wedge\kappa+2A^2+4C\wedge P\bigr]\\
&+2q^{-3}P\wedge(a\kappa-2A).
\end{aligned}
\tag{4}
\]

For general \(b\), near the formal parameter pole \(q=0\) one has

\[
\log v_t=\log a-\log q+
\log\bigl(1+(b/a)q\bigr).
\]

Only derivatives of logarithms are needed; they are rational functions of the parameter, so no choice of a complex logarithm is involved in the argument. The last term has derivatives regular at \(q=0\). Its cross terms can introduce at most a second-order pole, whereas \(Dv_t\) has the same third-order coefficient as in (4). Therefore the coefficient of \(q^{-3}\) is still

\[
2P\wedge(a\kappa-2Dw).
\tag{5}
\]

At every fixed point of \(S\), equality to the fixed source for infinitely many parameters is a rational-function identity. Its pole coefficient (5) must vanish:

\[
P\wedge(a\kappa-2Dw)=0.
\tag{6}
\]

This is an identity on the physical compact surface, obtained by continuation in the parameter only. It does not require extending the spatial functions analytically.

### Compact maximum argument

Equation (6) already forces \(w\) to be constant. At a regular point of \(w\), choose a \(\kappa\)-unitary frame with \(\partial w\) in the first coordinate. Then (6) says that the Levi eigenvalue of \(w\) in the complex direction orthogonal to \(\partial w\) is \(a/2>0\).

To make the maximum argument cover a possible plateau, let \(p\) be any global maximum point of \(w\). Its Levi form satisfies \(Dw(p)\leq0\). Since \(a\) has a positive minimum, there is a neighborhood \(U\) of \(p\) on which

\[
a\kappa-2Dw>0.
\]

On \(U\), (6) is compatible with positivity only when \(P=0\). Thus \(dw=0\) throughout \(U\). The global maximum set is consequently open as well as closed, and connectedness gives \(w=w_0\) everywhere.

Now set \(s=(t+w_0)^{-1}\). The remaining family is \(v_s=b+sa\). The same rational identity holds for all sufficiently large positive \(s\), where \(v_s>0\) because \(a>0\). In that limit,

\[
\mathcal F(b+sa)
=s\,Da\wedge\kappa+O(1).
\]

Hence \(Da\wedge\kappa=0\), and compactness makes \(a\) constant. Taking \(s\to+\infty\) then gives \(\psi=Db\wedge\kappa\). Finally, with \(Q=b+sa\) and \(P_b=i\partial b\wedge\bar\partial b\),

\[
(D\log Q)^2
=Q^{-2}(Db)^2-2Q^{-3}Db\wedge P_b.
\]

Its vanishing for infinitely many constants \(sa\) gives exactly the two wedge identities in (3). This proves the proposition and its converse.

## Consequence for reciprocal families

In particular, a family

\[
v_t=\frac{a(x)}{t+w(x)},\qquad a>0,
\]

with a fixed source must have \(a,w\) constant and \(\psi=0\). Equivalently, a reciprocal depending affinely on the parameter,

\[
v_t^{-1}=t\,c(x)+d(x),\qquad c>0,
\]

cannot produce a nonconstant fixed-source compact branch: apply the proposition with \(a=1/c\), \(w=d/c\), and \(b=0\).

Thus the obstruction is not limited to adding one spatially constant core parameter. A varying positive first amplitude, or an exterior term independent of the parameter, is still insufficient. An exact concentrating family would need a more general nonlinear dependence on the parameter, or a representation outside the positive-amplitude hypotheses. This does not rule out the parameter-dependent matching required by the local forced tube in [geometric source](geometric-source.md).

## Flat equation

For the model surface with \(z_j=x_j+iy_j\), \(\kappa=i\sum_jdz_j\wedge d\bar z_j\), and \(v=v(x_1,x_2)\), write

\[
\psi=\sigma(x)\frac{\kappa^2}{2},\qquad u=\log v.
\]

The scalar equation is exactly

\[
\boxed{\quad \Delta v+\det D^2u=4\sigma.\quad}
\tag{7}
\]

Here all derivatives in (7) are real derivatives in \(x=(x_1,x_2)\). Indeed \(Dv\wedge\kappa=(\Delta v/4)\kappa^2/2\), while \(2(Du)^2=(\det D^2u/4)\kappa^2/2\).

Put \(w=1/v\), \(p=\nabla w\), and \(B=I-\tfrac12D^2w\). The rank-one determinant formula gives

\[
\Delta v+\det D^2\log v
=\frac{w(\det D^2w-\Delta w)
+p^T(2I-\operatorname{cof}D^2w)p}{w^3}.
\tag{8}
\]

Equivalently,

\[
\boxed{\quad
\Delta v+\det D^2\log v
=\operatorname{cof}B:D^2v
=\operatorname{div}_x(\operatorname{cof}B\,\nabla v).
\quad}
\tag{9}
\]

The last equality uses the elementary divergence identity for the cofactor of a Hessian matrix. This real matrix \(B\) represents the closed coefficient \(\kappa-2Dw\), not the scalar equation's full principal form.

## Analytic reciprocal zero

The numerator in (8) gives a restriction on analytic reciprocal limits. Write

\[
N(w)=w(\det D^2w-\Delta w)+2|\nabla w|^2
-\nabla w^T\operatorname{cof}(D^2w)\nabla w,
\]

so the polynomial equation is \(N(w)=4\sigma w^3\).

**Proposition.** Suppose \(w\) is nonzero, nonnegative, and real analytic near a zero in the real plane, and satisfies \(N(w)=4\sigma w^3\) for a smooth \(\sigma\). In orthonormal coordinates centered at that zero,

\[
w(x_1,x_2)=(x_1^2+x_2^2)a(x_1,x_2),
\qquad a\ \text{real analytic},\qquad a(0)=1.
\tag{10}
\]

In particular, every zero is nondegenerate and isolated. Smoothness of \(\sigma\) is enough; the analytic hypothesis is on \(w\).

To identify the first nonzero homogeneous term \(Q\), let its degree be \(m\). Nonnegativity makes \(m\) even and \(m\geq2\). If \(m>2\), the terms of lowest degree in \(N(w)\) are

\[
-Q\Delta Q+2|\nabla Q|^2=0.
\]

Where \(Q>0\), this says \(\Delta(1/Q)=0\). Write \(Q=r^m q(\theta)\), \(q\geq0\), and \(f=1/q\) on any interval where \(q>0\). Harmonicity gives \(f''+m^2f=0\). Such a solution cannot tend to infinity at a finite interval endpoint, so \(q\) cannot vanish at an endpoint of a positive interval. Consequently \(q>0\) on the whole circle. Integrating the same ODE then gives \(\int f=0\), contradicting positivity. Thus \(m=2\).

After an orthogonal rotation, put \(Q=ax_1^2+bx_2^2\), \(a,b\geq0\). Its two coefficients in \(N(Q)\) are

\[
2a(3a-b-2ab),\qquad 2b(3b-a-2ab).
\]

A rank-one quadratic cannot make both zero. For \(a,b>0\), their vanishing forces \(a=b=1\). Hence \(Q=s:=x_1^2+x_2^2\).

It remains to rule out higher Taylor terms not divisible by \(s\). The linearization at \(s\) is

\[
DN_s[\eta]
=s\Delta\eta-4x^T\operatorname{cof}(D^2\eta)x
=r^2\eta_{rr}-3r\eta_r-3\eta_{\theta\theta}.
\tag{11}
\]

On a homogeneous degree-\(n\) angular mode \(m\), its multiplier is \(n(n-4)+3m^2\). Modulo the ideal generated by \(s\), a homogeneous polynomial of degree \(n\) has only the harmonic modes \(m=\pm n\), whose multiplier is \(4n(n-1)\ne0\) for \(n\geq3\).

Also \(N(sa)\) is divisible by \(s\) for every analytic or polynomial \(a\). Indeed, modulo \(s\),

\[
\nabla(sa)=a\nabla s,\qquad
D^2(sa)=2aI+\nabla s\otimes\nabla a+\nabla a\otimes\nabla s,
\qquad |\nabla s|^2=4s=0.
\]

The identity \(p^T\operatorname{cof}(H)p=\operatorname{tr}(H)|p|^2-p^THp\) makes every remaining term of \(N(sa)\) zero modulo \(s\).

Induct on the degree of the Taylor expansion. If all lower terms of \(w\) are divisible by \(s\), their contribution to the equation and the corresponding source term are divisible by \(s\). At the next degree, (11) therefore forces the nondivisible harmonic part to vanish. Every Taylor term is divisible by \(s\). After complexification, the analytic germ vanishes on both transverse lines \(x_2=\pm i x_1\), so it is analytically divisible by their product \(s\). This proves (10).

### Finite Fourier consequence

No nonzero nonnegative finite Fourier function on a flat real two torus can both have a zero and solve this polynomial reciprocal equation with a smooth source. To see this, shift a zero to the origin and write

\[
w(x_1,x_2)=\sum_{k\in S}c_k e^{i(k_1x_1+k_2x_2)}
\]

with finitely many distinct real frequencies. The finite sum extends to an entire function of the complexified variables. The local factor in (10) gives

\[
w(t,it)=\sum_{k\in S}c_k e^{(ik_1-k_2)t}=0
\]

for small complex \(t\), hence for every \(t\). The exponents \(ik_1-k_2\) are distinct, since the frequencies are real and distinct. Independence of finitely many exponentials forces every \(c_k=0\), a contradiction.

Consequently a sequence of scalar solutions whose reciprocals lie in one fixed finite Fourier space with bounded coefficients cannot converge to a nonzero reciprocal with zeros. If their means diverge and their minima remain bounded above, compactness of that finite-dimensional coefficient space would produce exactly such a limit: a zero is needed for unbounded inverse mass, while the upper bound on the minima keeps the limit nonzero. Thus that combination of hypotheses cannot hold.

This result does not exclude arbitrary analytic reciprocal limits with infinite Fourier support. A periodic analytic function generally extends only to a complex strip, whereas the finite Fourier argument used entire continuation along \(x_2=i x_1\). It also does not establish analyticity of a reciprocal limit from an analytic geometric source. The smooth bump construction in [compact approximate concentration](scalar-global-bound.md) has a nonanalytic reciprocal and therefore does not contradict this restriction.

### Divisor residue

Full pole cancellation gives a stronger consequence than the finite Fourier argument. Complexify near a zero and put

\[
\zeta=x_1+ix_2,\qquad \eta=x_1-ix_2,\qquad
w=\frac{\zeta\eta}{b(\zeta,\eta)},\qquad b(0,0)=1,\qquad h=\log b.
\]

The factorization (10) makes \(b\) holomorphic and nonzero near the origin. On the physical real slice \(\eta=\bar\zeta\), it is real and positive. Using

\[
\frac14\bigl(\Delta v+\det D^2\log v\bigr)
=v_{\zeta\eta}+u_{\zeta\eta}^2-u_{\zeta\zeta}u_{\eta\eta},
\]

with \(v=b/(\zeta\eta)\), direct differentiation gives

\[
\sigma=h_{\zeta\eta}^2-h_{\zeta\zeta}h_{\eta\eta}
+\frac{\mathcal P}{\zeta^2\eta^2},
\]

\[
\mathcal P=
b-1-\zeta b_\zeta-\eta b_\eta+\zeta\eta b_{\zeta\eta}
-\zeta^2h_{\zeta\zeta}-\eta^2h_{\eta\eta}.
\tag{12}
\]

Smoothness of the real source forces the analytic numerator \(\mathcal P\) to be divisible by \(\zeta^2\eta^2\). One way to see this without assuming the source analytic is to compare Taylor terms on the real slice. A monomial \(\zeta^m\eta^n/(\zeta\eta)^2\) with \(m<2\) or \(n<2\) has angular frequency larger than its nonnegative radial degree, or has negative radial degree. It cannot occur in the Taylor expansion of a smooth function. At each degree these angular modes are independent. Hence all forbidden coefficients vanish, and analytic division follows.

In particular, \(B(\zeta):=b(\zeta,0)\) obeys

\[
B-1-\zeta B'-\zeta^2(\log B)''=0,\qquad B(0)=1.
\tag{13}
\]

Writing \(a_0=B'(0)\), the unique analytic solution is

\[
B(\zeta)=\frac{2a_0\zeta}{1-e^{-2a_0\zeta}},
\tag{14}
\]

with \(B=1\) when \(a_0=0\). Substitution verifies (14); uniqueness follows by comparing Taylor coefficients, since the coefficient of the as-yet-undetermined degree-\(n\) term is \(1-n^2\ne0\) for \(n\geq2\).

The next residue condition is also explicit:

\[
\partial_\eta\mathcal P(\zeta,0)
=-\zeta^2\partial_\zeta^2h_\eta(\zeta,0)=0,
\]

so \(h_\eta(\zeta,0)=\bar a_0+c\zeta\), with \(c\) real. Together with the conjugate conditions, these are equivalent to the required divisibility of \(\mathcal P\). In particular,

\[
\boxed{\quad
\partial_\eta w(\zeta,0)
=\frac{\zeta}{B(\zeta)}
=\frac{1-e^{-2a_0\zeta}}{2a_0},
\quad}
\tag{15}
\]

with the limiting expression \(\zeta\) when \(a_0=0\).

### Entire periodic exclusion

**Proposition.** A nonzero nonnegative periodic \(w\) with an entire holomorphic extension to the two complexified real variables cannot have a zero and satisfy \(N(w)=4\sigma w^3\) for smooth \(\sigma\).

For the square torus with periods \(2\pi\), entire continuation of the local factorization gives

\[
w(\zeta,0)=w(0,\eta)=0
\]

on the two entire complex axes. The original real periods act on the complexified coordinates by

\[
(\zeta,\eta)\longmapsto
(\zeta+2\pi,\eta+2\pi),\qquad
(\zeta,\eta)\longmapsto
(\zeta+2\pi i,\eta-2\pi i).
\]

Thus the translated zero divisors include every line \(\eta=\bar\lambda\) and every line \(\zeta=\lambda\), with
\(\lambda\in2\pi(\mathbb Z+i\mathbb Z)\). Their intersections with \(\eta=0\) imply

\[
\partial_\eta w(\lambda,0)=0
\qquad\text{for every such }\lambda.
\]

By (15) and entire continuation, these would all be zeros of
\((1-e^{-2a_0\zeta})/(2a_0)\). For \(a_0\ne0\), that zero set is the rank-one lattice \((\pi i/a_0)\mathbb Z\); for \(a_0=0\), it consists only of the origin. Neither contains a rank-two lattice. This is the required contradiction. The same reasoning works for any rank-two real torus lattice.

This also rejects the natural entire theta-norm candidate, not merely finite Fourier functions. For example, the absolutely convergent entire series

\[
\Theta(\zeta)=
\sum_{n\in\mathbb Z}(-1)^n
e^{-\pi(n+1/2)^2}e^{i(n+1/2)\zeta}
\]

satisfies \(\Theta(0)=0\),
\(\Theta(\zeta+2\pi)=-\Theta(\zeta)\), and
\(\Theta(\zeta+2\pi i)=-e^{\pi-i\zeta}\Theta(\zeta)\), directly by pairing or shifting the summation index. Therefore

\[
w(x_1,x_2)=e^{-x_2^2/(2\pi)}
\left|\Theta(x_1+ix_2)\right|^2
\]

is nonzero, nonnegative, and periodic in both real variables. The Gaussian and the two conjugate theta factors extend holomorphically to the entire complexified real plane. No positive constant rescaling of this \(w\) can make \(N(w)/w^3\) smooth at all its zeros.

Ordinary real analyticity gives an extension only to some finite complex neighborhood of the real torus. It does not permit the continuation to both translated divisor intersections used in this proof. Thus the proposition leaves open infinite Fourier reciprocals with a finite analytic extension radius, as well as nonanalytic reciprocal limits.

## Reciprocal contact transform

On a region where

\[
y=T(x):=x-\frac12\nabla w(x)
\]

is invertible, define

\[
q(y)=w(x)-\frac14|\nabla w(x)|^2.
\tag{16}
\]

Its differential is \(d_xq=B\nabla w\cdot dx\), while \(dy=B\,dx\). Symmetry therefore gives the exact relations

\[
\nabla_yq=\nabla_xw,\qquad
x=y+\frac12\nabla_yq,\qquad
w=q+\frac14|\nabla_yq|^2,
\tag{17}
\]

\[
\det B=
\det\bigl(I+\tfrac12D_y^2q\bigr)^{-1}.
\tag{18}
\]

The divergence change of variables in (9) yields

\[
\boxed{\quad
\operatorname{div}_y
\left(
\frac{\nabla q}{(q+|\nabla q|^2/4)^2}
\right)
=-4\sigma\left(y+\frac12\nabla q\right)
\det\left(I+\frac12D^2q\right).
\quad}
\tag{19}
\]

All derivatives in (19) are in \(y\). The Jacobian on the right is essential; dropping it would change the fixed-source problem. In particular, nonzero source retains a determinant of the transformed Hessian.

If \(B>0\) everywhere on the flat torus, \(T\) is a global diffeomorphism homotopic to the identity. One elementary justification is that its lift is the gradient of a strictly convex function with periodic Hessian perturbation; the local diffeomorphism has degree one. The function \(q\) is then globally periodic. Moreover \(q\geq\min w>0\). To see this, \(D^2w\leq2I\) implies

\[
w(x-\tfrac12\nabla w(x))
\leq w(x)-\tfrac14|\nabla w(x)|^2=q(T(x)).
\]

The transformed equation nevertheless need not be elliptic. With \(p=\nabla q\) and \(W=q+|p|^2/4=w\), the derivative of its left flux with respect to \(p\) is

\[
\frac{WI-p\otimes p}{W^3}.
\tag{20}
\]

Its eigenvalue in the gradient direction changes sign when \(|p|^2=W\). A nonzero source also contributes the Hessian-dependent term on the right of (19). Thus invertibility of the contact map does not supply the missing global ellipticity or compactness theorem.

For a global diffeomorphism, multiplying (19) by \(q\) and integrating gives another exact identity,

\[
\int_{\mathbb T^2}
\frac{|\nabla w|^2}{w^2}\det\left(I-\frac12D^2w\right)\,dx
=4\int_{\mathbb T^2}
\sigma(x)\left(w-\frac14|\nabla w|^2\right)\,dx.
\tag{21}
\]

Its left side is nonnegative when \(B>0\), but its Jacobian weight degenerates at the same closed-coefficient collapse as the concentrating tube. It is not an estimate for the unweighted inverse mass.

## Remaining fixed-source problem

The positive fractional-regularization obstruction is global and exact, but it excludes a particular functional dependence on the parameter. The entire-periodic theorem restricts a proposed reciprocal limit, rather than all scalar solutions. The contact transform gives a different representation of the two-real-coordinate model, while retaining type change and a nonlinear source Jacobian. These results do not exclude a genuinely nonlinear compact branch for one fixed analytic source.

The follow-up [analytic limit construction](analytic-limit.md) now realizes the finite-radius escape and a jointly analytic positive regularization, with uniformly controlled analytic sources and positive closed coefficient. Its exact sources still vary with the parameter. It therefore strengthens the approximate mechanism without producing an exact fixed-source branch.

The flat model with freely prescribed \(\sigma\) is not itself an allowed geometric torus datum: the permitted bundle there has zero source. To negate the original proposition through the fixed-base scalar route, one still needs an exact positive large-mean family for one fixed geometric source on K3, with the nonstandard collapse described in [sourced scalar](sourced-scalar.md). The broader [elliptic-invariant reduction](elliptic-k3.md) additionally permits an unknown volume-normalized Ricci-flat base class, coupled to all harmonic moments. Neither construction nor an unconditional exclusion has been obtained for those required geometric data.
