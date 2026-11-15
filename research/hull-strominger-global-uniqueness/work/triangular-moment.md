# Laurent moment rigidity

The singular interior moment recursion closes for Laurent coefficient families. With fixed nonzero endpoints and fixed fractional residue moments, every interior coefficient is constant in the base variables. The proof uses the recursion and its conjugate to produce a forbidden gap in a negative power of a polynomial; it needs no regular-rank assumption and does not infer finite fibers from properness.

Applied to [the carrier reduction](triangular-carrier.md), this forces all amplitudes in its one-sided, opposite-side-\(f\) branch to have one coherent transverse character. A rational shear then reduces that entire branch to the already excluded \(\partial_1g=0\) case. The generic complex triangular problem still includes other carrier configurations and remains unresolved.

## Precise algebraic statement

The other, positive-\(f\) branch is analyzed further in [positive triangular carrier](triangular-positive.md). Its maximal gap and zero transverse top character are excluded, but its forced moment system has not been reduced to the unforced theorem here.

Let

\[
A=\mathbb C[X_1^{\pm1},\ldots,X_d^{\pm1}]
\]

have the involution

\[
\left(\sum_\nu c_\nu X^\nu\right)^*
=\sum_\nu\bar c_\nu X^{-\nu}.
\]

Extend it by \(t^*=t^{-1}\). Consider

\[
H(t)=\sum_{r=m}^{N}u_rt^r,\qquad
u_r\in A,\qquad m\ge1,
\]

with

\[
u_m=a\in\mathbb C^\times,\qquad
u_N=b\in\mathbb C^\times.
\]

Choose one fixed root of \(a\), and expand fractional powers at \(t=0\).

**Theorem.** If

\[
\operatorname{CT}_t\!\left(H^{k/m}H^*\right)\in\mathbb C,
\qquad m\le k\le N,
\tag{1}
\]

then every \(u_r\) is constant in \(X_1,\ldots,X_d\).

The theorem excludes nonconstant Laurent families inside singular moment fibers. It does not assert that unrestricted smooth or real-algebraic fibers are finite. The usual positive norm

\[
\operatorname{CT}(HH^*)=\sum_r|u_r|^2
\]

is one of the moments on the real torus, but its positivity is not separately needed in the algebraic proof.

## Exact reconstruction

Set \(n=N-m\), and normalize

\[
H=a t^mC(t),\qquad
C(t)=1+\sum_{j=1}^{n}\frac{u_{m+j}}a\,t^j,
\qquad
P(t)=tC(t)^{1/m}.
\]

Define the constants

\[
c_k=\operatorname{CT}(P^kH^*)
=a^{-k/m}\operatorname{CT}(H^{k/m}H^*),
\qquad m\le k\le N.
\]

In particular \(c_N=\bar b\ne0\).

Residue invariance gives

\[
\operatorname{CT}\left(P^j\frac{tP'}{P^{k+1}}\right)
=\operatorname{Res}_{t=0}P^{j-k-1}P'\,dt
=\delta_{jk}.
\]

Thus the coefficient reconstruction from the carrier note is

\[
u_{N-\ell}^*
=\sum_{k=N-\ell}^{N}
c_k\,\frac{N-\ell}{k}
[x^{\,k-N+\ell}]C(x)^{-k/m},
\qquad 0\le\ell\le n.
\tag{2}
\]

For example, the factor follows directly from

\[
\frac{tP'}{P^{k+1}}
=t^{-k}C^{-k/m}
\left(1+\frac{tC'}{mC}\right):
\]

at coefficient degree \(k-N+\ell\), it is
\(1-(k-N+\ell)/k=(N-\ell)/k\).

Each coefficient of \(x^\ell\) in \(C^{-k/m}\) is weighted homogeneous of weight \(\ell\), assigning weight \(j-m\) to \(u_j/a\). This finite weighted structure, rather than a nonsingular Jacobian, drives the proof.

## Reduction to one base character

It suffices to prove the theorem for one Laurent variable \(s\). Indeed, choose integer weights \(v_1,\ldots,v_d\) and substitute

\[
X_i=s^{v_i}.
\]

The weights can avoid the finitely many hyperplanes that would identify two distinct exponents appearing in the coefficients, or send a nonzero exponent to zero. Hence any alleged nonconstancy is preserved. The substitution commutes with the involution, preserves the endpoints and all moment identities, and commutes with the finite coefficient extractions in (2).

We therefore write \(u_j\in\mathbb C[s^{\pm1}]\). The cases with no interior coefficient are immediate.

## The valuation diamond

Define

\[
\sigma_+
=\max\left(0,\max_{m<j<N}
\frac{\deg_su_j}{j-m}\right),
\qquad
\sigma_-
=\max\left(0,\max_{m<j<N}
\frac{\deg_su_j^*}{j-m}\right).
\tag{3}
\]

Zero coefficients are omitted from the maxima. The fixed endpoints have degree zero.

Weighted homogeneity in (2) implies

\[
\deg_su_j^*\le \sigma_+(N-j).
\]

Its conjugate gives

\[
\deg_su_j\le \sigma_-(N-j).
\]

Together with (3), every exponent \(q\) appearing in \(u_j\) satisfies

\[
\boxed{
\begin{aligned}
q&\le\min\{\sigma_+(j-m),\,\sigma_-(N-j)\},\\
-q&\le\min\{\sigma_-(j-m),\,\sigma_+(N-j)\}.
\end{aligned}}
\tag{4}
\]

If either slope is zero, these bounds force both slopes to be zero and every exponent to be zero. Assume instead that the family is nonconstant. Then both slopes are positive. Invert \(s\) if necessary so that \(\sigma_+\ge\sigma_->0\), and put

\[
r=\frac{n\sigma_-}{\sigma_++\sigma_-}\le\frac n2,
\qquad d=\lfloor r\rfloor.
\tag{5}
\]

Retain in \(C\) precisely the terms whose \(s\)-degree equals \(\sigma_+\) times their \(x\)-degree. Their coefficients form a polynomial

\[
C_+(x)=1+\sum_j\gamma_jx^j.
\]

The maximum in (3) is attained, so \(C_+\) is nonconstant. If \(\gamma_j\ne0\), the two bounds for the corresponding coefficient give

\[
\sigma_+j\le\sigma_-(n-j),
\]

and therefore

\[
\deg C_+\le d.
\tag{6}
\]

All tied active terms are retained in \(C_+\); no uniqueness assumption on leading coefficients is made.

## The forbidden coefficient gap

Consider \(s\)-degree \(\sigma_+\ell\) in (2). Every lower moment \(k<N\) has coefficient weight \(k-N+\ell<\ell\), so it contributes only strictly lower \(s\)-degree. The contribution at this degree comes solely from the top moment:

\[
\bar b\left(1-\frac{\ell}{N}\right)
[x^\ell]C_+(x)^{-N/m}.
\tag{7}
\]

For \(r<\ell\le n\), the other side of the diamond gives

\[
\deg_su_{N-\ell}^*
\le\sigma_-(n-\ell)
<\sigma_+\ell.
\]

Since \(\ell\le n=N-m<N\), the scalar factor in (7) is nonzero. Hence

\[
[x^\ell]C_+^{-N/m}=0,
\qquad d<\ell\le n.
\tag{8}
\]

If \(\sigma_+\ell\) is not an integer, the same coefficient vanishes automatically: every monomial formed from active terms has integral \(s\)-degree, equal to \(\sigma_+\ell\).

Put \(p=N/m>0\), and let \(D(x)\) be the degree-\(d\) Taylor truncation of \(C_+^{-p}\). Equations (6)–(8) yield

\[
C_+^{-p}=D+O(x^{n+1}),
\qquad
\deg C_+,\deg D\le d\le n/2.
\]

Differentiate and use the exact differential equation for \(C_+^{-p}\):

\[
C_+D'+pC_+'D=O(x^n).
\tag{9}
\]

The left side is a polynomial of degree at most \(2d-1\le n-1\), so it vanishes identically. But if \(R=\deg C_+>0\) and \(S=\deg D\ge0\), its leading coefficient is the product of the two leading coefficients multiplied by

\[
S+pR>0.
\]

This is impossible. The presumed nonconstant Laurent family does not exist, proving the theorem.

## Application to the singular carrier recursion

Return to the one-sided block

\[
h=h_0+\sum_{r=m}^{N}u_r(z_2,z_3)t^r
\]

from the carrier note, with no positive first carrier in \(f\). Balance gives the integer and local fractional moment identities there.

The highest fractional moment first yields the globally Laurent product

\[
u_m^N\bar u_N^{\,m}
\]

independent of \(z_2\). Laurent units then give

\[
u_m=A(z_3)\chi_{\rho_m}(z_2),\qquad
u_N=B(z_3)\chi_{\rho_N}(z_2),\qquad
N\rho_m=m\rho_N.
\tag{10}
\]

After a rational coherent rephasing and finite cover, both endpoints are independent of \(z_2\). For generic fixed \(z_3\), they are nonzero, and all fractional moments are smooth periodic and independent of \(z_2\), as established by the endpoint-first argument. The theorem applies and makes every rephased interior coefficient independent of \(z_2\).

Returning to the original carriers, there are Laurent functions \(U_r(z_3)\) and a rational character \(\rho=\rho_m/m\) such that

\[
\boxed{
u_r(z_2,z_3)=U_r(z_3)\chi_{r\rho}(z_2)
\quad\text{for every }r.
}
\tag{11}
\]

The conclusion extends across exceptional \(z_3\) values by Laurent identity. If an interior coefficient had nontrivial transverse dependence, one could specialize at a generic real-torus \(z_3\) where that coefficient and both endpoints are nonzero, contradicting the theorem.

## Reduction to the excluded zero-carrier branch

Let \(\partial_1t=at\), and write

\[
\partial_2\chi_\rho=b\,\chi_\rho,\qquad
c=b/a\in\mathbb Q(i).
\]

Equation (11) means the positive part of \(h\) is a function of the combined character
\(t\chi_\rho(z_2)\) and of \(z_3\). The first balance equation gives

\[
g=g_0-\bar c\,(h-h_0).
\tag{12}
\]

Use the rational holomorphic coordinate shear

\[
z_1'=z_1+cz_2,\qquad z_2'=z_2,\qquad z_3'=z_3,
\]

and the corresponding constant row shear

\[
L'=(I+\bar cE_{12})L.
\]

It preserves the triangular form and gives

\[
f'=f+\bar c,\qquad
g'=g+\bar c h=g_0+\bar c h_0,\qquad
h'=h.
\]

Thus \(\partial_{z_1'}g'=0\). After a finite isogeny, the rational shear gives a product torus, and the complete \(\partial_1g=0\) exclusion in [the face note](triangular-face.md) applies.

**Consequently, the entire one-sided cyclic carrier branch with no positive \(f\)-carrier contains no nonflat full Chern-system solution at positive coupling.**

This closes the singular moment-fiber gap in that branch. It does not close the other branch, where a positive \(f\)-carrier forces constant mean velocities but leaves interior transport, or the general two-dimensional first-carrier polygons with characteristic-slope blocks.

## Scope of the result

The proof establishes rigidity of Laurent parameter families, including families lying in singular moment fibers. It does not claim unrestricted smooth-fiber finiteness. In particular, properness of the real moment map from the norm constraint is not being used as a substitute for a finite-fiber proof.

No numerical optimization, new seed construction, or commit was performed.
