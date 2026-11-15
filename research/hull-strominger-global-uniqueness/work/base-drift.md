# Concentration forced by base-class drift

Date: 2026-11-15. Near the reference K3 Kähler class, the exact harmonic normalization severely restricts variation of the Ricci-flat base metric. Any nontrivial class drift toward the reference forces the warp factor to concentrate on the zero set of a normalized primitive harmonic two-form. Its minimum collapses quadratically in the class displacement, and every \(L^p\) norm with \(p>1\) diverges at a background-dependent polynomial rate. This does not exclude such concentration, and it does not settle the anomaly equation. The derivation awaits separate review.

## Setting

Use the [elliptic-invariant reduction](elliptic-k3.md). Its normalized metrics have

\[
\omega=a\kappa+c_0E_C,\qquad
\kappa^2=\kappa_0^2,\qquad
H_{\kappa_0}(a\kappa)=\kappa_0,\qquad a>0,
\tag{1}
\]

where \(\kappa,\kappa_0\) are Ricci-flat Kähler forms on the same fixed K3 complex surface. The estimates here use only (1), not the scalar anomaly equation or the bundle.

Put

\[
dV_0=\frac{\kappa_0^2}{2},\qquad
V=\int_S\kappa_0^2.
\]

Let \(\mathcal H_0\) be the finite-dimensional space of real primitive \(\kappa_0\)-harmonic \((1,1)\)-forms. Its elements are anti-self-dual and satisfy

\[
\eta\wedge\kappa_0=0,\qquad
\eta^2=-|\eta|_{\kappa_0}^2dV_0.
\]

Normalize directions by \(-\int_S\eta^2=V\).

## Uniform Calabi–Yau expansion

Every sufficiently close volume-normalized Kähler class distinct from \([\kappa_0]\) can be written uniquely in the form

\[
[\kappa]=\sqrt{1+t^2}\,[\kappa_0]+t[\eta],
\qquad t>0,\qquad \eta\in\mathcal H_0,\quad-\int\eta^2=V.
\tag{2}
\]

Indeed the harmonic representative splits into its \(\kappa_0\) component and its primitive part; equality of its square with \(V\) fixes the positive coefficient in (2).

For all sufficiently small \(t\), uniformly over this compact sphere of directions, the Ricci-flat representative has

\[
\kappa_{t,\eta}
=\sqrt{1+t^2}\,\kappa_0+t\eta+D\varphi_{t,\eta},
\qquad
\|D\varphi_{t,\eta}\|_{C^k(\kappa_0)}
\leq C_k t^2.
\tag{3}
\]

Here \(D=i\partial\bar\partial\), and \(\varphi\) has zero mean. To obtain the estimate, apply the implicit-function theorem to the volume equation
\((\sqrt{1+t^2}\,\kappa_0+t\eta+D\varphi)^2=\kappa_0^2\).
Its linearization in the zero-mean potential is the invertible scalar Laplacian. The first derivative of the potential vanishes at \(t=0\), since \(\kappa_0\wedge\eta=0\). Smooth parameter dependence gives the quadratic remainder uniformly on the compact direction sphere. Calabi–Yau uniqueness identifies this local solution with the Ricci-flat representative.

## Harmonic concentration estimate

Suppose \(a>0\) satisfies (1) for \(\kappa=\kappa_{t,\eta}\). Pair the harmonic condition with \(\eta\). The Hodge star preserves harmonic forms, so the corresponding wedge pairing also vanishes:

\[
0=\int_Sa\kappa_{t,\eta}\wedge\eta
=-t\int_Sa|\eta|^2dV_0
+\int_Sa\,D\varphi_{t,\eta}\wedge\eta.
\]

Using (3) and Cauchy–Schwarz,

\[
\begin{aligned}
\int_Sa|\eta|^2dV_0
&\leq Ct\int_Sa|\eta|dV_0\\
&\leq Ct
\left(\int_Sa\,dV_0\right)^{1/2}
\left(\int_Sa|\eta|^2dV_0\right)^{1/2}.
\end{aligned}
\]

Therefore

\[
\boxed{\quad
\int_Sa|\eta|^2dV_0
\leq Ct^2\int_Sa\,dV_0.
\quad}
\tag{4}
\]

The same normalization paired with \(\kappa_0\) fixes the mass:

\[
\int_Sa\kappa_{t,\eta}\wedge\kappa_0=V.
\]

The equal-volume condition gives
\(\kappa_{t,\eta}\wedge\kappa_0\geq\kappa_0^2\) pointwise. Expansion (3) also gives
\(\kappa_{t,\eta}\wedge\kappa_0\leq(1+Ct^2)\kappa_0^2\).
Consequently, with normalized average taken against \(dV_0\),

\[
\boxed{\qquad
\frac1{1+Ct^2}\leq\langle a\rangle_0\leq1.
\qquad}
\tag{5}
\]

In particular, (4) and the normalization of \(\eta\) imply

\[
\boxed{\qquad \min_Sa\leq Ct^2.\qquad}
\tag{6}
\]

No derivative bound on \(a\) was used.

## Limit measure

For a sequence \(t_j\downarrow0\), pass to a subsequence with
\(\eta_j\to\eta_\infty\) in the finite-dimensional harmonic sphere. Normalize

\[
d\mu_j=
\frac{a_jdV_0}{\int_Sa_jdV_0}.
\]

Equation (4) gives \(\int|\eta_j|^2d\mu_j\to0\). Compactness of probability measures and uniform convergence of the harmonic forms show that every weak limit satisfies

\[
\boxed{\quad
\operatorname{supp}\mu_\infty
\subseteq Z(\eta_\infty)
:=\{x:\eta_\infty(x)=0\}.
\quad}
\tag{7}
\]

This is concentration of the normalized warp mass. It is not a construction of a warp satisfying all harmonic moments, still less of an anomaly solution.

The zero set is not empty for a nonzero anti-self-dual harmonic form on K3: this is [Kotschick, Proposition 13](https://arxiv.org/pdf/math/0004009). Thus a hypothetical nowhere-vanishing-direction argument would not resolve the present K3 problem. The geometric feasibility discussion in [base class](base-class.md) describes this limitation further.

## Uniform sublevel bound

There are constants \(C,\beta>0\), depending only on the fixed reference metric and harmonic space, such that every normalized \(\eta\in\mathcal H_0\) satisfies

\[
\operatorname{Vol}_0\{|\eta|\leq s\}\leq Cs^\beta,
\qquad 0<s\ll1.
\tag{8}
\]

Here is a finite-dimensional proof. The Ricci-flat reference is real analytic in suitable coordinates, by [DeTurck–Kazdan, Theorem 5.2](https://www.numdam.org/item/10.24033/asens.1405.pdf). Harmonic forms are analytic in these coordinates by analytic elliptic regularity.

At any point, a nonzero harmonic form cannot have every jet zero: analyticity would make it zero locally and then globally. Compactness of the product of the direction sphere with \(S\) therefore gives a finite integer \(N\) and a positive lower bound for the sum of squared coordinate derivatives up to order \(N\). Otherwise a convergent sequence with arbitrarily small jets through successively higher orders would give a nonzero harmonic form with an identically zero Taylor series.

On finitely many neighborhoods in this compact product, some scalar component has a directional derivative of order \(\ell\leq N\) bounded away from zero. Constant directions suffice by polarization of the derivative tensors. The order-zero case has an empty small sublevel set. For \(\ell\geq1\), the one-dimensional divided-difference estimate gives a bound \(Cs^{1/\ell}\) for the length of each line sublevel set. One proof selects \(\ell+1\) suitably separated points of that set and applies the mean-value formula for the \(\ell\)-th divided difference; the nonzero derivative bounds their possible separation. Integrating in transverse directions and summing the finite cover proves (8), for example with \(\beta=1/N\). Norm equivalence on the coordinate charts changes only the constant.

In particular all the nontrivial harmonic zero sets have reference volume zero, and this statement is uniform over normalized directions.

## Quantitative warp divergence

Choose a fixed \(L\) large enough that (4) implies

\[
\mu_j\{|\eta_j|>Lt_j\}\leq\frac12.
\]

Thus at least half the warp mass lies in a set of volume at most \(Ct_j^\beta\), by (8). The mass lower bound (5) and Hölder's inequality give, for every fixed \(p>1\),

\[
\boxed{\quad
\|a_j\|_{L^p(\kappa_0)}
\geq c_p\,t_j^{-\beta(1-1/p)}
\longrightarrow\infty.
\quad}
\tag{9}
\]

The formula includes \(p=\infty\), with \(1/p=0\). The exponent is sufficient, background-dependent, and not asserted optimal.

Equivalently, for every prescribed \(L^p\) bound with \(p>1\), there is a neighborhood of the reference Kähler class in which (1) forces \(\kappa=\kappa_0\). A prescribed positive lower bound on \(a\) gives the same local base-class rigidity directly from (6). These statements fix the base metric only; they do not force \(a=1\) for a nonstandard bundle.

## Coupling scale for a controlled reciprocal

For an invariant solution at coupling \(\alpha'_j\), the scaled scalar variable is
\(v_j=a_j/\alpha'_j\), with reciprocal \(w_j=\alpha'_j/a_j\).
Suppose a nontrivial base-class sequence has \(t_j\to0\) and
\(\eta_j\to\eta_\infty\), and there is a fixed positive-volume region \(U\) on which
\[
|\eta_\infty|\geq c_1>0,\qquad w_j\leq c_2<\infty
\]
for all sufficiently large \(j\). For example, this holds on a smaller region if the reciprocals converge locally uniformly to a finite function on a nonempty open set where \(\eta_\infty\ne0\).

Then
\[
\int_Sa_j|\eta_j|^2dV_0
=\alpha'_j\int_S\frac{|\eta_j|^2}{w_j}dV_0
\geq c\,\alpha'_j.
\]
Combining this lower bound with (4)–(5) gives
\[
\boxed{\qquad t_j\geq c\sqrt{\alpha'_j}.\qquad}
\tag{10}
\]

Thus a nontrivially drifting base class with this controlled reciprocal behavior cannot approach the reference at order \(o(\sqrt{\alpha'})\). A sequence violating that scale would have to lose the stated reciprocal control away from the harmonic zero set. This is a necessary scale relation, not a construction or exclusion of every class-changing branch.

## Relation to a remote branch

The larger invariant reduction permits both a variable scalar warp and a variable volume-normalized Ricci-flat base class. The estimates above show that class drift toward the reference cannot accompany a uniformly integrable warp family. It necessarily has a concentrated mass limit supported on a harmonic zero set.

If a particular concentration analysis supplies a nonzero smooth measure on a two-dimensional surface, (7) requires that surface to lie in \(Z(\eta_\infty)\). A transverse zero of an anti-self-dual two-form has a one-dimensional zero set, so such a surface limit would be incompatible with a transverse limiting direction. Transversality is an additional hypothesis, not a property established for every relevant harmonic direction. Two-dimensional zero sets can occur, and no general contradiction follows.

Neither the existence of a positive normalized warp for a different base class nor the scalar anomaly equation has been settled by this argument. The result supplies a necessary concentration mechanism and a quantitative obstruction to base drift under \(L^p\) control; it does not remove the unrestricted branch allowed in the original question.

The later [fixed-reference base construction](base-pair.md) does produce nonreference positively normalized bases. Those examples confirm that normalization-only rigidity cannot replace the missing anomaly argument; the conditional estimates in this note remain valid.
