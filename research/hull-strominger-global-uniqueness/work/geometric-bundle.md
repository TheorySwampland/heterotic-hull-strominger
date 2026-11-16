# A nonstandard equivariant geometric source

Date: 2026-11-15. On the Fermat quartic, the Serre construction below produces a rank-two stable bundle with trivial determinant, second Chern number 24, and the coordinate-sign symmetry used in [the fixed-reference construction](base-pair.md). A stable torsion-free boundary forces HYM curvature concentration, proving that some fixed members have a nonzero real-analytic curvature-difference source. Charge-one reflection localization places a negative-source neighborhood on a coordinate fixed curve, where the normalized Lagrangian-torus construction can use it. Nonisomorphism with the tangent bundle alone would not prove this. The derivation awaits separate review.

This supplies an actual geometric source family when the Ricci-flat base class varies near the hyperplane class. It does not solve the scalar anomaly equation. The bundle is selected once and then held fixed; the auxiliary degeneration used to select it is not a candidate sequence of solutions for one datum.

The separate [equivariant tangent-bundle deformation](equivariant-deformation.md) gives a nine-dimensional local family near the standard embedding, including an explicit six-parameter monad. Its source differential is not proved nonzero; the boundary argument here supplies source nonvanishing for a different family.

## Energy restriction and tube flux

Use the ordinary endomorphism trace and the norm induced by minus that trace on skew-Hermitian matrices. On a Ricci-flat Kähler K3 surface, both its tangent Chern connection and a determinant-normalized zero-slope HYM connection are anti-self-dual. Consequently, with \(dV_\kappa=\kappa^2/2\),

\[
\psi=\operatorname{Tr}R_\kappa^2-\operatorname{Tr}F_h^2
=(\rho_R-\rho_F)dV_\kappa,
\qquad
\rho_R=|R_\kappa|^2,\quad \rho_F=|F_h|^2.
\tag{1}
\]

When \(c_2(V)=c_2(TS)=24\), Chern–Weil theory gives

\[
\int_S\rho_R\,dV_\kappa
=\int_S\rho_F\,dV_\kappa
=192\pi^2=:Q.
\tag{2}
\]

Thus \(\sigma:=\rho_R-\rho_F\leq\rho_R\), \(\int_S\sigma=0\), and

\[
\int_S\sigma_+\,dV_\kappa
=\int_S\sigma_-\,dV_\kappa\leq Q,
\qquad
\int_S|\sigma|\,dV_\kappa\leq2Q.
\tag{3}
\]

These are restrictions on a geometric source, but they do not give a positive lower bound for it on a Lagrangian concentration surface. In particular, the upper bound permits arbitrarily negative pointwise values across different stable bundles; the construction below realizes such values.

For one fixed smooth connection and one compact smooth real surface \(L\), let \(U_r(L)\) be the metric normal disk bundle of radius \(r\). Taylor expansion in normal coordinates and cancellation of the odd terms give

\[
\int_{U_r(L)}\psi
=\pi r^2\int_L\sigma\,dA_\kappa+O(r^4).
\tag{4}
\]

The same estimate applies to each curvature energy separately. Hence no nonzero quantized instanton charge is supported on a shrinking tube about \(L\) for the fixed smooth datum. A Chern–Simons boundary expression for this integral tends to zero with the same order. The logarithmic divergence of a reciprocal scalar mass is a different quantity, and (4) does not bound it.

There is a local sign test if positivity of the closed scalar coefficient is imposed. Let \(u\) be the canonical tubular potential of [the compact tube](compact-tube.md), so \(Du=\kappa/2\) and \(u=du=0\) on \(L\). For

\[
q_\varepsilon=u+\varepsilon,
\qquad
w_\varepsilon=q_\varepsilon\exp(q_\varepsilon^2H_\varepsilon),
\qquad H_\varepsilon\longrightarrow H_0,
\]

with smooth convergence, evaluation on \(L\) gives

\[
B_\varepsilon:=\kappa-2Dw_\varepsilon
=-3\varepsilon^2H_0|_L\,\kappa+o(\varepsilon^2),
\qquad
\lim_{\varepsilon\to0}
\frac{\mathcal F_\kappa(w_\varepsilon^{-1})}{dV_\kappa}\bigg|_L
=3H_0|_L.
\tag{5}
\]

Here \(\mathcal F_\kappa(v)=Dv\wedge(\kappa-2D(v^{-1}))\). A source-matched family with \(B_\varepsilon\geq0\) therefore requires \(\sigma|_L\leq0\), or \(\rho_F|_L\geq\rho_R|_L\). Strict negativity is consistent with strict positivity of the leading coefficient in (5). This is a necessary local condition, not a sufficient matching theorem.

## A finite avoidance argument

Let

\[
S=\{x_0^4+x_1^4+x_2^4+x_3^4=0\}\subset\mathbb P^3,
\qquad H=\mathcal O_S(1),\qquad H^2=4.
\]

Use the genuine splitting of the projective sign group

\[
\Gamma=\{\operatorname{diag}(\epsilon_0,\epsilon_1,\epsilon_2,1):
\epsilon_i\in\{\pm1\}\}\cong(\mathbb Z/2)^3.
\tag{6}
\]

In particular \(\mathcal O(\pm H)\) have honest \(\Gamma\)-linearizations. Write \(S^\circ\) for the locus with all four coordinates nonzero. Its \(\Gamma\)-orbits have eight points. We first choose three such orbits, whose union is \(Z'\), with the property

\[
Z'\text{ lies on no effective divisor }A\text{ with }0<A\cdot H\leq4.
\tag{7}
\]

There are only finitely many divisor classes in this degree range. Indeed, writing an effective divisor as \(A=\sum m_iC_i\), every irreducible curve has \(C_i^2\geq-2\), distinct curves have nonnegative intersection, and \(\sum m_i\leq A\cdot H\leq4\). Hence \(A^2\geq-32\). The projection

\[
A_\perp=A-\frac{A\cdot H}{4}H
\]

lies in the negative definite space \(H^\perp\subset\operatorname{NS}(S)_\mathbb R\), and \(-A_\perp^2\leq36\). For each of the four possible integral degrees these points belong to a discrete lattice coset, proving finiteness.

For a class \(A\ne H\) in this range, \(H^0(A-H)=0\): an effective divisor of nonpositive \(H\)-degree must be zero, and \(A-H\) can be trivial only if \(A=H\). Restricting to a smooth hyperplane section \(C\), a genus-three curve, therefore injects \(H^0(A)\) into \(H^0(C,A|_C)\). A line bundle of degree at most four on a genus-three curve has at most three sections, by Riemann–Roch and Clifford's inequality. Thus \(\dim|A|\leq2\).

The incidence of a divisor in \(|A|\) with three representatives \((p_1,p_2,p_3)\in(S^\circ)^3\) has dimension at most \(2+3=5\), whereas this parameter space has dimension six. Its image is closed because \(|A|\) is proper. Avoiding the finitely many resulting proper closed sets prevents even the three representatives from lying on such a divisor, and hence prevents their orbit union from doing so. A hyperplane cannot contain a complete free orbit: if \(\sum a_ix_i\) vanishes at every sign translate of a point with all coordinates nonzero, independence of the four coordinate characters forces all \(a_i=0\). This handles \(A=H\) and proves (7) on a nonempty Zariski-open set of choices.

Choose one more point

\[
p_0\in\Sigma_0:=\{x_0=0\}\cap S,
\qquad x_1(p_0)x_2(p_0)x_3(p_0)\ne0.
\]

Its orbit \(Z_0\) has four points and stabilizer generated by \(\tau_0=\operatorname{diag}(-1,1,1,1)\). Set \(Z=Z'\sqcup Z_0\), of length 28.

## Equivariant extension

Consider extensions

\[
0\longrightarrow\mathcal O(-H)
\longrightarrow V
\longrightarrow I_Z(H)
\longrightarrow0.
\tag{8}
\]

Their Chern classes are

\[
c_1(V)=0,\qquad c_2(V)=\operatorname{length}(Z)-H^2=24.
\tag{9}
\]

Here is an explicit equivariant local-freeness argument. Put \(L=\mathcal O(-2H)\). Kodaira vanishing and Serre duality give \(H^1(L)=0\). The relevant local-to-global sequence identifies

\[
\operatorname{Ext}^1(I_Z,L)
=\ker\left(\operatorname{Ext}^2(\mathcal O_Z,L)
\longrightarrow H^2(L)\right).
\tag{10}
\]

Let \(\rho=\epsilon_0\epsilon_1\epsilon_2\) be the character of the holomorphic two-form, and choose \(\chi=\epsilon_0\epsilon_1\). The six cross quadrics and four squares give the character decomposition of \(H^0(2H)\). Equivariant Serre duality identifies the dual of \(H^2(L)_\chi\) with the \(\rho\chi\)-piece of \(H^0(2H)\), spanned by \(x_2x_3\). Thus this target is one-dimensional.

At a point of \(Z_0\), the stabilizer acts trivially on the fiber of \(L\), and by \(-1\) on \(\det T_pS\). Its action on

\[
\operatorname{Ext}^2(\mathbb C_p,L)
\simeq L_p\otimes\det T_pS
\]

is therefore \(-1=\chi(\tau_0)\). Each of the three free orbits and the special orbit contributes one dimension to the local \(\chi\)-space. On this piece, (10) becomes

\[
K:=\operatorname{Ext}^1(I_Z,L)_\chi
=\ker\left(\mathbb C^4
\xrightarrow{(a_1,a_2,a_3,a_0)}\mathbb C\right),
\qquad a_i\ne0.
\tag{11}
\]

The coefficients are nonzero because the dual evaluation section \(x_2x_3\) is nonzero at every chosen point. Consequently \(\dim K=3\), and \(K\) is not contained in any coordinate hyperplane. A class in \(K\) with all four orbit coordinates nonzero has nonzero local extension class at every point of \(Z\), and its middle sheaf is locally free. Locally this is the nonzero class in \(\operatorname{Ext}^1(\mathfrak m,\mathcal O)\cong\mathbb C\) on a smooth surface. This is the usual local-freeness criterion in the [Serre correspondence, Theorem 5.1.1](https://ncatlab.org/nlab/files/HuybrechtsLehn.pdf).

Twisting the linearization of one endpoint by \(\chi\) turns this eigenextension into an invariant extension. Since a finite group's invariants functor is exact in characteristic zero, the equivariant extension category realizes it as an honest \(\Gamma\)-linearized bundle. The determinant is trivial as an ordinary holomorphic line bundle; its chosen section may transform by a sign character. This is sufficient for invariance of the determinant-normalized HYM metric and its curvature trace, since that character has unit modulus. No claim that the lifts preserve every item of the datum is needed.

For comparison, the Cayley–Bacharach condition for \(2H\) can also be checked directly. A quadric vanishing on any complete free orbit has zero cross coefficients, by character independence, and is diagonal. If it vanishes on \(Z\setminus\{p\}\), a complete free orbit remains, and every affected orbit retains at least one point. A diagonal quadric has orbit-invariant vanishing, so it also vanishes at \(p\). No unproved generic dimension assertion enters this check.

## Stability and nonstandardness

A saturated rank-one subsheaf of a locally free rank-two bundle on a smooth surface is a line bundle, say \(\mathcal O(D)\). If its map into (8) has zero composition with the quotient, then \(H^0(-H-D)\ne0\), and \(D\cdot H<0\). Otherwise a section of \(I_Z(H-D)\) gives an effective divisor \(A=H-D\) containing \(Z'\). By (7), \(A\cdot H\geq5\), so again \(D\cdot H\leq-1\). Thus every locally free extension under consideration is \(H\)-stable.

The same elementary argument gives a common neighborhood of stability. Choose \(0<\delta<1/9\), and let \(\xi\) be any Kähler class satisfying

\[
\xi-(1-\delta)H\text{ is Kähler},
\qquad \xi\cdot H\leq4(1+\delta).
\tag{12}
\]

These conditions hold in a neighborhood of \(H\). In the second case above,

\[
D\cdot\xi=H\cdot\xi-A\cdot\xi
<4(1+\delta)-5(1-\delta)=-1+9\delta<0.
\tag{13}
\]

The first case has negative degree for every Kähler class. This proves stability uniformly for all these extensions and all \(\xi\) in (12).

Every bundle in (8) differs holomorphically from \(TS\). Indeed \(V(H)\) has a nonzero section. In contrast, \(H^0(TS(H))=0\). The twisted Euler and normal sequences represent a hypothetical tangent section by quadrics \(Q_i\), modulo tuples \(x_i\ell\), with tangency equation

\[
\sum_iQ_i\partial_i f=\ell f,
\qquad f=\sum_i x_i^4.
\]

Subtracting \((\ell/4)x_i\) from \(Q_i\) makes the right side zero. No degree-five monomial is divisible by two distinct \(x_i^3\), so a quadratic-coefficient syzygy among these four cubics is zero. This proves the vanishing. It does not prove that the scalar curvature-density difference is nonzero; that requires the next argument.

## A stable boundary forces a nonzero source

In (11), choose

\[
e(0)=(e_1,e_2,e_3,0)\in K,
\qquad e_1e_2e_3\ne0,
\]

and choose \(b\in K\) with \(b_0\ne0\). The linear path \(e(t)=e(0)+tb\) defines a flat algebraic family of extensions \(E_t\). For all sufficiently small \(t\ne0\), every local residue is nonzero, so \(E_t\) is a stable locally free bundle as above.

At each \(p\in Z_0\), the central extension splits locally:

\[
(E_0)_p\simeq\mathcal O_p\oplus\mathfrak m_p.
\]

It follows that

\[
E_0^{**}/E_0\simeq\bigoplus_{p\in Z_0}\mathbb C_p,
\qquad
0\longrightarrow\mathcal O(-H)
\longrightarrow E_0^{**}
\longrightarrow I_{Z'}(H)
\longrightarrow0.
\tag{14}
\]

The middle bundle is locally free, has \(c_2=20\), and is stable by the same avoidance argument. Since \(E_0\) is a finite-colength subsheaf of this stable bundle with the same first Chern class, it is stable as well. This avoids applying a saturated-line argument directly to a nonreflexive middle sheaf.

Fix now the Ricci-flat metric \(\bar\kappa\) in class \(H\), and take the normalized HYM connections of \(E_t\). The surface case of the sheaf-to-HYM compactification identifies the limit with the HYM connection of \(E_0^{**}\), together with the quotient cycle in (14): see [Greb–Sibley–Toma–Wentworth, Theorem 4.11 and Corollary 4.15](https://math.umd.edu/~raw/papers/IHYM.pdf). Thus, along \(t\to0\), the energy measures satisfy

\[
|F_{h_t}|^2dV_{\bar\kappa}
\rightharpoonup
|F_{h_{**}}|^2dV_{\bar\kappa}
+8\pi^2\sum_{p\in Z_0}\delta_p.
\tag{15}
\]

In particular their densities cannot remain bounded above by the fixed smooth density \(|R_{\bar\kappa}|^2\). For all sufficiently small parameters along a convergent sequence, there is a point at which

\[
|F_{h_t}|^2>|R_{\bar\kappa}|^2.
\tag{16}
\]

Otherwise a subsequence of measures dominated by the same smooth measure would have no atoms, contradicting (15). The geometric source of each such member is strictly negative on an open set. Its integral is zero, so it is also strictly positive on another open set and is not identically zero.

Choose one such \(t=t_*\ne0\), and set \(V=E_{t_*}\) from now on. All subsequent base metrics, HYM connections, and scalar equations use this same holomorphic bundle and determinant trivialization. Its source is real analytic by [the geometric source regularity argument](geometric-source.md), and \(\Gamma\)-invariant by HYM uniqueness. Stability holds in the common neighborhood (12), so the same bundle supplies a well-defined geometric source

\[
\psi_s=\operatorname{Tr}R_{\kappa_s}^2
-\operatorname{Tr}F_{h_s}^2
\tag{17}
\]

for the one-parameter invariant Ricci-flat class family used in the normalization construction. Smooth dependence follows from the normalized HYM elliptic equation on a stable simple bundle. This does not mean that \(\psi_s\) is independent of \(s\).

## Charge-one localization on the fixed curve

The negative-source open set can be arranged to meet \(\Sigma_0\), a fact that is not automatic from weak convergence of the measures alone. The following argument uses both the symmetry and the multiplicity one in (15).

Fix \(p\in Z_0\), and write \(A_n\) for a sequence of the HYM connections tending to the boundary. Choose a small \(\tau_0\)-invariant geodesic ball \(B_\rho(p)\) containing no other defect point. Let

\[
M_n=\max_{\overline B_\rho(p)}|F_{A_n}|
=|F_{A_n}(q_n)|,
\qquad \lambda_n=M_n^{-1/2}.
\tag{18}
\]

The smooth convergence on compact subsets away from \(p\), together with the positive atom there, implies \(M_n\to\infty\) and \(q_n\to p\). In particular the rescaled distance to the boundary tends to infinity. Rescale by \(\lambda_n\) about \(q_n\). The maximum bound controls the curvature on every fixed rescaled ball. Gauge compactness and the ASD equation therefore give smooth convergence, after a subsequence, to a nonflat ASD connection \(B\) on Euclidean \(\mathbb R^4\), with

\[
|F_B|\leq1,\qquad |F_B(0)|=1.
\tag{19}
\]

Its energy is at most \(8\pi^2\). For any fixed rescaled radius \(R\), first bound the corresponding ball by \(B_r(p)\); take \(n\to\infty\), then \(r\downarrow0\), and finally \(R\to\infty\). Formula (15) gives the stated bound. Finite-energy removability at infinity and integrality of the second Chern number make a nonflat \(SU(2)\) ASD connection have energy at least \(8\pi^2\); hence \(B\) has exactly charge one. The removability input is [Uhlenbeck's theorem for finite-energy Yang–Mills fields](https://doi.org/10.1007/BF01947068).

Put \(d_n=\operatorname{dist}(q_n,\Sigma_0)\). Suppose a subsequence had \(d_n/\lambda_n\to\infty\). Choose a fixed rescaled radius whose limiting bubble energy is strictly greater than \(4\pi^2\). The corresponding balls about \(q_n\) and \(\tau_0q_n\) are disjoint for large \(n\), have equal energy by density invariance, and both shrink to \(p\). This contradicts the defect \(8\pi^2\): their combined limiting energy exceeds it. Thus \(d_n/\lambda_n\) stays bounded. This step uses only the atom and rescaled compactness, with no no-neck assertion.

Let \(z_n\in\Sigma_0\) be the nearest point to \(q_n\). Rescale instead in geodesic exponential coordinates about \(z_n\), with orthonormal frames adapted to \(T\Sigma_0\oplus N\Sigma_0\). Since \(\tau_0\) is an isometry fixing \(z_n\), it acts exactly as

\[
(u,v)\longmapsto(u,-v)
\]

in these exponential coordinates. The rescaled points \(q_n\) have bounded pure-normal coordinates \(\xi_n\). Every subsequential connection limit still has charge one, its density is reflection invariant, and its maximum value one is attained at a subsequential limit \(\xi\).

The charge-one case of the [ADHM classification](https://strings.itp.ac.ru/Papers/atiyah1978.pdf) is the BPST instanton. Its curvature norm has the form

\[
|F_B(x)|=C\frac{a^2}{(a^2+|x-b|^2)^2},\qquad a>0,
\]

so it has a unique maximum, at its center \(b\). Reflection invariance forces this center onto the fixed plane. Since \(\xi\) is normal and attains the maximum, \(\xi=0\). Applying this argument to every subsequence proves

\[
\frac{d_n}{\lambda_n}\longrightarrow0,
\qquad
\frac{|F_{A_n}(z_n)|}{M_n}\longrightarrow1.
\tag{20}
\]

Thus curvature becomes unbounded on \(\Sigma_0\) itself near each point of \(Z_0\). No equivariant gauge choice is required; symmetry of the curvature norm suffices. In the earlier selection of \(t_*\), one can therefore require

\[
\sigma_{\bar\kappa}(z)<0
\quad\text{at some }z\in\Sigma_0,
\tag{21}
\]

and hence on an ambient open neighborhood \(U\) of \(z\). The point can be taken away from the coordinate intersections because the prescribed defect point is away from them. Its four translates give a \(\Gamma\)-invariant union of negative-source neighborhoods.

Fix this bundle before choosing the small reference parameter in [the base-pair construction](base-pair.md). Smooth dependence on the base class preserves strict negativity on a smaller neighborhood for all \(|s|\leq2t\), once \(t>0\) is sufficiently small. The restriction of \(\zeta_t\) to \(\Sigma_0\) is real analytic and not identically zero, by its positive integral in that construction. Its zero set therefore cannot contain the disk \(U\cap\Sigma_0\). One can choose the local disk, loop, and sufficiently small normal-circle radius in the [Lagrangian construction](lagrangian-base.md) inside this negative-source region. The geometric source then satisfies the sign condition in (5) on the resulting four-component Lagrangian surface. This concerns the source sign and concentration geometry; it does not make the generated scalar source equal to (17) off that surface.

## Relation to the fixed product datum

For \(X=S\times C\), pull back this selected \(V\) and choose a fixed determinant trivialization. Its Chern classes agree with those of the tangent bundle in the degree required by the datum. The pulled-back irreducible HYM connection remains irreducible and is HYM for a product reference metric, so the pullback bundle is stable. Its scalar source is exactly (17), pulled back from \(S\).

This produces an allowed, fixed, nonstandard bundle with an actual nonzero geometric source and the symmetry used to reduce harmonic normalization to one primitive moment. The energy and flux restrictions above do not contradict the local reciprocal profile. No positive solution of the compact scalar anomaly equation has been constructed here, and no statement about nonuniqueness or a large-mean branch for this fixed bundle follows.
