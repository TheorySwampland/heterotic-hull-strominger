# Analytic reciprocal concentration with fixed harmonic normalization

Date: 2026-11-15. The Lagrangian construction in [Lagrangian base](lagrangian-base.md) admits a global real-analytic replacement. On the same fixed complex Fermat K3 and with one fixed reference \(\kappa_t\), it produces positive analytic weights \(a_\varepsilon\), nonreference Ricci-flat bases \(\kappa_{s_\varepsilon}\), and positive numbers \(\alpha'_\varepsilon\to0\) such that

\[
H_{\kappa_t}(a_\varepsilon\kappa_{s_\varepsilon})=\kappa_t,
\qquad
\kappa_{s_\varepsilon}^2=\kappa_t^2,
\qquad
\kappa_{s_\varepsilon}
-2D\!\left(\frac{\alpha'_\varepsilon}{a_\varepsilon}\right)>0.
\tag{1}
\]

The reciprocals converge to an analytic function with a compact Lagrangian Morse–Bott zero surface. Their exact generated scalar sources are holomorphic and uniformly bounded on one common complexification neighborhood and converge there to a nonzero analytic source. The sources vary with the parameter; no allowed bundle curvature source or anomaly solution is realized. The derivation awaits separate review.

The two additional ingredients beyond the smooth construction are an explicit additive Cousin solution making the moving local divisor globally principal, and a coordinate-free cancellation of its apparent source poles. Neither a trivial normal bundle nor a globally defined Kähler potential is assumed.

## The supplied family

Use the fixed complex structure, sign-change group \(\Gamma\), Ricci-flat family \(\kappa_s\), reference \(\kappa_t\), and primitive harmonic form \(\zeta_t\) from [base pair](base-pair.md). Write

\[
V=\int_S\kappa_t^2,
\qquad
dV_0=\frac{\kappa_t^2}{2}=\frac{\kappa_s^2}{2},
\qquad
F_s=\frac{\kappa_s\wedge\zeta_t}{\kappa_t^2}.
\tag{2}
\]

The \(\Gamma\)-invariant primitive harmonic space for the reference has dimension one, spanned by \(\zeta_t\). Thus the primitive moment for any invariant positive weight is the single equation \(\int vF_s\,dV_0=0\).

Fix a sufficiently small normal-circle radius \(\delta>0\) in [Lagrangian base](lagrangian-base.md). Its four disjoint analytic Lagrangian tori give a family \(L_s\), and their normalized area moment has a simple root

\[
\Phi(s)=\frac{\int_{L_s}F_s\,dA_{g_s}}{\operatorname{Area}_{g_s}(L_s)},
\qquad
\Phi(s_*)=0,
\qquad
\Phi'(s_*)>0,
\qquad
s_*=-t+O(\delta^2)<0.
\tag{3}
\]

The reference \(\kappa_t\), the complex structure, and \(\delta\) are now fixed. The parameter \(s\) will range in a small interval about \(s_*\), entirely contained in \((-3t/2,-t/2)\).

The canonical germs from [compact tube](compact-tube.md) satisfy

\[
Dw_s=\frac12\kappa_s,
\qquad
w_s=dw_s=0\text{ on }L_s,
\qquad
w_s=\frac12\operatorname{dist}_{g_s}(\cdot,L_s)^2+O(\operatorname{dist}^3),
\tag{4}
\]

and are \(\Gamma\)-invariant. Here \(D=i\partial\bar\partial\) for the one fixed complex structure.

## Joint analyticity of the geometric parameter

The families \(\kappa_s\), the embeddings of \(L_s\), and the canonical germs \(w_s\) are jointly real analytic in \(s\) and their spatial variables, after restricting about \(s_*\). This stronger statement than separate spatial analyticity is useful for the subsequent Stein product.

For the Ricci-flat family, write

\[
\kappa_s=\theta_s+D\varphi_s,
\qquad
\theta_s=\sqrt{1+s^2}\,\bar\kappa+s\eta_0,
\qquad
\int_S\varphi_s\,dV_0=0.
\]

The background coefficients are analytic. In particular, harmonic forms for an analytic metric are analytic by linear analytic elliptic regularity; see [Morrey–Nirenberg, 1957](https://doi.org/10.1002/cpa.3160100204). Joint analyticity of the nonlinear family can be obtained directly by a localized translation argument. In a real coordinate chart about a point \(x_0\), choose a smooth cutoff \(\chi\) equal to one near that point and the global diffeomorphism \(T_\lambda(x)=x+\chi(x)\lambda\), equal to the identity outside the chart. Pull back the full Monge–Ampère equation, its complex structure, and its mean normalization by \(T_\lambda\). Its coefficients depend analytically on \((s,\lambda)\) as maps into fixed Hölder spaces: the geometric coefficients being composed are analytic, while \(\chi\) is fixed.

The nonlinear map is analytic in these parameters and in the unknown potential and a scalar volume multiplier. The potential/multiplier linearization is the Laplacian together with the mean condition, hence is an isomorphism. The analytic Banach implicit-function theorem gives an analytic solution in \((s,\lambda)\). Uniqueness identifies its potential with \(\varphi_s\circ T_\lambda\). Evaluation at \(x_0\) proves analyticity of \(\varphi_s(x_0+\lambda)\), jointly in \(s\) and position. The same argument, beginning with an analytic Fubini–Study representative, gives the spatial analyticity of \(\bar\kappa\). A finite cover supplies joint analytic neighborhoods about the compact surface.

The normal rescaling, radial homotopy integral, and Moser flow used to construct \(L_s\) preserve joint analytic dependence. For \(w_s\), complexify a joint analytic parametrization of \(L_s\) in its two real coordinates. Total reality makes this a locally invertible holomorphic coordinate map for the original complex structure, with inverse depending analytically on \(s\). The local potential subtraction and holomorphic extension in [compact tube](compact-tube.md) then depend analytically on \(s\). Uniqueness glues these local families. In particular, after shrinking the parameter interval, the germs are represented on a common real neighborhood of all nearby \(L_s\).

## A closed principal moving divisor

Let \(M\) denote the underlying real-analytic four-manifold of \(S\). Work in a complexification of \(M\), for example near the real diagonal in \(S\times\overline S\). This complexification has complex dimension four; its holomorphic functions restrict to real-analytic functions on \(M\). They are not being asserted to be holomorphic functions on the compact complex K3 itself.

There are arbitrarily thin Stein neighborhoods of this real diagonal. This is the real-analytic neighborhood construction in [Grauert, §3.4](https://www.math.ens.psl.eu/~benoist/refs/Grauert.pdf). Choose one, denoted \(U\), invariant under the conjugation \(\rho\) fixing \(M\) and under \(\Gamma\). In the compact case these invariances can be obtained by averaging a strictly plurisubharmonic defining function before taking a sufficiently small sublevel neighborhood.

Choose invariant nested real neighborhoods

\[
L_{s_*}\subset N_0\Subset N_1\Subset N_2
\]

so that all nearby \(L_s\) lie in \(N_0\), the analytic \(w_s\) are defined on \(N_2\), and they are uniformly positive on \(\overline N_1\setminus N_0\). Let \(\pi:U\to M\) be an equivariant smooth tubular retraction. It is used only to specify open sets. Set

\[
V_1=U\cap\pi^{-1}(N_1),
\qquad
V_2=U\setminus\pi^{-1}(\overline N_0).
\tag{5}
\]

These cover \(U\). Shrink \(U\), a complex parameter disk \(B_s\) about \(s_*\), and a complex disk \(B_\varepsilon\) about zero. The analytic continuation of

\[
q=w_s+\varepsilon
\tag{6}
\]

is defined on \(V_1\times B_s\times B_\varepsilon\), and its real part has a uniform positive lower bound on the overlap of the two product patches. Thus \(\log q\) has one holomorphic branch on the entire overlap, real for real parameters and real spatial points.

The product \(X=U\times B_s\times B_\varepsilon\) is Stein. Cartan's theorem B solves the additive Cousin problem

\[
\log q=A_1-A_2
\tag{7}
\]

with \(A_i\) holomorphic on the respective product patches. The additive Cousin consequence and the quotient extension used below are stated in [Serre, Cartan seminar exposé 20, §I.1](https://www.numdam.org/article/SHC_1951-1952__4__A20_0.pdf). Average the splitting over \(\Gamma\) and under

\[
A\longmapsto\overline{A\circ(\rho,\text{conjugation of parameters})}.
\]

The transition logarithm is invariant under these operations, so they preserve (7). We can therefore assume the \(A_i\) are invariant and real on the real slice.

Define

\[
\mathcal B=
\begin{cases}
q e^{-A_1},&V_1\times B_s\times B_\varepsilon,\\
e^{-A_2},&V_2\times B_s\times B_\varepsilon.
\end{cases}
\tag{8}
\]

Equation (7) makes these expressions agree. This is one global joint holomorphic function. For real \(\varepsilon>0\), it is positive everywhere on \(M\); for \(\varepsilon=0\), it is nonnegative and has real zero set exactly \(L_s\). Its full complex zero divisor lies in \(V_1\), where it is precisely \(q=0\), and is closed relative to \(X\), since the overlap has no zeros. The total moving divisor is smooth, because \(\partial_\varepsilon q=1\), even though its zero-parameter fibers can be singular.

This explicitly proves principality of the divisor. It avoids an unsupported assumption that a local normal-coordinate quadratic form extends to a global analytic function. It also exhibits the local unit logarithm \(-A_1\), so no logarithm monodromy remains.

## Interpolation of the cubic reciprocal jet

Fix a small constant \(c>0\). Near the entire divisor, prescribe the quotient section

\[
F=A_1+\log(1-cq^2)\pmod{(\mathcal B)^3}.
\tag{9}
\]

The logarithm is defined on a neighborhood of the divisor; the quotient sheaf is zero off that divisor. Hence (9) defines a global section of \(\mathcal O_X/(\mathcal B)^3\). Its ideal is principal and coherent. Cartan B applied to the corresponding exact sequence lifts (9) to a holomorphic \(F\) on \(X\). The same averaging makes it invariant and real on the real slice.

The reciprocal \(W=\mathcal B e^F\) is globally holomorphic, with exactly the divisor of \(\mathcal B\), and is positive for real \(\varepsilon>0\). Locally along the entire moving divisor,

\[
W=q(1-cq^2)e^{q^3G}
=q-cq^3+q^4R,
\tag{10}
\]

where \(G,R\) are jointly holomorphic. Subsequent additions of \(\mathcal B^3P\) to \(F\), with global holomorphic \(P\), preserve this jet. In particular \(W_{s,0}\) has the canonical Morse–Bott normal Hessian on \(L_s\).

## Global positive closed coefficient

The local jet gives positivity near the concentrating surface. Indeed, set

\[
K=Dq=\frac12\kappa_s,
\qquad P_q=i\partial q\wedge\bar\partial q.
\]

From (10),

\[
\kappa_s-2DW
=3cq^2\kappa_s+12cqP_q-2D(q^4R).
\tag{11}
\]

On the real slice with \(\varepsilon\ge0\), the Morse–Bott estimate gives \(|dq|^2\le Cw_s\le Cq\). Uniform bounds on \(R\) and its first two spatial derivatives therefore imply \(|D(q^4R)|\le Cq^3\kappa_s\). After shrinking a uniform inner tube and the parameters,

\[
\kappa_s-2DW\ge\frac{3c}{2}q^2\kappa_s>0
\qquad(\varepsilon>0)
\tag{12}
\]

there. This estimate permits arbitrary analytic tangential dependence in \(R\).

For the global margin, approximation at the single center \((s_*,0)\) suffices. Let \(u\) be the invariant smooth concave extension of \(w_{s_*}\) constructed in [Lagrangian base](lagrangian-base.md). It is nonnegative with zero set \(L_{s_*}\), equals \(w_{s_*}\) near that surface, and satisfies \(\kappa_{s_*}-2Du\ge0\). Decrease \(c\) at the outset so that \(1-3cu^2>0\). The smooth reference

\[
W_{\rm ref}=u-cu^3
\]

obeys

\[
\kappa_{s_*}-2DW_{\rm ref}\ge3cu^2\kappa_{s_*}.
\tag{13}
\]

Write \(\mathcal B_*=\mathcal B|_{(s_*,0)}\) and \(F_*=F|_{(s_*,0)}\). The invariant quotient

\[
Q=\frac{\log(W_{\rm ref}/\mathcal B_*)-F_*}{\mathcal B_*^3}
\tag{14}
\]

extends smoothly across \(L_{s_*}\). Near that surface, the numerator is divisible by \(w_{s_*}^3\) by (9), and \(\mathcal B_*=w_{s_*}\) times a positive analytic unit. On its complement the denominator is nonzero.

Choose an invariant global real-analytic function \(P\) arbitrarily close to \(Q\) in \(C^2(M)\). Here an explicit approximation is available: embed the Fermat surface analytically into the real vector space of Hermitian matrices by \([z]\mapsto zz^*/|z|^2\); extend \(Q\) smoothly to a compactly supported ambient function; approximate by Gaussian convolution and, if desired, its Taylor polynomials on the compact image; restrict and average over \(\Gamma\). Gaussian approximation and Taylor approximation hold with two derivatives. This constructs the required \(P\) directly. It extends holomorphically to a smaller neighborhood of \(M\).

Replace the joint multiplier by

\[
F\longmapsto F+\mathcal B^3P.
\tag{15}
\]

This preserves (9) and the real positivity. At the center, the new reciprocal is

\[
W_*=W_{\rm ref}\exp\bigl(\mathcal B_*^3(P-Q)\bigr).
\]

There is a fixed constant \(C\) such that

\[
|D(W_*-W_{\rm ref})|
\le C\|P-Q\|_{C^2}u^2\kappa_{s_*}.
\tag{16}
\]

Near \(L_{s_*}\), the left side is in fact \(O(\|P-Q\|_{C^2}r^6)\): the exponent is \(O(r^6)\), the reference is \(O(r^2)\), and two derivatives lose at most two powers. On the compact complement, (16) is an ordinary \(C^2\) estimate with \(u^2\) bounded below. Choose the approximation sufficiently accurate and combine (13)–(16). This makes the coefficient positive away from the surface at \((s_*,0)\). By parameter continuity it remains positive on a fixed exterior compact set for nearby real \(s,\varepsilon\). The inner estimate (12) controls the remaining region uniformly. Thus, after shrinking once more,

\[
\boxed{\quad \kappa_s-2DW_{s,\varepsilon}>0
\quad\text{on all of }S,
\quad s\text{ near }s_*,\quad0<\varepsilon\ll1.
\quad}
\tag{17}
\]

The analytic approximation is chosen once, independently of both parameters. No uniform positive lower bound in (17) is asserted as \(\varepsilon\downarrow0\).

## Cancellation along the full moving complex divisor

We now prove analyticity of the generated source, rather than merely boundedness on the real slice. All differential operators and forms below are analytically continued from the original real-analytic Kähler surface to its complexification. The source is

\[
\mathcal S(s,\varepsilon)
=D(W^{-1})\wedge\kappa_s+2(D\log W^{-1})^2
=D(W^{-1})\wedge(\kappa_s-2DW).
\tag{18}
\]

It is initially holomorphic off the divisor. The weaker jet \(W=q+q^3h\), supplied by (10), already makes all poles removable. Put

\[
A=-\frac{h}{1+q^2h},
\qquad
W^{-1}=q^{-1}+qA,
\qquad
M_h=i(\partial q\wedge\bar\partial h+
\partial h\wedge\bar\partial q).
\]

Near the divisor, \(A,h\) are holomorphic and

\[
\begin{aligned}
D(q^3h)&=q^3Dh+3q^2hK+6qhP_q+3q^2M_h,\\
D(q^{-1})&=-q^{-2}K+2q^{-3}P_q.
\end{aligned}
\tag{19}
\]

Since \(Dq=\kappa_s/2\), the closed coefficient is \(-2D(q^3h)\). The algebraic identities \(P_q^2=0\) and \(P_q\wedge M_h=0\) cancel every negative power of \(q\). Explicitly,

\[
\boxed{\begin{aligned}
\mathcal S(s,\varepsilon)
={}&6hK^2+6K\wedge M_h
+2qK\wedge Dh-4P_q\wedge Dh\\
&-2D(qA)\wedge D(q^3h).
\end{aligned}}
\tag{20}
\]

The right side is jointly holomorphic, including at all complex points of \(q=0\). This calculation is coordinate-free and includes tangential derivatives; it does not assume a flat normal model or a radial correction. Since the entire zero divisor of \(W\) lies in the canonical tube, (20) and (18) patch to a holomorphic source on the full Stein product.

At \(\varepsilon=0\) on the real surface \(L_s\), one has \(q=dq=0\) and \(h=-c\). Thus

\[
\left.\frac{\mathcal S(s,0)}{\kappa_s^2/2}\right|_{L_s}=-3c.
\tag{21}
\]

In particular the limiting source is nonzero. For every positive real \(\varepsilon\), its integral over \(S\) is zero by Stokes' theorem applied to (18) in its first form. Joint analyticity then gives the same compatibility at zero parameter.

Choose a smaller complexification neighborhood \(U'\Subset U\) and smaller parameter disks whose closures lie in the construction domain. The source and its density relative to the nonvanishing analytic volume form extend holomorphically there and are uniformly bounded. They converge in the same fixed analytic norm as \((s,\varepsilon)\to(s_*,0)\). The reciprocal itself is also jointly holomorphic. Its inverse has approaching complex poles, so no common analytic-radius bound for the weights is claimed.

## Exact fixed-reference normalization

The jet (10) retains the leading reciprocal profile and its area coefficient. Uniformly with one \(s\)-derivative, for every smooth family of test functions \(f_s\),

\[
\int_S\frac{f_s}{W_{s,\varepsilon}}\,dV_0
=2\pi\log(1/\varepsilon)
\int_{L_s}f_s\,dA_{g_s}+O_{C^1_s}(1).
\tag{22}
\]

Near the real zero surface, \(W=q+O(q^3)\) gives \(W^{-1}=q^{-1}+O(q)\), so the canonical mass calculation applies unchanged. On a fixed exterior compact set the denominator has a positive uniform lower bound. The parameter argument is the same as in [Lagrangian base](lagrangian-base.md).

Hence the normalized reciprocal moment converges in \(C^1_s\) to (3):

\[
\frac{\int_SW_{s,\varepsilon}^{-1}F_s\,dV_0}
{\int_SW_{s,\varepsilon}^{-1}\,dV_0}
=\Phi(s)+O_{C^1_s}\!\left(\frac1{\log(1/\varepsilon)}\right).
\]

The simple root in (3) persists. For all sufficiently small positive \(\varepsilon\), there is a root

\[
s_\varepsilon=s_*+O\!\left(\frac1{\log(1/\varepsilon)}\right),
\qquad
\int_SW_{s_\varepsilon,\varepsilon}^{-1}F_{s_\varepsilon}\,dV_0=0.
\tag{23}
\]

Define

\[
v_\varepsilon=W_{s_\varepsilon,\varepsilon}^{-1},
\qquad
J_\varepsilon=\frac1V\int_Sv_\varepsilon\kappa_{s_\varepsilon}\wedge\kappa_t,
\qquad
a_\varepsilon=J_\varepsilon^{-1}v_\varepsilon,
\qquad
\alpha'_\varepsilon=J_\varepsilon^{-1}.
\tag{24}
\]

The trace moment is exact, and (23) is the sole invariant primitive moment. Group averaging therefore proves (1), including all primitive harmonic directions. Each weight is positive and real analytic. Every candidate remains nonreference because \(s_\varepsilon<0<t\).

Writing \(P_s=(\kappa_s\wedge\kappa_t)/\kappa_t^2\), the scale is

\[
\frac{\alpha'_\varepsilon}{a_\varepsilon}
=W_{s_\varepsilon,\varepsilon},
\qquad
\alpha'_\varepsilon\log(1/\varepsilon)
\longrightarrow
\frac{V}{4\pi\displaystyle\int_{L_{s_*}}P_{s_*}\,dA_{g_{s_*}}}>0.
\tag{25}
\]

The limiting reciprocal is the global analytic \(W_{s_*,0}\), with zero set exactly the compact Lagrangian \(L_{s_*}\) and canonical positive normal Hessian. The concentration measures have the same area limit as in [Lagrangian base](lagrangian-base.md). The source along the normalized family is exactly \(\mathcal S(s_\varepsilon,\varepsilon)\); it converges uniformly on \(U'\) to the nonzero analytic \(\mathcal S(s_*,0)\), with an \(O(1/\log(1/\varepsilon))\) bound from joint analyticity and (23).

## A parameter controlling the finite moment

The unused unit freedom gives local control of the finite part of the primitive moment, but does not automatically eliminate base drift. Let

\[
M(s,\varepsilon)=\int_SW_{s,\varepsilon}^{-1}F_s\,dV_0.
\]

Normal Morse–Bott coordinates and angular integration give

\[
M(s,\varepsilon)
=A(s)\log(1/\varepsilon)+B(s)
+\varepsilon\log(1/\varepsilon)C(s)+O(\varepsilon),
\qquad
A(s)=2\pi\int_{L_s}F_s\,dA_{g_s}.
\tag{26}
\]

Indeed, in coordinates with \(w_s=|y|^2/2\), the angular average of the smooth test/volume density has an expansion in even powers of \(|y|\). Its first two terms give the displayed logarithms; the regular part of \(W^{-1}-q^{-1}\) contributes only analytic terms in \(\varepsilon\). The estimates hold with parameter derivatives. Equation (3) gives \(A(s_*)=0\) and \(A'(s_*)>0\).

For a fixed invariant analytic function \(P\), introduce the extra real parameter

\[
F\longmapsto F+\lambda\mathcal B^3P.
\tag{27}
\]

This preserves the cubic jet, and for sufficiently small \(|\lambda|\) preserves the positivity already established. Its change in the inverse is

\[
W^{-1}\bigl(e^{-\lambda\mathcal B^3P}-1\bigr),
\]

which is \(\mathcal B^2\) times a jointly holomorphic function. Thus the change in \(M\) is analytic in \((s,\varepsilon,\lambda)\). In particular every logarithmic coefficient, including \(A\) and \(C\), is unchanged, while

\[
\left.\partial_\lambda B_\lambda(s_*)\right|_{\lambda=0}
=-\int_S W_{s_*,0}^{-1}\mathcal B_*^3P F_{s_*}\,dV_0.
\tag{28}
\]

The integrand extends across the zero surface. Taking \(P=F_{s_*}\) makes (28) strictly negative, since \(F_{s_*}\) is not identically zero and the other factor is positive away from \(L_{s_*}\). This proves local finite-part controllability within the positive analytic construction.

It does not prove that the admissible parameter interval contains a value with \(B_\lambda(s_*)=0\). If that additional condition can be attained, the root has the sharper behavior

\[
s_\varepsilon-s_*
=-\frac{C(s_*)}{A'(s_*)}\,\varepsilon
+O\!\left(\frac{\varepsilon}{\log(1/\varepsilon)}\right).
\]

Without it, a nonzero finite part forces the leading displacement \(-B(s_*)/[A'(s_*)\log(1/\varepsilon)]\). Thus base drift is coupled to the normalization finite part; it is not an independent adjustable direction in a fixed-source deformation argument.

## Geometric scope

The standard-embedding lift is quantified in [geometric defect](geometric-defect.md): its anomaly residual is of order \(\alpha'\) in fixed background norms, but its dimensionless intrinsic residual does not vanish. That calculation makes explicit why the concentrating normalized family is not an additional solution.

This eliminates the global nonanalyticity mismatch in the earlier smooth construction. One fixed complex K3 and reference now support exact harmonic normalization, nonreference Ricci-flat bases, positive analytic warps, compact Lagrangian reciprocal zeros, a positive closed coefficient, and generated sources with one common analytic neighborhood and a nonzero zero-integral limit.

The construction still varies the generated source. It imposes no identity between \(\mathcal S(s_\varepsilon,\varepsilon)\) and the Chern curvature difference of the tangent bundle and any one allowed stable bundle. Analyticity, common analytic bounds, and integral compatibility alone do not supply that identity. The normalized parameter path also moves the base at order \(1/\log(1/\varepsilon)\); no exponentially accurate residual for a fixed source is asserted here.

The off-shell standard-embedding product lift continues to satisfy balance, HYM, and the harmonic normalization while failing anomaly. The remaining research problem is an exact compact branch for the geometric source dictated by one fixed datum, or an anomaly-based obstruction to such a branch.
