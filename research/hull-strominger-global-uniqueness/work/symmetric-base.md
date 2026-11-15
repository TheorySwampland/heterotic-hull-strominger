# Symmetric K3 base-class test

Date: 2026-11-15. The Fermat quartic reduces the harmonic normalization problem to seven moments and supplies two distinct Ricci-flat metrics that coincide along a curve. The full harmonic restriction kernel along that curve drops from dimension seven to at most six under a nonzero class deformation. Completing this restriction calculation would give an actual nonreference normalization pair by a smoothing and implicit-function argument. It is not completed here. A separate local calculation shows why symmetry does not supply a uniform one-sided separator near the curve. These are exploration derivations awaiting separate review.

## Symmetric family

The subsequent [base-pair construction](base-pair.md) uses all coordinate sign changes to reduce normalization to one primitive moment and produce actual nonreference pairs with one fixed reference. It also proves full restriction injectivity on the union of four coordinate curves. Thus the single-curve Green calculation below remains open, but is no longer needed to settle normalization-only feasibility.

Use the Fermat K3, order-four automorphism, and fixed genus-three curve from [base class](base-class.md):

\[
S=\{x_0^4+x_1^4+x_2^4+x_3^4=0\},\qquad
\sigma[x_0:x_1:x_2:x_3]=[ix_0:x_1:x_2:x_3],
\qquad \Sigma=\{x_0=0\}\cap S.
\]

Let \(\bar\kappa\) be the Ricci-flat metric in the hyperplane class, with its original complex structure. Denote by \(V_-\) the seven-dimensional real space of primitive harmonic forms satisfying \(\sigma^*\eta=-\eta\). Every element of \(V_-\) vanishes as an ambient two-form at every point of \(\Sigma\).

Fix nonzero \(\eta\in V_-\), normalized by

\[
-\int_S\eta^2=\int_S\bar\kappa^2=:V.
\]

For small real \(t\), let \(\kappa_t\) be the Ricci-flat Kähler representative of

\[
[\kappa_t]=\sqrt{1+t^2}[\bar\kappa]+t[\eta],
\qquad \kappa_t^2=\bar\kappa^2.
\tag{1}
\]

Calabi–Yau uniqueness gives

\[
\boxed{\quad \sigma^*\kappa_t=\kappa_{-t},\qquad
(\sigma^2)^*\kappa_t=\kappa_t.\quad}
\tag{2}
\]

The metric and its harmonic representatives depend smoothly on \(t\). No claim that these metrics solve anomaly is made.

## Seven remaining moments

For the original reference \(\bar\kappa\), consider

\[
H_{\bar\kappa}(a\kappa_t)=\bar\kappa,\qquad a>0.
\tag{3}
\]

If a weight satisfies (3), then so does
\(\tfrac12(a+a\circ\sigma^2)\). Indeed, \(\sigma^2\) preserves both metrics and commutes with the reference harmonic projection. Therefore it suffices to consider \(\sigma^2\)-invariant weights.

The reference primitive harmonic space splits into the seven-dimensional \(V_-\), on which \(\sigma^2\) acts as \(+1\), and a twelve-dimensional real space on which it acts as \(-1\). For an invariant weight, the twelve latter moments vanish automatically by changing variables under \(\sigma^2\). Thus (3) reduces to the trace moment and

\[
\int_Sa\kappa_t\wedge\xi=0
\qquad\text{for all }\xi\in V_-.
\tag{4}
\]

At points of \(\Sigma\), the entire primitive pairing map for the original reference is zero. For \(V_-\) this follows from pointwise vanishing. The other twelve harmonic forms have only mixed normal–tangent components there, whereas \(\kappa_t\) is block diagonal by \(\sigma^2\)-invariance. Their wedges with \(\kappa_t\) vanish as well.

Consequently zero lies in the convex hull of the pairing map. This only gives a positive measure supported on the curve, not a strictly positive smooth density. The relative-interior requirement from [base class](base-class.md) remains essential.

## Local sign near the fixed curve

Choose equivariant holomorphic coordinates \((w,z)\), normal and tangent to \(\Sigma\), so that

\[
\Sigma=\{w=0\},\qquad \sigma(w,z)=(iw,z).
\]

The eigenvalue condition on \(\eta\) gives

\[
\eta_{w\bar w},\ \eta_{z\bar z}=O(|w|^2),
\qquad
\eta_{w\bar z}=wB(z,\bar z)+O(|w|^3).
\tag{5}
\]

The possible linear \(\bar w\) term in the mixed component is excluded by the order-four character. Smoothness gives uniform versions on compact coordinate patches.

Write

\[
\kappa_t=\bar\kappa+t\eta+t^2E_t.
\]

The remainder is uniformly smooth for small \(t\). It is \(\sigma^2\)-invariant, so its diagonal components are \(O(1)\) and its mixed component is \(O(|w|)\). Consequently

\[
|E_t\wedge\eta|\leq C|w|^2dV_{\bar\kappa}.
\tag{6}
\]

On a compact part of \(\Sigma\) where \(B\ne0\), equation (5) gives
\(|\eta|^2\geq c|w|^2\) in a sufficiently small tubular neighborhood. Hence

\[
\kappa_t\wedge\eta
=-t|\eta|^2dV_{\bar\kappa}+t^2E_t\wedge\eta<0
\tag{7}
\]

for small \(t>0\), away from the curve. The sign is reversed for small \(t<0\). This is a genuine local separator on the nondegenerate part of the normal jet.

The normal coefficient cannot be nonzero everywhere. Under equivariant coordinate changes \(w'=g(z)w+\cdots\), \(z'=h(z)+\cdots\), equation (5) gives

\[
B'=\frac{B}{g^2\bar h'}.
\]

Thus the first normal jet is a section of

\[
N_{\Sigma/S}^{*\,\otimes2}\otimes\overline{K_\Sigma}.
\]

Adjunction on K3 gives \(N_{\Sigma/S}\cong K_\Sigma\). Since \(\Sigma\) has genus three, this smooth complex line bundle has degree

\[
-2\deg K_\Sigma-\deg K_\Sigma=-12.
\tag{8}
\]

A nowhere-zero section would trivialize the line bundle. Therefore \(B\) has zeros, unless it vanishes identically. The estimate leading to (7) cannot automatically cover the whole fixed curve.

## Exact local sign reversal

Symmetry and local Ricci flatness do not control what happens at a zero of \(B\). On a neighborhood of the origin in \(\mathbb C^2\), fix \(c>0\) and define

\[
F_t(w,z)=
\left(
\frac{e^{ct^2}w}{\sqrt{1-2tw^2}},
\ e^{-ct^2}z(1-2tw^2)^{3/2}
\right),
\qquad
\kappa_t=F_t^*\kappa_{\rm flat}.
\tag{9}
\]

Take local holomorphic branches for small \(t,w\). The Jacobian is triangular and

\[
\frac{\partial F_t^1}{\partial w}
=e^{ct^2}(1-2tw^2)^{-3/2},\qquad
\frac{\partial F_t^2}{\partial z}
=e^{-ct^2}(1-2tw^2)^{3/2},
\]

so \(\det DF_t=1\). Thus these are exactly Ricci-flat Kähler metrics of the same volume. Also

\[
F_t\circ\sigma=\operatorname{diag}(i,1)F_{-t},
\]

which gives precisely (2).

Their first variation has

\[
\eta_{w\bar w}=6\operatorname{Re}(w^2),\qquad
\eta_{z\bar z}=-6\operatorname{Re}(w^2),\qquad
\eta_{w\bar z}=-6zw.
\]

Thus \(B=-6z\). On \(z=0\), put \(A=1-2tw^2\) and
\(E_w=i\,dw\wedge d\bar w\), \(E_z=i\,dz\wedge d\bar z\). Directly,

\[
\begin{aligned}
\kappa_t\wedge\eta
={}&6\operatorname{Re}(w^2)
\left(e^{-2ct^2}|A|^3-e^{2ct^2}|A|^{-3}\right)
E_w\wedge E_z.
\end{aligned}
\tag{10}
\]

For each fixed small nonzero \(t\), the factor in parentheses tends to a negative number as \(w\to0\). The real part of \(w^2\) has both signs arbitrarily near zero. Hence (10) changes sign in every neighborhood of the degenerate jet. The ratio of the second-order error to \(|\eta|^2\) grows like \(|w|^{-2}\) along suitable rays.

This is not a global K3 class deformation. It shows that the missing control at the forced zeros in (8) cannot follow from the local volume equation and order-four symmetry alone.

## Coinciding nonreference metrics

The actual global metrics in (1) have another useful property:

\[
\boxed{\quad
\kappa_t(x)=\kappa_{-t}(x)
\quad\text{as ambient two-forms for every }x\in\Sigma.
\quad}
\tag{11}
\]

At a fixed point of \(\sigma^2\), its derivative is \(\operatorname{diag}(-1,1)\); invariance therefore removes mixed metric components. The derivative of \(\sigma\), namely \(\operatorname{diag}(i,1)\), preserves every remaining block-diagonal Hermitian form. Combining this with (2) proves (11).

For \(t\ne0\), the two forms are distinct globally because their classes differ by \(2t[\eta]\). This is an actual pair of distinct equal-volume Ricci-flat metrics agreeing along a curve, not merely the local model (9).

## Harmonic restriction kernel

Let \(\mathcal H_t\) be the real space of \(\kappa_t\)-harmonic primitive \((1,1)\)-forms. Consider ambient evaluation, including normal and mixed components:

\[
\mathcal R_t:\mathcal H_t\longrightarrow
C^\infty(\Sigma,\Lambda^2T^*S|_\Sigma).
\tag{12}
\]

This is stronger than pulling a two-form back to the tangent bundle of the curve.

At \(t=0\), its kernel is exactly \(V_-\), hence has dimension seven. The inclusion of \(V_-\) in the kernel was established above. To show that the other twelve dimensions restrict injectively, complexify and take the \(\sigma=i\) eigenspace of primitive harmonic \((1,1)\)-forms. It has dimension six, since the full \(i\)-eigenspace in \(H^2\) has dimension seven and contains the holomorphic two-form.

Contraction with \(\Omega^{-1}\) identifies such a form with a \(\sigma\)-invariant harmonic Beltrami differential. If the form vanishes ambiently on \(\Sigma\), this differential is zero there, so the induced infinitesimal complex-structure deformation of the fixed curve is trivial.

The \(\sigma\)-equivariant K3 deformations in question are exactly the cyclic quartic deformations
\(x_0^4+f_4(x_1,x_2,x_3)=0\). One can see this infinitesimally without relying on a coarse moduli quotient: the invariant hyperplane class stays of type \((1,1)\) and very ample, the order-four representation on its sections persists, and the invariant quartic polynomial has only the \(x_0^4\) and \(f_4\) terms. A smooth plane quartic is canonically embedded, so a trivial infinitesimal deformation of its abstract curve is a projectively trivial quartic deformation. The corresponding K3 deformation is therefore trivial as well. The cyclic-cover moduli identification is also described in [Artebani, introduction](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/BB3081687BD8FB53B7FED81E4D397E06/S0027763000009776a.pdf/compactification_of_3_via_k3_surfaces.pdf).

At the Fermat point, this infinitesimal map is especially explicit. Modulo coordinate changes, the invariant quartic variations have the six representatives
\[
x_1^2x_2^2,\quad x_1^2x_3^2,\quad x_2^2x_3^2,\quad
x_1^2x_2x_3,\quad x_1x_2^2x_3,\quad x_1x_2x_3^2.
\]
Terms divisible by some \(x_j^3\), including \(x_0^4\), are removed by the Jacobian ideal. The same six representatives describe the branch plane-quartic variations. Restriction to \(x_0=0\) is the identity on this quotient, proving the needed infinitesimal injectivity directly.

Thus the \(i\)-eigenform is zero; conjugation treats the \(-i\) sector. This proves the asserted twelve-dimensional injectivity. It persists for small \(t\), since harmonic representatives depend smoothly on the metric and injectivity can be detected by finitely many evaluation functionals.

For all small \(t\), the \(\sigma^2\)-invariant primitive sector has dimension seven and the anti-invariant sector dimension twelve. Along \(\Sigma\), their evaluations lie respectively in the diagonal and mixed fiber subspaces, so cancellation between the two sectors is impossible.

The radial derivative \(\dot\kappa_t\) is a nonzero invariant primitive harmonic form: it is closed and \(\kappa_t\wedge\dot\kappa_t=0\) follows from the fixed volume. Moreover,

\[
\int_\Sigma\dot\kappa_t
=\frac{t}{\sqrt{1+t^2}}\int_\Sigma\bar\kappa\ne0
\qquad(t\ne0),
\tag{13}
\]

because \(\eta\) vanishes on \(\Sigma\). Hence at least one of the seven invariant directions restricts nontrivially. Combining the two sectors gives the global bound

\[
\boxed{\quad
\dim\ker\mathcal R_t\leq6
\quad\text{for every sufficiently small }t\ne0.
\quad}
\tag{14}
\]

This does not yet establish full injectivity.

## The remaining Green restriction

The first lifting operator for the seven-dimensional kernel can be written explicitly. Put

\[
dV_0=\bar\kappa^2/2,\qquad
c_{\eta\xi}=\frac1V\int_S\langle\eta,\xi\rangle_{\bar\kappa}\,dV_0,
\qquad \xi\in V_-.
\]

Identify the invariant primitive harmonic spaces by choosing the \(\kappa_t\)-harmonic representative of the class

\[
[\xi]+\frac{t\,c_{\eta\xi}}{\sqrt{1+t^2}}[\bar\kappa].
\]

This class is orthogonal to \([\kappa_t]\). Differentiating the primitive condition at \(t=0\) gives

\[
\xi_t=\xi+t(c_{\eta\xi}\bar\kappa+D\chi_{\eta\xi})+O(t^2),
\]

\[
\Delta_{\bar\kappa}\chi_{\eta\xi}
=\langle\eta,\xi\rangle_{\bar\kappa}-2c_{\eta\xi},
\qquad \int_S\chi_{\eta\xi}\,dV_0=0.
\tag{15}
\]

The first restriction is therefore

\[
\boxed{\quad
T_\eta\xi
=c_{\eta\xi}\bar\kappa|_\Sigma+
D_\Sigma(\chi_{\eta\xi}|_\Sigma).
\quad}
\tag{16}
\]

For the invariant sector, the tangential component in (16) determines the full ambient value on \(\Sigma\): mixed components vanish and primitivity fixes the normal component.

Integrating (16) over \(\Sigma\) shows that \(T_\eta\xi=0\) implies \(c_{\eta\xi}=0\). Then (16) is zero precisely when \(\chi_{\eta\xi}|_\Sigma\) is constant. Thus the unresolved kernel is contained in the six-dimensional space \(\xi\perp_{L^2}\eta\).

If \(T_\eta\) were injective for some actual harmonic direction \(\eta\), then \(\mathcal R_t\) would be injective for all sufficiently small nonzero \(t\). The relevant finite-dimensional lower bound would persist under the \(O(t^2)\) remainder in (15). No proof of this Green-restriction injectivity is supplied here. The local example (9) explains why its answer needs global information.

## How full injectivity would give a positive weight

There is a direct route from full injectivity in (12) to an actual nonreference normalization pair; it does not require a regular zero of the metric difference.

Fix \(t\ne0\), set \(\kappa_*=\kappa_{-t}\), and suppose \(\mathcal R_t\) is injective. Choose finitely many points of \(\Sigma\) whose evaluations already detect every primitive harmonic form, and a probability measure \(\mu_0\) with positive weights at those points.

Let \(q\mapsto K(q)\) be local coordinates on the volume-normalized Ricci-flat Kähler classes near \(K(q_0)=\kappa_t\). Define

\[
J_\mu(q)
=\int_S\frac{\kappa_*\wedge K(q)}{\kappa_*^2}\,d\mu.
\tag{17}
\]

Pointwise arithmetic–geometric mean gives the integrand at least one. By (11), \(J_{\mu_0}(q_0)=1\), and its first derivative is zero. If \(\zeta\) is a tangent primitive harmonic form at \(q_0\), differentiating \(K(q)^2=\kappa_*^2\) twice gives

\[
D^2J_{\mu_0}(q_0)[\zeta,\zeta]
=\frac12\int_S|\zeta|_{\kappa_t}^2\,d\mu_0>0.
\tag{18}
\]

Injectivity of the chosen evaluations supplies the strict inequality.

Replace each point mass by a smooth bump of radius \(\varepsilon\), and add a small positive background density. The approximation may be chosen so that integrals of smooth functions depend smoothly on \(\varepsilon\) at zero: push forward a fixed even bump by \(u\mapsto\exp_p(\varepsilon u)\), and add an \(\varepsilon^2\) background component. The nondegenerate critical point in (18) then persists by the finite-dimensional implicit-function theorem, giving \(q_\varepsilon\to q_0\).

Write \(d\mu_\varepsilon=\rho_\varepsilon\,\kappa_*^2/V\), with \(\rho_\varepsilon>0\), and set

\[
a_\varepsilon=\frac{\rho_\varepsilon}{J_{\mu_\varepsilon}(q_\varepsilon)}.
\]

The critical-point equations and this trace normalization give

\[
H_{K(q_\varepsilon)}(a_\varepsilon\kappa_*)=K(q_\varepsilon).
\tag{19}
\]

For sufficiently small \(\varepsilon>0\), the reference \(K(q_\varepsilon)\) is still distinct from \(\kappa_*\). Once \(\varepsilon\) is selected, (19) is a pair on one fixed complex K3 with one fixed reference. The analytic-weight construction in [base class](base-class.md) can then replace the smooth weight by a positive analytic one for the same pair.

This implication is rigorous, but its premise remains unproved for the actual family: (14) leaves up to six possible kernel directions. It is not an existence claim for a nonreference normalized pair.

## Remaining issue

The symmetry does more than leave the general convex criterion unchanged: it gives an exact seven-moment reduction, a pair of distinct Ricci-flat forms coinciding along a curve, and the restriction-kernel bound (14). It also forces degenerate normal jets, where an exact local Ricci-flat example defeats the simplest separator proof.

The single-curve Green-restriction calculation (16) remains unresolved in this note. The later [base-pair construction](base-pair.md) bypasses it and produces a fixed-reference family of nonreference positively normalized bases. It also proves injectivity after replacing the one curve by the union of four coordinate curves. Anomaly remains an additional unsolved equation for those normalization examples.
