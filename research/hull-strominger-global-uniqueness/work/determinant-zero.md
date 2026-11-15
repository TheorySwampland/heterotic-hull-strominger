# Determinant zero obstruction for Laurent metrics

A finite Fourier balanced matrix has a necessary algebraic condition at the complex zeros of its determinant. The condition is not automatic from positivity, conformal balance, constant trace, or a rotating-projector representation. It can exclude a proposed metric without solving for the coupling. This is an exploration derivation awaiting separate review; it does not exclude the entire eight-ray family in [six-coordinate search](torus-six.md).

The singularity here is a **zero of \(\det H\)** for a regular Laurent matrix \(H\). It differs from the pole of a meromorphic rank-one profile considered in [meromorphic pole](meromorphic-pole.md).

## Laurent continuation

Work on the square complex three torus with \(z_j=x_j+iy_j\). Suppose the Hermitian matrix \(H(x,y)\) has finite Fourier support and is positive on the real torus. Put

\[
G=\operatorname{adj}H,\qquad
\omega=iG_{a\bar b}\,dz_a\wedge d\bar z_b,
\qquad h=G^T.
\]

The matrix \(h\) is the physical tangent Hermitian metric in the column-vector convention of [complex torus search](torus-complex.md). All endomorphism products below include the exterior product of their form factors.

Introduce Laurent variables \(X_j=e^{ix_j}\), \(Y_j=e^{iy_j}\). The entries of \(H\) and \(G\) belong to

\[
\mathcal L=\mathbb C[X_1^{\pm1},X_2^{\pm1},X_3^{\pm1},
Y_1^{\pm1},Y_2^{\pm1},Y_3^{\pm1}].
\]

Both \(\partial\) and \(\bar\partial\) act by constant combinations of Euler derivations on this ring. The Chern curvature coefficients are rational Laurent functions. Positivity on the real torus implies that \(d=\det H\) is not identically zero and has no zero on that real slice.

Any anomaly identity on the real torus extends, after clearing denominators, to a Laurent-polynomial identity. The complex determinant divisors used below lie in this complexification \((\mathbb C^*)^6\); they are not asserted to be complex subvarieties of the physical torus.

## Exact global numerator

Set

\[
d=\det H,\qquad M=(\operatorname{adj}H)\partial H,
\qquad \beta=\bar\partial d.
\]

Then

\[
A_H=H^{-1}\partial H=d^{-1}M,
\qquad \operatorname{Tr}M=\partial d,
\]

and

\[
R_H=d^{-1}\bar\partial M-d^{-2}\beta\wedge M.
\]

For the physical tangent metric,

\[
\Gamma_h=\operatorname{Tr}(A_H)I-A_H^T,
\qquad
R_h=\operatorname{Tr}(R_H)I-R_H^T.
\]

Since the rank is three,

\[
\operatorname{Tr}R_h^2
=\operatorname{Tr}R_H^2+(\operatorname{Tr}R_H)^2.
\tag{1}
\]

The nominal fourth-order denominator cancels: every such term repeats the scalar one-form \(\beta\). Direct expansion of (1) gives the exact identity

\[
\boxed{\quad
\operatorname{Tr}R_h^2=\frac{\mathcal N}{d^3},
\quad}
\tag{2}
\]

where the Laurent-polynomial \((2,2)\)-form numerator is

\[
\begin{aligned}
\mathcal N={}&d\left[
\operatorname{Tr}\bigl((\bar\partial M)^2\bigr)
+(\bar\partial\partial d)^2\right]\\
&-2\bar\partial d\wedge\left[
\operatorname{Tr}(M\wedge\bar\partial M)
+\partial d\wedge\bar\partial\partial d\right].
\end{aligned}
\tag{3}
\]

The torus gauge bundle in the research problem is the normalized trivial line, so its curvature vanishes. Because \(i\partial\bar\partial\omega\) has Laurent-polynomial coefficients, a solution at any nonzero coupling must satisfy

\[
d^3\,i\partial\bar\partial\omega=\alpha'\mathcal N.
\]

Consequently **every coefficient of \(\mathcal N\) must be divisible by \(d^3\) in \(\mathcal L\)**. This is a necessary algebraic condition, including cancellations of all determinant poles. It is not sufficient for anomaly: after cancellation, the resulting polynomial still has to equal \(i\partial\bar\partial\omega/\alpha'\) for one common positive coupling.

When \(d\) is constant, this pole condition is vacuous. Unimodular Laurent matrices therefore constitute a distinct possible escape, rather than a family ruled out by this argument.

## Local cubic pole test

At a simple determinant zero where a two-dimensional block remains invertible, write

\[
H=\begin{pmatrix}a&b\\c&D\end{pmatrix},
\qquad
s=a-bD^{-1}c,
\qquad \det D\ne0.
\]

The continued blocks need not be conjugates off the real slice. Define a column of functions and a row of \((1,0)\)-forms by

\[
p=\binom{1}{-D^{-1}c},
\qquad
r=\left(\partial a-bD^{-1}\partial c,
\ \partial b-bD^{-1}\partial D\right).
\]

Block inversion gives

\[
A_H=s^{-1}P+A_0,
\qquad P=pr,
\qquad rp=\partial s,
\]

where \(A_0\) is regular. Let \(\alpha=\partial s\), \(\beta=\bar\partial s\), and \(Q=\bar\partial P\). Then

\[
R_H=-s^{-2}\beta\wedge P+s^{-1}Q+R_0.
\]

The fourth-order pole again vanishes. The third-order coefficient of (1) is

\[
-2\beta\wedge\left[
\operatorname{Tr}(P\wedge\bar\partial P)
+\alpha\wedge\bar\partial\alpha\right].
\]

Using \(P=pr\) and \(rp=\alpha\),

\[
\operatorname{Tr}(P\wedge\bar\partial P)
=\alpha\wedge\bar\partial\alpha
+2\alpha\wedge r\wedge\bar\partial p,
\]

while \((\bar\partial r)p=\bar\partial\alpha+r\wedge\bar\partial p\). Therefore the cubic coefficient simplifies to

\[
\boxed{\quad
C_{-3}=-4\,\bar\partial s\wedge\partial s
\wedge\bigl((\bar\partial r)p\bigr).
\quad}
\tag{4}
\]

If (4) is nonzero at a point of \(s=0\), \(\operatorname{Tr}R_h^2\) has a genuine cubic pole there. The polynomial left side of anomaly cannot match it. Vanishing of (4) is only a first local test; second- or first-order poles may remain.

## A positive balanced six-coordinate example

The cubic coefficient does not vanish automatically under the geometric constraints used in the search. Let

\[
f_j=\frac{\cos x_j+\cos y_j}{8},
\qquad
H=\operatorname{diag}(1+f_2+f_3,
1+f_1-f_3,
1-f_1-f_2).
\tag{5}
\]

On the real torus, \(|f_j|\leq1/4\), so \(H\geq\tfrac12I\) and \(\operatorname{Tr}H=3\). Each diagonal entry is independent of its own elliptic coordinate, which proves conformal balance. The coefficients depend on all six real coordinates.

This also has a positive rotating-projector representation. For a cosine contributing \((\cos\theta)(e_pe_p^T-e_qe_q^T)/8\), take

\[
u=(e_p+e_q)/\sqrt2,\qquad v=(e_p-e_q)/\sqrt2
\]

and use the two terms \((u+e^{i\theta}v)(u+e^{i\theta}v)^*/16\) and \((u+e^{-i\theta}v)(u+e^{-i\theta}v)^*/16\). Their sum has the desired cosine coefficient and constant part \((e_pe_p^T+e_qe_q^T)/8\). Applying this to the six cosines in (5), and adding \(\tfrac12I\), gives (5) exactly. All vectors are transverse to their corresponding phase covectors. Thus positivity, balance, constant trace, and rotating Gram structure are simultaneously present.

In the complexified variables, take \(f_1=0\), \(y_2=y_3=\pi/2\), and

\[
x_2=x_3=\pi-i\operatorname{arcosh}4.
\]

Then \(f_2=f_3=-1/2\). The first diagonal entry \(s=1+f_2+f_3\) vanishes simply, while the other entries equal \(3/2\). Since the matrix is diagonal, (4) is

\[
C_{-3}=-4\bar\partial s\wedge\partial s\wedge\bar\partial\partial s
=4(i\partial s\wedge\bar\partial s)\wedge(i\partial\bar\partial s).
\]

Put \(E_j=i\,dz_j\wedge d\bar z_j\). At this point,

\[
i\partial\bar\partial s=\frac18(E_2+E_3),
\]

and each diagonal coefficient of \(i\partial s\wedge\bar\partial s\) in directions two and three is \(-7/128\). Its mixed coefficients do not contribute to the displayed wedge. Hence

\[
\boxed{\quad C_{-3}=-\frac7{128}E_2\wedge E_3\ne0.\quad}
\]

Thus (5) cannot solve the anomaly equation at any nonzero coupling, despite all its positive balanced properties.

## Scope for the current search

The example has repeated paired frequencies and does not prove that every distinct-ray rotating family is excluded. For a candidate in the current eight-ray family, one would still have to find an appropriate determinant divisor and establish a nonzero coefficient in (4), or check failure of the global divisibility condition (3). Conversely, cancellation of all determinant poles would only remove this obstruction; it would not establish a solution.

No numerical pole sampling or new optimization was used in this note. The condition is intended as an algebraic restriction on exact finite Fourier seeds, separate from the sampled real-domain residual used by the numerical search.
