# A fixed rotation and a common Lagrangian torus

Date: 2026-11-15. On one fixed hyperkähler rotation of the Fermat K3, a nonconstant Ricci-flat class family admits a common compact Lagrangian torus and a finite symmetry group reducing harmonic normalization to one scalar moment. The second scalar root needed for a nonreference normalized pair on this particular torus remains unproved. The separate [Lagrangian base construction](lagrangian-base.md) supplies actual normalization through a different surface construction in the original complex structure; it does not resolve the moment left open here. No anomaly or curvature-source realization is claimed.

## Fixed complex structure

Use the Fermat surface, coordinate phase maps, and primitive harmonic line from [base pair](base-pair.md):

\[
S=\{x_0^4+x_1^4+x_2^4+x_3^4=0\},\qquad
\sigma_j(x_j)=ix_j,\qquad
\sigma_j^*\eta_0=-\eta_0.
\]

Write the hyperplane Ricci-flat hyperkähler forms as \(\omega_I,\omega_J,\omega_K\), with \(\Omega_I=\omega_J+i\omega_K\). Thus each \(\sigma_j\) acts on this positive three-plane by

\[
\sigma_j^*\omega_I=\omega_I,\qquad
\sigma_j^*\omega_J=-\omega_K,\qquad
\sigma_j^*\omega_K=\omega_J.
\]

Fix the rotated complex structure \(J\), whose holomorphic form is \(\Omega_J=\omega_K+i\omega_I\). The anti-self-dual form \(\eta_0\) remains primitive of type \((1,1)\). Normalize \(-\int_S\eta_0^2=\int_S\omega_J^2=V\), and let

\[
[\lambda_s]=\sqrt{1+s^2}[\omega_J]+s[\eta_0],\qquad
\lambda_s^2=\omega_J^2
\tag{1}
\]

be the Ricci-flat representatives for small real \(s\), all on this fixed complex surface. These are obtained by solving Calabi–Yau in fixed \(J\), rather than by rotating the individual metrics of the original family.

For a map holomorphic or antiholomorphic with respect to \(J\), let \(\epsilon(g)=1\) or \(-1\), respectively, and call \(\epsilon(g)g^*\) its signed pullback on two-forms. This preserves positivity of \((1,1)\)-forms. Signed invariance of a class in (1) implies signed invariance of its Ricci-flat representative by uniqueness.

The involution \(\sigma_j^2\) is antiholomorphic for \(J\), and

\[
-\sigma_j^{2*}\lambda_s=\lambda_{-s}.
\tag{2}
\]

Its fixed coordinate curve is totally real in \(J\). However, (2) does not make \(\lambda_s\) and \(\lambda_{-s}\) coincide there. The order-four map \(\sigma_j\) does not preserve this fixed complex structure even up to sign, so the block argument in [base pair](base-pair.md) does not transfer.

## Conjugation and a common torus

Let \(c\) be coordinate conjugation. With the real phase of \(\Omega_I\),

\[
c^*(\omega_I,\omega_J,\omega_K)=(-\omega_I,\omega_J,-\omega_K),
\qquad c^*\eta_0=-\eta_0.
\tag{3}
\]

The last sign follows without a choice of residue basis. The sign-change group \(\Gamma\cong(\mathbb Z/2)^3\) has invariant cohomology \(\langle[\omega_I],[\eta_0]\rangle\). Every \(c\gamma\), \(\gamma\in\Gamma\), is fixed-point-free: projectively fixed coordinates can be chosen real or purely imaginary, so their fourth powers cannot sum to zero. Lefschetz gives \(\operatorname{Tr}(c\gamma|H^2)=-2\). Averaging gives trace \(-2\) on the two-dimensional invariant space. Since \(c^*\omega_I=-\omega_I\), the other eigenvalue is also \(-1\).

Put \(r=c\sigma_0\sigma_1\). It acts on the positive three-plane by \((-1,-1,+1)\), is antiholomorphic for \(J\), and sends \(\eta_0\) to \(-\eta_0\). Consequently

\[
-r^*\lambda_s=\lambda_s\qquad\text{for every }s.
\tag{4}
\]

Writing \(\alpha=e^{-i\pi/4}\), its fixed locus is

\[
L=\{[\alpha u_0:\alpha u_1:u_2:u_3]:u_j\in\mathbb R,
\ -u_0^4-u_1^4+u_2^4+u_3^4=0\}.
\tag{5}
\]

Normalize the two positive sums to one. This identifies \(L\) with \((S^1\times S^1)/\{(u,v)\sim(-u,-v)\}\), hence with a torus. It is compact and real analytic. Equation (4) makes it Lagrangian for every \(\lambda_s\). The form \(\omega_K\) calibrates it; its induced area form is therefore independent of \(s\). At \(s=0\), it is a complex elliptic curve for the rotated complex structure \(K\).

## A group preserving the single torus

Let \(A\) be the order-four group of even coordinate sign changes, and set

\[
p=(01),\qquad q=(23),\qquad
b=\operatorname{diag}(-i,i,1,1)(02)(13),
\qquad H=\langle A,p,q,b\rangle.
\]

Every generator preserves \(L\). For \(b\), divide its image of (5) by the projective scalar \(\alpha\); its action on the real coordinates is

\[
(u_0,u_1,u_2,u_3)\longmapsto(u_2,-u_3,u_0,u_1).
\]

The maps in \(A\) and \(b\) preserve all three original hyperkähler forms. Each of \(p,q\) fixes \(\omega_I\) and negates \(\omega_J,\omega_K\), so is antiholomorphic for \(J\). Their actions on \(\eta_0\) are also \(-1\). Thus signed pullback by \(H\), and by \(G=\langle H,r\rangle\), preserves every \(\lambda_s\). These groups are finite subgroups of the Fermat monomial symmetry group extended by conjugation.

Here is the explicit invariant-cohomology calculation. Primitive \(H^{1,1}(S,I)\) is represented by the degree-four Jacobian ring

\[
R_4=\left(\mathbb C[x_0,x_1,x_2,x_3]/(x_0^3,x_1^3,x_2^3,x_3^3)\right)_4.
\]

For a diagonal phase map \(\delta\), the monomial \(x^a\) has character \(\prod_j\delta_j^{a_j+1}\); a coordinate permutation acts by its sign times permutation of the monomial. These follow from the residue numerator, which transforms by the determinant. The residue formula and Fermat monomial action are recorded in [Mukai, Example 3.3](https://www.impan.pl/~pragacz/mukai2.pdf).

The \(A\)-invariant monomials are exactly \(x_0x_1x_2x_3\), representing \(\eta_0\), and the six monomials

\[
m_B=\prod_{j\in B}x_j^2,\qquad |B|=2.
\]

Indeed the parity vector must be constant to annihilate the even sign changes. Signed \(p,q\) act on the six \(m_B\) by ordinary permutation: the residue sign cancels the antiholomorphic signed-pullback factor. Their invariant vectors have independent coefficients on \(m_{01}\), \(m_{23}\), and the sum of the four cross-pair monomials. The map \(b\) exchanges \(m_{01},m_{23}\), while negating and permuting the cross-pair terms. Thus only one further complex line survives. Because the original action is real, it is the complexification of one real anti-self-dual line, denoted \(\mathbb R\nu\). The signed \(H\)-invariant cohomology is therefore

\[
H^2(S,\mathbb R)^{H,\mathrm{signed}}
=\langle[\omega_J],[\omega_K],[\eta_0],[\nu]\rangle.
\tag{6}
\]

The additional generator \(r\) removes precisely the \(\omega_K,\nu\) directions. To see the sign on \(\nu\) geometrically, every \(g\in H\) satisfies \(g^*\omega_K=\epsilon(g)\omega_K\). Since \(\omega_K\) calibrates \(L\), the degree of \(g|_L\) is \(\epsilon(g)\); hence \(\operatorname{PD}[L]\) is signed \(H\)-invariant. Its pairings with \(\omega_J\) and \(\eta_0\) vanish, the latter because \(r^*\eta_0=-\eta_0\) and \(r\) fixes \(L\) pointwise. Therefore (6) gives

\[
\operatorname{PD}[L]=c_1[\omega_K]+c_2[\nu],\qquad c_1>0,\quad c_2\ne0.
\]

The second coefficient is nonzero because \(L^2=0\), whereas the \(\omega_K\)-line has positive square. Ordinary \(r^*\) fixes \(\operatorname{PD}[L]\) and \(\omega_K\), so signed \(-r^*\) negates both and consequently negates \(\nu\). It fixes \(\omega_J,\eta_0\). We obtain the exact rank statement

\[
\boxed{\quad H^2(S,\mathbb R)^{G,\mathrm{signed}}
=\langle[\omega_J],[\eta_0]\rangle.\quad}
\tag{7}
\]

This group preserves the single torus (5); no union of distinct real loci is needed.

## Remaining scalar moment

Fix small \(t\ne0\), use \(\lambda_t\) as reference, and set \(\zeta_t=\dot\lambda_t\). It is primitive harmonic for \(\lambda_t\) and spans the signed \(G\)-invariant primitive harmonic space by (7). For a \(G\)-invariant probability measure \(\mu\), define

\[
\Phi_t(s;\mu)=\int_S
\frac{\lambda_s\wedge\zeta_t}{\omega_J^2}\,d\mu.
\tag{8}
\]

For a smooth positive density, solving (8) and then imposing the trace moment gives full harmonic normalization: signed group averaging kills every other primitive moment. A positive smooth density on \(L\) can also be averaged over \(G\) while remaining supported on that same torus, and subsequently smoothed by the original invariant heat kernel.

The missing ingredient is a nonreference root \(s_*\ne t\) of \(\Phi_t(s;\mu_L)=0\), preferably with nonzero \(s\)-derivative so that it survives positive smoothing. The root \(s=t\) always exists by pointwise primitivity and supplies no new pair. Common Lagrangianity does not establish a second root.

There is a holomorphic \(J\)-involution \(h=c\sigma_0^3\sigma_1=r\sigma_0^2\) preserving \(L\) and satisfying \(h^*\lambda_s=\lambda_{-s}\). On \(L\) it acts as the reflection \(u_0\mapsto-u_0\), not as the identity. For an also \(h\)-invariant measure, the energy \(E(s,t)=\int(\lambda_s\wedge\lambda_t/\omega_J^2)\,d\mu\) satisfies only \(E(s,t)=E(-s,-t)\). This joint parity does not imply \(\Phi_t(-t;\mu)=0\). Thus the common-torus symmetry reduction is complete, while its scalar feasibility remains open.
