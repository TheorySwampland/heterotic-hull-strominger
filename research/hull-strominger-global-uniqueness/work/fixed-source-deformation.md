# Fixed-source deformation and periodic compatibility

The fixed-source deformation is locally solvable in the flat two-real-coordinate model: every analytic source admits a convergent family with the prescribed concentrating divisor. This extends the earlier radial ODE to arbitrary analytic dependence on the two normal coordinates. The global periodic extension remains open.

The first global correction has an explicit double-divergence operator. It is injective on real-analytic periodic functions, but no theorem places the required forcing in its range. Cartan interpolation supplies holomorphic functions with specified divisor jets; it does not solve this differential range problem. These results are exploration derivations awaiting separate review.

The subsequent [tangential calculation](tangential-linear.md) shows that joint parameter analyticity does not extend automatically to tangentially varying sources: even an entire tangential forcing can make the linearized parameter series diverge. The local theorem below retains its two-normal-variable scope. A separate [radial matching construction](radial-matching.md) gives exact compact families for one smooth nonanalytic source, without solving the analytic periodic range problem here.

## Model and normalization

Use real coordinates \(x=(x_1,x_2)\), \(s=|x|^2\), and

\[
\mathcal F(v)=\Delta v+\det D^2\log v.
\]

The fixed-source equation is

\[
\mathcal F(v)=4\sigma(x).
\tag{1}
\]

The reciprocal \(w=1/v\) from [analytic limit](analytic-limit.md) has a quadratic zero and a local representation \(w=s e^{s^2H_0}\). Its smooth global regularization has a varying source. To keep a source fixed, use the local normalized family

\[
q=s+\varepsilon,\qquad
w_\varepsilon=q e^{q^2H_\varepsilon},\qquad
v_\varepsilon=q^{-1}e^{-q^2H_\varepsilon}.
\tag{2}
\]

The unknown \(H_\varepsilon\) is required to be analytic across the full moving complex divisor \(q=0\), not merely where the real reciprocal is positive. For real \(\varepsilon>0\), a real \(H_\varepsilon\) gives \(v_\varepsilon>0\).

## Local same-source theorem

**Proposition.** For every real-analytic germ \(\sigma(x_1,x_2)\), there are a spatial neighborhood and \(\varepsilon_0>0\) on which (2) solves (1) for every \(0<\varepsilon<\varepsilon_0\), with \(H_\varepsilon\) jointly real analytic in \(x,\varepsilon\), including at \(\varepsilon=0\). If a singular germ \(w_0=s e^{s^2H_0}\) already solves the equation with this source, the family agrees with that germ at zero parameter after shrinking the neighborhood.

The proof gives convergence of the deformation, not just formal source-jet matching.

On every smaller fixed real disk, \(v_\varepsilon=(s+\varepsilon)^{-1}+O(s+\varepsilon)\), so its integral is \(\pi\log(1/\varepsilon)+O(1)\). The local fixed-source family therefore retains logarithmically divergent mass.

### Linear operator

The linear part of the source map at \(H=0\) is

\[
L_\varepsilon H=
12H+12x\cdot\nabla H+(\varepsilon-3s)\Delta H
+4x^T(D^2H)x.
\tag{3}
\]

Put \(\zeta=x_1+ix_2\), \(\eta=x_1-ix_2\). At zero parameter,

\[
L_0(\zeta^a\eta^b)
=\lambda_{ab}\zeta^a\eta^b,
\qquad
\lambda_{ab}=4(a^2-ab+b^2+2a+2b+3)>0.
\tag{4}
\]

Thus no analytic homogeneous mode is resonant. The parameter term is \(\varepsilon\Delta\), with \(\Delta=4\partial_\zeta\partial_\eta\). Its composition with the diagonal inverse is a backward coefficient shift:

\[
(L_0^{-1}\Delta h)_{ab}
=\frac{4(a+1)(b+1)}{\lambda_{ab}}h_{a+1,b+1}.
\tag{5}
\]

The multiplier is less than one because

\[
\frac{\lambda_{ab}}4-(a+1)(b+1)
=(a-b)^2+a+b+2>0.
\tag{6}
\]

### Analytic norm and convergence

Scale \(x=RX\), \(\varepsilon=R^2t\), set \(Q=|X|^2+t\), and write \(h(X,t)=H(RX,R^2t)\). All norms below use the complexified coordinates \(\zeta=X_1+iX_2\), \(\eta=X_1-iX_2\) on the unit bidisk. Define

\[
\|h\|_j=\sum_{a,b\geq0}(1+a+b)^j|h_{ab}|,
\qquad j=0,2.
\tag{7}
\]

Both coefficient spaces are Banach algebras. Second derivatives map the \(j=2\) space boundedly to the \(j=0\) space. Equations (4)–(6), including the ratio of the output and input weights in (7), give

\[
\|L_0^{-1}\|_{0\to2}\leq1,\qquad
\|L_0^{-1}\Delta\|_{2\to2}\leq1.
\]

For any fixed \(\tau<1\), the Neumann series therefore gives

\[
\|L_t^{-1}\|_{0\to2}\leq(1-\tau)^{-1},
\qquad |t|\leq\tau.
\tag{8}
\]

There is also an exact nonlinear decomposition. Put

\[
E_R(Q,h)=
\frac{e^{-R^4Q^2h}-1+R^4Q^2h}{R^8Q^2},
\]

with its removable extension at \(Q=0\) and \(R=0\), where the latter limit is \(Q^2h^2/2\). Directly,

\[
v=R^{-2}Q^{-1}-R^2Qh+R^6Q E_R(Q,h),
\qquad
\log v=-\log(R^2Q)-R^4Q^2h.
\]

The pure profile has zero source. Expanding the two-dimensional Hessian determinant leaves the exact equation

\[
L_t h+R^4\mathcal N_R(h,t)=4\sigma(RX),
\tag{9}
\]

\[
\mathcal N_R(h,t)
=\Delta[Q E_R(Q,h)]+\det D^2(Q^2h).
\tag{10}
\]

All derivatives in (9)–(10) are in \(X\). Apparent poles along \(Q=0\) have cancelled.

On a fixed bounded ball in the \(j=2\) space, (10) is an analytic, locally Lipschitz map to the \(j=0\) space, uniformly for bounded small \(R\) and \(|t|\leq\tau\). This uses only Banach-algebra multiplication, the analytic exponential, and at most two derivatives. An analytic source has bounded \(\|\sigma(RX)\|_0\) for sufficiently small \(R\).

Choose a ball containing \(4L_t^{-1}\sigma(RX)\) uniformly in \(t\). The map

\[
h\longmapsto L_t^{-1}
\left(4\sigma(RX)-R^4\mathcal N_R(h,t)\right)
\]

maps that ball to itself and is a contraction when \(R\) is sufficiently small. Uniform contraction and analytic parameter dependence give \(h\) analytic jointly in \(\zeta,\eta,t\). Real symmetry of the equation and uniqueness give the required real-valued family on the physical slice. This proves the proposition.

For a pre-existing analytic \(H_0\), its rescaled coefficient norm stays bounded as \(R\to0\). At \(t=0\) it solves the same contraction equation and hence equals the constructed solution. The family therefore deforms the given normalized singular germ, rather than substituting a different local source or reciprocal.

The inverse in (8) does not impose arbitrary boundary values on a real disk. Analyticity across the moving complex divisor selects a particular continuation and its boundary trace. The real-domain angular resonances and the absence of a usual elliptic inverse recorded in [tube matching](compact-matching.md) are not removed by this local analytic result.

## First source constraint at the core

Write \(H_\varepsilon=H_0+\varepsilon H_1+\cdots\). At \(x=0,\varepsilon=0\), the nonlinear remainder in the unscaled source map starts at second order in \(\varepsilon\). Equation (3) therefore gives the exact first relation

\[
\boxed{\quad H_1(0)=-\frac{\Delta H_0(0)}{12}.\quad}
\tag{11}
\]

There is no local compatibility condition on \(H_0\): its first parameter coefficient can satisfy (11). But keeping a selected cubic profile coefficient unchanged by interpolation does not, by itself, keep the source unchanged.

For example, the Cartan family in [analytic limit](analytic-limit.md) has
\(H_\varepsilon=-c+qG_\varepsilon+O(q^2)\).
At zero parameter,
\(\Delta H_0(0)=4G_0(0)\), whereas this fixed-coefficient prescription gives
\(\partial_\varepsilon H_\varepsilon(0)|_0=G_0(0)\).
Unless \(G_0(0)=0\), it fails (11). Allowing a correction to the logarithmic unit of order \(\varepsilon q^2\) supplies the missing first coefficient. Restricting every correction to order \(\varepsilon q^3\) would unnecessarily freeze it.

## Global linearized unit equation

Let \(w\) be a periodic analytic reciprocal from [analytic limit](analytic-limit.md), with its source smooth across the quadratic zero. Define

\[
p=\nabla w,\qquad H=D^2w,\qquad C=\operatorname{cof}H,
\qquad Q=(p\cdot p)I-p\otimes p.
\]

A logarithmic-unit variation has the form

\[
\delta w=w^3P,\qquad
\delta v=-wP,\qquad
\delta\log v=-w^2P.
\]

Let \(\mathscr S(w)=\mathcal F(1/w)/4\) denote the source. Since

\[
\operatorname{cof}D^2(-\log w)=-C/w+Q/w^2,
\]

all singular coefficients cancel in its variation:

\[
4D\mathscr S_w[w^3P]
=-\Delta(wP)
-\operatorname{cof}D^2(-\log w):D^2(w^2P)
=\mathcal T_wP,
\tag{12}
\]

\[
\begin{aligned}
\mathcal T_wP
={}&A_w:D^2P+(4C-2I)p\cdot\nabla P
+(4\det H-\Delta w)P,\\
A_w={}&w(C-I)-Q.
\end{aligned}
\tag{13}
\]

These coefficients are analytic on the whole torus, including at \(w=0\). The cofactor divergence identity and the elementary identity
\(\operatorname{div}Q=-Cp\) give

\[
\operatorname{div}A_w=(2C-I)p,\qquad
\operatorname{div}\operatorname{div}A_w=4\det H-\Delta w.
\]

Consequently

\[
\boxed{\quad
\mathcal T_wP=\partial_i\partial_j\bigl((A_w)_{ij}P\bigr),
\qquad
\mathcal T_w^*\phi=A_w:D^2\phi.
\quad}
\tag{14}
\]

This is a nonsingular differential operator, not an elliptic one. At the core \(w=s\),

\[
A_s=4x\otimes x-3sI,
\qquad
\mathcal T_s=L_0.
\tag{15}
\]

The principal matrix has opposite signs in the radial and angular directions away from the origin. At a positive global maximum of \(w\), \(p=0\) and \(H\leq0\), so \(A_w=w(C-I)\) is negative definite. Its type therefore cannot be treated as uniformly elliptic on the torus.

### Injectivity in the analytic class

Despite that type change, the analytic homogeneous unit kernel vanishes.

**Proposition.** If \(w\) is real analytic, \(w=s+O(|x|^3)\) at a zero, and \(P\) is a periodic real-analytic function satisfying \(\mathcal T_wP=0\), then \(P=0\).

If \(P\) were nonzero near the core, let \(P_n\) be its first nonzero homogeneous term. The principal coefficients of \(\mathcal T_w-\mathcal T_s\), its first-order coefficients, and its zeroth-order coefficient vanish to orders at least three, two, and one, respectively. Thus its lowest-degree equation is
\(L_0P_n=0\). Every eigenvalue in (4) is positive, a contradiction. Hence every Taylor coefficient vanishes. Analyticity first gives \(P=0\) near the zero, then on the connected torus.

This does not assert injectivity on arbitrary smooth functions, which may be flat at the core without being identically zero. It also does not give surjectivity onto analytic functions of mean zero.

## Periodic range condition

Let \(\bar w_\varepsilon\) be the joint periodic Cartan family, with source \(\bar\sigma_\varepsilon\), and put \(w=\bar w_0\), \(\sigma_0=\bar\sigma_0\). Seek a correction preserving the moving divisor:

\[
w_\varepsilon
=\bar w_\varepsilon
\exp\left(\bar w_\varepsilon^2
\sum_{n\geq1}\varepsilon^nP_n\right).
\tag{16}
\]

At first order, exact independence of the source requires

\[
\boxed{\quad
\mathcal T_wP_1=-4\left.\partial_\varepsilon
\bar\sigma_\varepsilon\right|_{\varepsilon=0}.
\quad}
\tag{17}
\]

Its right side is analytic and has integral zero. The latter follows from the exact zero integral of every source in the uncorrected periodic family, not from an approximate residual estimate.

More generally, every periodic sufficiently regular solution of
\(\mathcal T_w^*\phi=0\) imposes the necessary condition

\[
\int_T\phi\,g=0
\qquad\text{whenever }\mathcal T_wP=g.
\tag{18}
\]

Constants give the already satisfied mean condition. No argument here proves that they are the only relevant global obstructions, or that (18) is sufficient. Nor is a global periodic inverse in an analytic function space supplied. Analytic injectivity shows that a correction solving (17), if one exists, is unique.

At higher parameter orders the same operator appears:

\[
\mathcal T_wP_n=-4R_n,
\tag{19}
\]

where \(R_n\) is determined by the uncorrected family and earlier coefficients. Each forcing has integral zero: truncated periodic unit corrections still give positive reciprocals for small positive parameter and exactly zero total source, so the coefficient identity persists at every order. This alone does not put \(R_n\) in the operator's range.

Cartan's theorem B cannot be applied directly to (17) or (19). It extends sections of coherent holomorphic modules and the quotient ideals specifying the divisor jets. The kernel of a nonzero differential operator such as \(\mathcal T_w\) is not an \(\mathcal O\)-module: multiplication by an arbitrary holomorphic function introduces derivative terms. A periodic differential inverse or a separate continuation theorem is needed.

### Analytic adjoint bound

For the normalized Cartan reciprocal \(w=s+O(|x|^6)\), the analytic adjoint germs can be counted exactly.

**Proposition.** The local real-analytic solution space of \(A_w:D^2\phi=0\) at the core has dimension six. Its germs are uniquely specified by the six resonant coefficients corresponding to

\[
1,\quad x_1,\quad x_2,\quad sx_1,\quad sx_2,\quad s^2.
\]

Every such choice gives a convergent analytic germ. The space of globally periodic real-analytic adjoint solutions has dimension at most four, including the constants.

For the model coefficient, write \(J_s=A_s:D^2\). On a homogeneous degree-\(n\) angular mode \(m\), its multiplier is \(n(n-4)+3m^2\). Equivalently,

\[
J_s(\zeta^a\eta^b)
=\mu_{ab}\zeta^a\eta^b,\qquad
\mu_{ab}=4(a^2-ab+b^2-a-b).
\tag{20}
\]

The only zero eigenvalues occur for
\((a,b)=(0,0),(1,0),(0,1),(2,1),(1,2),(2,2)\).
These are exactly the six real modes displayed above. All remaining eigenvalues are nonzero and grow quadratically with total degree.

The normalized reciprocal gives \(A_w=A_s+O(|x|^6)\). Hence the perturbation of the operator raises homogeneous degree by at least four and cannot force any resonant coefficient. For convergence, scale \(x=RX\):

\[
R^{-2}A_w(RX):D_X^2
=J_s+R^4E_R(X):D_X^2,
\]

where \(E_R\) has analytic coefficients vanishing to degree at least six, uniformly bounded on a small unit bidisk. In the coefficient norms (7), the inverse of \(J_s\) on the nonresonant complement is bounded from the unweighted space to the two-derivative space. The term \(E_R:D^2\phi\) has no resonant coefficient. For any chosen resonant polynomial \(r\), the equation

\[
\phi=r-R^4
\left(J_s\big|_{\rm nonres}\right)^{-1}
\left(E_R:D^2\phi\right)
\]

is therefore a contraction for small \(R\). It produces a unique convergent germ with those six coefficients. Real symmetry gives the asserted real dimension.

Let \(K_{\rm per}\) denote the global periodic analytic adjoint kernel, embedded into this six-dimensional germ space. The two affine germs \(x_1,x_2\) solve the adjoint equation exactly for every coefficient matrix \(A_w\), since their Hessians vanish. Their span intersects \(K_{\rm per}\) only at zero: if a periodic analytic function agreed locally with \(a x_1+b x_2\), analytic continuation on the universal cover would make it affine everywhere, and its two periods force \(a=b=0\). Thus

\[
\boxed{\quad
1\leq\dim_{\mathbb R}K_{\rm per}\leq6-2=4.
\quad}
\tag{21}
\]

No nonconstant periodic adjoint solution is constructed here; the dimension may be smaller. This bounds only the analytic periodic adjoint tests in (18). It does not establish that the range is closed, that every obstruction is represented by such a test, or that smooth or distributional adjoint solutions satisfy the same bound.

### Pairing with the core opening

For the normalized fixed-center family, the first adjoint pairing is an explicit core coefficient. Use unnormalized Lebesgue measure \(dx_1dx_2\) on the \(2\pi\)-periodic torus.

**Proposition.** Let \(\bar w_\varepsilon\) be a joint periodic family with smooth sources \(\bar\sigma_\varepsilon\), having local form
\(\bar w_\varepsilon=q e^{q^2H_\varepsilon}\), \(q=s+\varepsilon\).
Let \(\phi\) be a periodic analytic solution of the adjoint equation at \(w=\bar w_0\). Write its core expansion as

\[
\phi=c_0+\ell\cdot x+s(\beta\cdot x)+c_4s^2+O(|x|^5).
\]

Then

\[
\boxed{\quad
\int_T\phi\,
\left(4\left.\partial_\varepsilon\bar\sigma_\varepsilon\right|_0\right)
\,dx_1dx_2=8\pi c_4.
\quad}
\tag{22}
\]

In particular, a periodic analytic adjoint with \(c_4\ne0\) obstructs the first regular unit correction (17) for this normalized opening. The existence of such a global mode is not asserted.

To compute the pairing, put \(\dot w=\partial_\varepsilon\bar w_\varepsilon|_0\). Direct differentiation gives

\[
\frac{\dot w}{w^3}
=s^{-3}e^{-2s^2H_0}
\left(1+2s^2H_0+s^3\dot H_0\right)
=s^{-3}+P_{\rm reg},
\tag{23}
\]

where \(P_{\rm reg}\) is analytic. In particular, the apparent \(s^{-1}\) term cancels. If \(h=H_0(0)\), expansion of (13) at \(w=s+s^3H_0+O(s^5)\) gives

\[
A_w=A_s+7h\,s^3I+O(|x|^7).
\]

Consequently, for \(M=A_w(\dot w/w^3)\),

\[
M=M_{\rm sing}+7hI+O(r),
\qquad
M_{\rm sing}=A_s s^{-3}
=4x\otimes x\,r^{-6}-3I\,r^{-4}.
\tag{24}
\]

The remainder has bounded first derivatives. One checks directly that
\(\operatorname{div}M_{\rm sing}=0\) off the origin. On that punctured set,

\[
\partial_i\partial_jM_{ij}
=4\left.\partial_\varepsilon\bar\sigma_\varepsilon\right|_0.
\]

Integrate over \(\Omega_r=T\setminus B_r\). The formal adjoint equation removes the interior term in the twice-integrated Green identity:

\[
\int_{\Omega_r}\phi\,\partial_i\partial_jM_{ij}
=\int_{\partial\Omega_r}
\left[
\phi\,\operatorname{div}M\cdot n
-\nabla\phi\cdot Mn
\right].
\tag{25}
\]

The normal on this inner boundary is \(n=-e_r\). Since
\(M_{\rm sing}n=-r^{-4}e_r\), the singular contribution is

\[
r^{-3}\int_0^{2\pi}\partial_r\phi(r,\theta)\,d\theta.
\]

The linear and cubic terms have zero angular average. The quartic term contributes \(8\pi c_4\), and the higher terms tend to zero. The bounded correction in (24) and its divergence also give vanishing boundary contributions. The left side converges because the source derivative is smooth, proving (22) with the displayed positive sign.

All periodic analytic adjoint tests for this first forcing therefore evaluate the same quartic-core functional. If that functional vanishes on the whole periodic analytic adjoint kernel, those particular necessary conditions are satisfied; range membership still does not follow.

The fixed-center normalization is material. If the approximate family is also translated by a core velocity \(a\), namely
\(\bar w_\varepsilon(x-\varepsilon a)\), its derivative acquires
\(-a\cdot\nabla w\), and its source derivative acquires
\(-a\cdot\nabla\sigma_0\). The corresponding singular quotient is
\(-2(a\cdot x)s^{-3}\) plus an analytic term. Applying (25) to this term gives
\(-4\pi a\cdot\beta\). Thus the more general necessary pairing is

\[
\int_T\phi\,4\left(
\left.\partial_\varepsilon\bar\sigma_\varepsilon\right|_0
-a\cdot\nabla\sigma_0
\right)
=8\pi c_4-4\pi a\cdot\beta.
\tag{26}
\]

This qualification prevents treating a fixed-center obstruction as an exclusion of all moving-core deformations. No global adjoint mode or choice of velocity satisfying every compatibility condition is provided here.

There is a useful conditional consequence if the periodic analytic adjoint kernel attains its upper dimension four. Modulo constants, the map
\[
\phi\longmapsto(\beta_1,\beta_2,c_4)
\]
is injective: zero image would leave only an affine germ, and periodicity makes that germ constant. In the dimension-four case the map is therefore onto \(\mathbb R^3\). In particular there is a periodic adjoint with \(\beta=0\) and \(c_4\ne0\). Equation (26) then obstructs every core velocity \(a\).

Thus a maximal periodic analytic adjoint kernel would exclude a first-order opening within this normalized moving-divisor class, even after translations and regular logarithmic-unit corrections. The dimension-four case has not been established for the constructed source. Nor does this conditional statement classify other possible local core geometries or remove the unresolved differential range problem when the compatibility conditions vanish.

## Remaining step

Locally, the complete same-source series converges and preserves positivity for positive parameter. Globally, the first unresolved requirement is a periodic analytic solution of (17); formal higher orders and their convergence come afterward. The local solution determines its boundary trace, so it cannot be glued to an arbitrary exterior extension while retaining the fixed source.

This work therefore isolates the fixed-source gap more precisely, without promoting the analytic residual estimates to existence. It remains a flat two-real-coordinate model. Realization by a fixed geometric source on K3, and the larger elliptic-invariant system described in [elliptic K3 reduction](elliptic-k3.md), are additional requirements for a counterexample to the research proposition.
