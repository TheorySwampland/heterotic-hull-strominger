# Triangular carrier reduction

The support constraints do not yet yield a global character-gauge normal form. This batch uses them in two connected ways: an outer polygon phase argument that is unaffected by interior linear cancellations, and an exact transport/moment reduction for a one-sided carrier block. The latter fixes the extreme transverse carriers even at singular moment configurations, but the interior coefficient recursion has not been closed. No general complex exclusion or new balanced family escaping the known obstructions has been obtained.

## Setting

The subsequent [Laurent moment theorem](triangular-moment.md) closes the interior coefficient recursion in the opposite-side-\(f\) branch below, including its singular Laurent families. It forces coherent characters and excludes that entire branch. The boundary characteristic-slope blocks and the positive-\(f\) transport branch remain unresolved.

Use the triangular Laurent variables and the full Chern system in [the global note](triangular-global.md). For a full frequency \(p\), write

\[
\partial_j\chi_p=a_j(p)\chi_p.
\]

The joint support of \(g,h\) is denoted by \(S\). The following two established facts from [the face note](triangular-face.md) are used:

* In every direction \(N\) in the first frequency plane, the width of \(f\) is at most the width of \(\operatorname{conv}(\{0\}\cup S)\).
* If the joint support is strictly on one side of zero in such a direction, a full solution cannot have \(f\) straddling zero.

No assumption that a corrected pluriclosed form is positive is used.

## A boundary phase constraint

The following argument concerns a whole polygon, rather than an isolated generic edge. Assume that the projection \(Q\) of \(S\) onto the \((x_1,y_1)\)-frequency plane is a two-dimensional centrally symmetric polygon. Assume each boundary vertex lifts to exactly one full frequency \(p\), that the opposite vertex lifts to \(-p\), and that no further supported frequency projects to an open boundary edge. Interior modes are unrestricted.

Set

\[
a_p=a_1(p),\qquad
C_p=\frac{h_p}{\bar h_{-p}},\qquad
R_p=a_pC_p.
\tag{1}
\]

These numbers are nonzero. Boundary vertices have a nonzero first carrier, and the first balance equation forces the \(h\)-coefficient to be nonzero there. At antipodal vertices,

\[
C_{-p}=\frac1{\bar C_p},
\qquad
\frac{R_{-p}}{R_p}=-\frac1{|C_p|^2}<0.
\tag{2}
\]

Consider adjacent vertices \(p,q\), and put

\[
a=a_p,\quad b=a_q,\qquad
\Delta=a_1(p)a_2(q)-a_2(p)a_1(q).
\]

For the quadratic transport term

\[
\mathcal T=\bar g\,\partial_1h+\bar h\,\partial_2h,
\]

the two edge coefficients are exactly

\[
\mathcal T_{p+q}
=h_ph_q\Delta
\left(\frac1{aC_p}-\frac1{bC_q}\right),
\tag{3}
\]

\[
\mathcal T_{-p-q}
=\bar h_p\bar h_q\Delta
\left(\frac1{b\bar C_p}-\frac1{a\bar C_q}\right).
\tag{4}
\]

To derive them, use the first balance equation in the form

\[
g_k=-\frac{\bar a_2(k)}{\bar a_1(k)}h_k.
\]

At \(p+q\), the contributing pairs are \((p,-q)\) and \((q,-p)\); the negative output has the opposite two pairs. There are no hidden interior contributions. If \(N\) is the outward normal to the edge \([p,q]\), its top degree is \(A>0\), its bottom degree is \(-A\), and the output \(p+q\) has degree \(2A\). Every quadratic contributor must therefore lie on the corresponding extreme edges, where the hypotheses leave exactly those pairs. The linear term \(\partial_3h\) has degree at most \(A\).

If both (3) and (4) were nonzero, the second balance equation would generate \(f\)-modes at \(\pm(p+q)\), giving width at least \(4A\). The established width bound is \(2A\). Hence, whenever \(\Delta\ne0\), at least one coefficient vanishes. The alternatives give

\[
\frac{R_p}{R_q}=1
\quad\text{or}\quad
\frac{R_p}{R_q}=\frac{|a_p|^2}{|a_q|^2}.
\tag{5}
\]

Both are positive real. A boundary path from \(p\) to \(-p\) consisting entirely of edges with \(\Delta\ne0\) would therefore preserve the phase of \(R\), contradicting (2).

**Conclusion.** Under the stated boundary hypotheses, every antipodal boundary path of a balanced triangular Laurent metric must contain an edge with \(\Delta=0\).

In particular, a polygon whose every adjacent pair has different characteristic slope \(a_2/a_1\) is excluded by balance alone, regardless of its interior modes and their \(z_3\) derivatives. This also explains why a cancellation at one edge of the earlier whole-face example cannot be completed: another edge has incompatible phases.

The missing contraction step is genuine. An edge with \(\Delta=0\) has a shared characteristic slope, so its quadratic forcing vanishes without constraining \(R\). Such a block permits a phase jump. The present proof does not show that the jumps across different blocks agree, nor does it cover several full modes on a boundary vertex or edge.

## One-sided transport and the zero carrier

Consider a carrier block lying in one cyclic first-coordinate subgroup. Write \(t=\chi_p(z_1)\), with \(\partial_1t=at\), \(a\ne0\), and

\[
h=h_0+\sum_{r=m}^{N}u_r(z_2,z_3)t^r,\qquad m>0,
\tag{6}
\]

allowing missing intermediate coefficients. Assume the joint nonzero first carriers of \(g,h\) are positive orders in this subgroup. The support inclusion in the global note then puts \(f\) in the same first-coordinate subgroup. The mean \(h_0\) is constant by the general balance argument in the face note. The first balance equation fixes

\[
g=g_0+\sum_{r=m}^{N}\frac{\bar\partial_2u_r}{r\bar a}\,t^r.
\tag{7}
\]

The width bound gives \(\operatorname{width}(f)\le N\). If \(f\) has any positive first carrier, it cannot also have the carrier \(-N\). At the upper \(h\)-carrier, no difference of two nonzero positive orders reaches \(N\). Thus the second balance equation gives the homogeneous transport equation

\[
\left(\partial_3+\bar h_0\partial_2\right)u_N
+Na\,\bar g_0u_N=0.
\tag{8}
\]

The derivation on the left has constant coefficients. Since \(u_N\ne0\) is Laurent, (8) forces \(g_0\) constant: a logarithmic derivative \(Du_N/u_N\) can be Laurent only when it is constant. Differentiation does not enlarge a Newton polytope, whereas multiplication by a nonconstant Laurent polynomial does.

Thus the branch with a positive \(f\)-carrier has constant mean velocities \(g_0,h_0\). The other branch has no positive \(f\)-carrier and leads to the moment system below. This is a dichotomy for the carrier block (6), not a reduction of every two-dimensional projected polygon to a cyclic subgroup.

## A finite transport-module lemma

The same idea can absorb interior linear cancellations when their support is controlled. Let \(D\) have constant coefficients and suppose finitely many nonzero Laurent functions satisfy

\[
Du_j+a_jVu_j=w_j,\qquad a_j\ne0.
\tag{9}
\]

Let \(P\) be the joint Newton polytope of the \(u_j\). If every \(w_j\) is supported in \(P\), then \(V\) is constant.

Indeed, if \(V\) is nonconstant, choose a generic direction in which it has positive growth. Choose an amplitude \(u_j\) attaining the exposed maximum of \(P\). The nonzero product \(Vu_j\) then grows strictly faster than both \(Du_j\) and \(w_j\), which contradicts (9).

For the full triangular equations, the unresolved hypothesis is precisely the support of the forcing supplied by the \(f\)-carriers. The first-coordinate width bound does not by itself prevent this forcing from extending farther in the transverse variables than the \(h\)-amplitudes. The lemma therefore cannot yet be applied as a blanket constancy theorem for \(g_0\).

## Exact moments on the opposite-side branch

Suppose now that \(f\) has no positive first carrier in (6). To avoid confusing the upper order \(N\) with an operator, write

\[
\mathcal N=t\frac{\partial}{\partial t},\qquad
H(t)=\sum_{r=m}^{N}u_rt^r,\qquad
F(t)=\sum_{r=m}^{N}\frac{u_r}{r}t^r,
\qquad H=\mathcal NF.
\]

Here \(H(t)\) is the positive-carrier part of the scalar entry \(h\), not the balanced matrix. Let \(D=\partial_2\), and let conjugation reverse the \(t\)-powers. The quadratic transport among positive carriers is

\[
Q=(D\bar F)\mathcal NH-(\mathcal N\bar F)DH.
\tag{10}
\]

The other terms in the second balance equation have only nonnegative first powers. Since \(f\) has no positive power, \(\partial_1\bar f\) has no negative power either. Therefore \(Q\) has no negative power. Its zero coefficient vanishes by the zero-carrier balance equation; equivalently,

\[
D\sum_r|u_r|^2=0.
\]

Thus \(Q\) has strictly positive powers of \(t\).

Define

\[
M_k=\operatorname{CT}\left(H^k\bar H\right),\qquad k\ge1,
\]

where \(\operatorname{CT}\) denotes the constant Laurent coefficient in \(t\). The exact identity is

\[
\boxed{
DM_k
=k\,\operatorname{CT}\left(H^{k-1}Q\right)=0.
}
\tag{11}
\]

To see this, use the bracket

\[
\{A,B\}=(\mathcal NA)DB-(\mathcal NB)DA.
\]

Then \(\{H^k,\bar F\}=kH^{k-1}Q\). Constant-term integration by parts for \(\mathcal N\), together with \(\mathcal N\bar F=-\bar H\), gives (11). Periodicity makes every ordinary integer moment independent of \(z_2\). In particular \(M_1=\sum_r|u_r|^2\) is a positive constant along that elliptic factor.

These conserved quantities are derived directly from balance. No dispersionless-flow or harmonic-moment classification is being assumed.

## Extreme transverse carriers are coherent

The ordinary moments can miss lacunary resonances. On an open set where \(u_m\ne0\), choose a local formal branch of \(H^{1/m}\). For \(k\ge m\), the same constant-term identity gives

\[
D\,\operatorname{CT}\left(H^{k/m}\bar H\right)=0,
\tag{12}
\]

because \(H^{k/m-1}\) has nonnegative powers.

These fractional moments must not initially be treated as globally smooth: lower ones can have poles at \(u_m=0\). The highest one avoids that issue:

\[
\operatorname{CT}\left(H^{N/m}\bar H\right)
=u_m^{N/m}\bar u_N.
\]

Raising it to the \(m\)-th power gives the globally Laurent identity

\[
D\left(u_m^N\bar u_N^{\,m}\right)=0.
\tag{13}
\]

The product is nonzero in the Laurent ring and independent of \(z_2\). Over the fraction field of the \(z_3\) Laurent variables, it is a unit in the two \(z_2\) Laurent variables. Therefore both factors are units:

\[
u_m=A(z_3)\chi_{\rho_m}(z_2),\qquad
u_N=B(z_3)\chi_{\rho_N}(z_2),
\qquad
N\rho_m=m\rho_N.
\tag{14}
\]

Thus the extreme amplitudes have coherent transverse characters, with no regular-Jacobian assumption.

After a rational coherent rephasing of the carrier and a finite cover, both endpoint coefficients are independent of \(z_2\). For generic fixed \(z_3\), the lower endpoint is then nonzero throughout the \(z_2\)-torus. The remaining fractional moments become smooth periodic functions after choosing the root on a finite cover, so they too are independent of \(z_2\). This endpoint-first order is necessary to avoid an unjustified assertion across zeros of \(u_m\).

## The remaining coefficient recursion

After fixing the endpoint characters, normalize

\[
H=a\,t^mC(t),\qquad C(0)=1,\qquad
P(t)=tC(t)^{1/m},
\]

where \(a=u_m\) is independent of \(z_2\). Set

\[
c_k=\operatorname{CT}(P^k\bar H),\qquad m\le k\le N.
\]

These moments are independent of \(z_2\) on the generic stratum above. There is an exact reconstruction identity

\[
\boxed{
\bar H=
\left[
\sum_{k=m}^{N}c_k\,\frac{tP'}{P^{k+1}}
\right]_{\text{orders }-N,\ldots,-m}.
}
\tag{15}
\]

It follows from residue invariance:

\[
\operatorname{CT}\left(P^j\frac{tP'}{P^{k+1}}\right)
=\operatorname{Res}_{t=0}P^{j-k-1}P'\,dt
=\delta_{jk}.
\]

The finite triangular coefficient system is invertible for the indicated negative powers, proving (15). It expresses upper conjugate coefficients recursively through lower coefficients and constant moments.

What has not been proved is that (15), its conjugate, and the positive norm \(M_1\) permit only coherent-phase Laurent families in arbitrary degree. The leading homogeneous recursion has nontrivial complex cancellations in higher degree. Neither generic dimension counting nor a nonsingular moment-map Jacobian would settle the possible singular coefficient families. The remaining step must use the conjugate recursion or another differential identity from the full system.

## Remaining global obstruction

The polygon argument controls exterior edges even in the presence of unrestricted interior linear derivatives. It stops at characteristic-slope blocks and multi-mode boundary faces. The transport/moment argument controls mean velocities in one branch and the extreme transverse carriers in the other. It stops at transverse forcing enlargement and the interior coefficient recursion.

These gaps prevent concluding that the full Laurent support has one common character gauge. No actual balanced family escaping the existing exclusions emerged from the remaining algebra, and no optimization or commit was performed.
