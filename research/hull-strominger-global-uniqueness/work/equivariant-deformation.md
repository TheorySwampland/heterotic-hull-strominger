# Equivariant tangent-bundle deformation

Date: 2026-11-15. On the fixed Fermat K3, the tangent bundle has a nine-complex-dimensional local family of equivariant, determinant-fixed, stable holomorphic deformations for the coordinate sign-change group used in [base pair](base-pair.md). A six-complex-dimensional subfamily has an explicit monad description. These give actual nonstandard bundles with the required Chern classes.

This calculation does not establish that the curvature-square density varies nontrivially in this particular local family. Nonisomorphic bundles need not have different pointwise Chern–Weil representatives. The derivations await separate review.

## Fixed surface and group

Let

\[
S=\{x_0^4+x_1^4+x_2^4+x_3^4=0\}\subset\mathbb P^3,
\qquad
\Gamma=\{\epsilon=(\epsilon_0,\ldots,\epsilon_3):\epsilon_i=\pm1\}/\{\pm I\}.
\]

Thus \(\Gamma\cong(\mathbb Z/2)^3\). Use its natural action on \(TS\) and the resulting conjugation action on \(\operatorname{End}TS\). The four single-coordinate sign changes fix genus-three coordinate curves. The other three nonidentity elements are symplectic involutions with eight isolated fixed points. These fixed loci are described in [base pair](base-pair.md).

Write

\[
\chi_{\mathrm{can}}(\epsilon)=\epsilon_0\epsilon_1\epsilon_2\epsilon_3.
\]

This is the character on the holomorphic two-form. It is \(-1\) on the four curve-fixing involutions and \(+1\) on the three symplectic involutions.

The tangent bundle is slope-stable for every Ricci-flat Kähler metric under consideration: its Chern connection is Hermitian Yang–Mills with irreducible \(SU(2)\) holonomy. Stability and Serre duality give

\[
H^0(S,\operatorname{End}_0TS)=
H^2(S,\operatorname{End}_0TS)=0.
\tag{1}
\]

With \([\mathrm{pt}]\) normalized to have integral one,

\[
\operatorname{ch}(TS)=2-24[\mathrm{pt}],\qquad
\operatorname{ch}(\operatorname{End}_0TS)=3-96[\mathrm{pt}],\qquad
\operatorname{Td}(S)=1+2[\mathrm{pt}].
\]

Riemann–Roch gives \(\chi(\operatorname{End}_0TS)=-90\), hence

\[
V:=H^1(S,\operatorname{End}_0TS),\qquad \dim_{\mathbb C}V=90.
\tag{2}
\]

Since \(H^1(S,\mathcal O_S)=0\), determinant-fixed and unrestricted bundle deformations have the same tangent space here.

## Lefschetz character

For an equivariant holomorphic bundle \(F\), use the fixed-locus formula

\[
L(g,F)=\sum_{Y\subset S^g}
\int_Y
\frac{\operatorname{ch}_g(F|_Y)\operatorname{Td}(TY)}
{\operatorname{ch}_g\lambda_{-1}(N_Y^*)}.
\tag{3}
\]

The fixed-submanifold version is the holomorphic specialization in [Atiyah–Singer, The index of elliptic operators III, §4, formula (4.6)](https://math.uchicago.edu/~shmuel/tom-readings/AS%20III.pdf).

### Fixed curve

For a curve-fixing involution, write \(C\) for the fixed curve and \(N=N_{C/S}\). The tangent and normal eigenvalues are \(+1,-1\). Put

\[
t=c_1(TC),\qquad n=c_1(N),\qquad t+n=0.
\]

The eigenbundle decomposition is

\[
\operatorname{End}_0TS|_C
=\mathcal O_C\oplus(TC)^*\otimes N\oplus N^*\otimes TC,
\]

with eigenvalues \(+1,-1,-1\). Therefore

\[
\operatorname{ch}_g(\operatorname{End}_0TS|_C)
=1-e^{n-t}-e^{t-n}=-1+O(H^4(C)).
\]

Also

\[
\frac{\operatorname{Td}(C)}{1+e^{-n}}
=\left(1+\frac t2\right)\left(\frac12+\frac n4\right)
=\frac12+\frac{t+n}{4}.
\]

The degree-two contribution vanishes. Thus \(L(g,\operatorname{End}_0TS)=0\), and (1) gives

\[
\operatorname{Tr}(g|V)=0
\quad\text{for all four curve-fixing involutions.}
\tag{4}
\]

### Isolated fixed point

At each fixed point of a symplectic involution, its derivative on \(TS\) is \(-I\). Conjugation acts trivially on the three-dimensional fiber \(\operatorname{End}_0TS\). Each local contribution is

\[
\frac{3}{\det_{\mathbb C}(I-(-I))}=\frac34.
\]

The eight points give Lefschetz number 6, hence

\[
\operatorname{Tr}(g|V)=-6
\quad\text{for all three symplectic involutions.}
\tag{5}
\]

### Serre-duality character

The full endomorphism calculation agrees only if the canonical character is retained. Stability and the trace map give

\[
H^0(S,\operatorname{End}TS)=\mathbb C\,I,\qquad
H^2(S,\operatorname{End}TS)\simeq H^2(S,\mathcal O_S).
\]

The first action is trivial, whereas the second has character
\(\chi_{\mathrm{can}}^{-1}=\chi_{\mathrm{can}}\). Its trace is \(-1\), not \(+1\), for a curve-fixing involution. Thus

\[
\operatorname{Tr}(g|H^1(\operatorname{End}TS))
=1+\chi_{\mathrm{can}}(g)-L(g,\operatorname{End}TS).
\]

## Invariant deformation space

The character is

| Element | Number | Trace on \(V\) |
| --- | ---: | ---: |
| Identity | 1 | 90 |
| Curve-fixing involution | 4 | 0 |
| Symplectic involution | 3 | \(-6\) |

Consequently

\[
\boxed{\qquad
\dim_{\mathbb C}V^\Gamma
=\frac{90+4\cdot0+3(-6)}8=9.
\qquad}
\tag{6}
\]

The characters of \(\Gamma\) are the even-subset products of the four signs: \(\mathbf1\), \(\chi_{\mathrm{can}}\), and the six characters \(\chi_{ij}(\epsilon)=\epsilon_i\epsilon_j\), \(i<j\). The full decomposition is

\[
\boxed{\quad
V\simeq9\,\mathbf1\oplus9\,\chi_{\mathrm{can}}
\oplus\bigoplus_{i<j}12\,\chi_{ij}.
\quad}
\tag{7}
\]

For each \(\chi_{ij}\), the sum of its values over the three nonidentity elements of the symplectic subgroup is \(-1\), giving multiplicity \((90+6)/8=12\).

## Actual equivariant family

The trace-free obstruction space vanishes by (1). The ordinary local deformation space is therefore smooth of dimension 90. Smoothness of simple-bundle moduli on a K3 is also stated in [Mukai, Moduli of vector bundles on K3 surfaces, and symplectic manifolds, §3, Theorems (3.16) and (3.23)](https://www.kurims.kyoto-u.ac.jp/~mukai/paper/Sugaku_1987.pdf).

An actual fiberwise group action can be retained in the Kuranishi construction. Average the auxiliary metrics over \(\Gamma\); the Dolbeault Laplacian, Green operator, and Kuranishi solution map then commute with the group. Restricting the harmonic parameter to \(V^\Gamma\) gives integrable trace-free Dolbeault perturbations invariant under the original smooth lift. Thus there is a holomorphic local family

\[
\{E_b:b\in B\subset\mathbb C^9\},\qquad
E_0=TS,\qquad
\det E_b\simeq\mathcal O_S,\qquad c_2(E_b)=24,
\tag{8}
\]

with a genuine \(\Gamma\)-linearization and locally distinct isomorphism classes. The determinant Dolbeault operator stays fixed because the perturbations are trace free.

Stability persists after shrinking \(B\). It can be maintained simultaneously for the compact small interval of metrics \(\kappa_s\) in [Lagrangian base](lagrangian-base.md). At \(b=0\), their normalized HYM metrics are the tangent metrics. The HYM metric linearization on trace-free Hermitian endomorphisms is elliptic with zero kernel, since \(TS\) is simple. The implicit-function argument gives nearby normalized HYM metrics; compactness of the \(s\)-interval makes the parameter neighborhood uniform. Irreducibility persists, giving slope stability throughout that interval.

One may therefore choose one nonzero \(b\), and then keep its bundle, holomorphic structure, and determinant trivialization fixed while \(s\) varies.

### Determinant linearization

The determinant is trivial as a holomorphic line bundle, but its natural equivariant character is \(\chi_{\mathrm{can}}\), since \(\det TS=K_S^{-1}\). Thus the chosen determinant trivialization is multiplied by that character under \(\Gamma\); it is not fixed by every group element.

Changing the linearization at \(TS\) does not remove this character: two linearizations differ by a character whose square is trivial on the exponent-two group. The construction does not assert a determinant linearization with trivial character.

The unit-modulus character suffices for the symmetry used here. Pullback preserves the prescribed determinant metric, so uniqueness of the normalized HYM metric makes that metric and its curvature-square form invariant.

## Explicit monad subfamily

Let \(B=(B_{ij})\) be a complex skew-symmetric \(4\times4\) matrix. Consider

\[
\mathcal O_S\xrightarrow{E}\mathcal O_S(1)^{\oplus4}
\xrightarrow{J_B}\mathcal O_S(4),\qquad E=(x_i)_{i=0}^3,
\]

\[
(J_B)_i=4x_i^3+x_i\sum_jB_{ij}x_j^2.
\tag{9}
\]

The composition vanishes exactly on the fixed surface:

\[
J_BE=4\sum_i x_i^4+\sum_{i,j}B_{ij}x_i^2x_j^2=0.
\]

The first map is injective everywhere. At \(B=0\), the second is the gradient map of the smooth quartic, hence surjective everywhere; compactness preserves this for sufficiently small \(B\). The middle cohomology is therefore a rank-two holomorphic vector bundle, identified with \(TS\) at zero by the Euler and normal sequences.

Its \(K\)-class and Chern character are

\[
[E_B]=4[\mathcal O_S(1)]-[\mathcal O_S]-[\mathcal O_S(4)],
\]

\[
\operatorname{ch}(E_B)=4e^H-1-e^{4H}=2-6H^2,\qquad
H=c_1(\mathcal O_S(1)),\qquad \int_SH^2=4.
\]

Thus \(\det E_B\simeq\mathcal O_S\) and \(c_2(E_B)=24\). Every monomial in \((J_B)_i\) has sign character \(\epsilon_i\), so the tangent monad's natural \(\Gamma\)-lift extends to this family. Its determinant character is the one already described. Nearby stability follows as above.

### Tangent injection

The monad family need not describe every bundle deformation. Its nontriviality can nevertheless be established directly.

Let \(M^\bullet\) be the monad in degrees \(-1,0,1\). The hypercohomology of its endomorphism complex computes \(\operatorname{Ext}^\bullet(E_0,E_0)\). Every summand is a line bundle \(\mathcal O_S(k)\), and

\[
H^1(S,\mathcal O_S(k))=0
\quad\text{for every integer }k.
\]

This follows from Kodaira vanishing, Serre duality, and \(H^1(\mathcal O_S)=0\).

The degree-one global-section space has dimension

\[
4h^0(\mathcal O_S(1))+4h^0(\mathcal O_S(3))=16+80=96.
\]

Its composition differential onto \(H^0(\mathcal O_S(4))\), of dimension 34, is surjective: the sums \(\sum_i x_i\delta J_i\) span quartics modulo the defining equation. Degree-zero changes of frames have dimension 18 and a one-dimensional scalar stabilizer. Hence the global-section monad tangent quotient has dimension \(96-34-17=45\).

This quotient injects into the actual bundle tangent space. Since the middle sheaf-cohomology row vanishes, the only possible higher differential entering \(E_2^{1,0}\) is from \(E_3^{-2,2}\). Serre duality identifies the differential out of \((-2,2)\) with the dual of the surjective composition differential above. Thus \(E_2^{-2,2}=0\), removing that possible incoming differential.

Taking \(\Gamma\)-invariants is exact. The invariant dimensions on the global-section row are

\[
\dim(\text{degree-one variation})^\Gamma=4+16=20,
\]

\[
\dim H^0(\mathcal O_S(4))^\Gamma=9,\qquad
\dim(\text{effective degree-zero gauge})^\Gamma=6-1=5.
\]

The invariant quartics are the ten even-exponent monomials modulo the defining quartic. Fixing the Euler map and the common leading coefficient \(4x_i^3\) leaves exactly the six skew coefficients \(B_{ij}\). Therefore the derivative of \(B\mapsto[E_B]\) has rank six at zero. After shrinking the neighborhood, it is a local embedding into the smooth bundle moduli, and small nonzero parameters give bundles not isomorphic to \(TS\). The other three invariant directions in (6) need not belong to this monad family.

## Geometric source differential

For a fixed invariant Ricci-flat metric, let \(A_b\) be the normalized HYM connection. It is anti-self-dual with determinant zero curvature. The actual source

\[
\psi_b=\operatorname{Tr}R_\kappa^2-\operatorname{Tr}F_{A_b}^2
\tag{10}
\]

is real analytic, invariant, and has integral zero. At \(b=0\), the standard embedding gives \(\psi_0=0\).

For a real tangent direction \(a=\dot A_0\) in Coulomb gauge,

\[
d_A^*a=0,\qquad d_A^+a=0,
\]

and

\[
\boxed{\quad
\dot\psi=-2\operatorname{Tr}(d_Aa\wedge F_A)
=-2d\,\operatorname{Tr}(a\wedge F_A).
\quad}
\tag{11}
\]

This derivative is invariant and has integral zero. If nonzero, its scalar density takes both signs. Neither the dimension calculation nor nonisomorphism proves that it is nonzero in any specific direction.

A precise remaining rank test is available. For a real invariant harmonic basis \(a_i\), set

\[
Q_i=-2*\operatorname{Tr}(F_A\wedge d_Aa_i),\qquad
G_{ij}=\int_SQ_iQ_j\,dV_\kappa.
\tag{12}
\]

The rank of \(G\) is exactly the rank of the source differential. A nonzero \(Q_i\), or one nonzero value \(Q_i(p)\), would certify a nearby fixed bundle with nonzero source. No such rank computation is supplied here.

This issue is also measured by the instanton information metric

\[
4\int_S\frac{\langle d_Aa,F_A\rangle^2}{|F_A|^2}\,dV_\kappa.
\]

[Groisser–Murray, Instantons and the information metric, §2](https://arxiv.org/html/dg-ga/9611008) treats this form as potentially degenerate. Its proved charge-one collar result does not establish nondegeneracy at the charge-24 K3 tangent connection.

With the anti-Hermitian trace convention and ASD orientation,

\[
\psi_b=(|R_\kappa|^2-|F_{A_b}|^2)\,dV_\kappa.
\]

Thus any nonzero actual source has both signs and is bounded above pointwise by \(|R_\kappa|^2dV_\kappa\). These restrictions do not realize an arbitrary prescribed analytic source.

## Product datum

Fix a nonzero bundle parameter and pull the resulting bundle back to \(S\times C\), where \(C\) is an elliptic curve. Its pulled-back HYM connection is irreducible for the product Kähler metric, so the bundle is slope-stable. Its determinant is trivial, and

\[
c_2(\pi_S^*E_b)=\pi_S^*c_2(TS)=c_2(T(S\times C)).
\]

The construction therefore gives actual bundle choices satisfying the topological and stability requirements while preserving the symmetry needed for harmonic normalization. Establishing and using a suitable nonzero source remains a separate step for this local deformation route. The independent source construction in [geometric bundle](geometric-bundle.md) does not rely on nondegeneracy of the tangent-bundle density map or on a nonzero value in (12).
