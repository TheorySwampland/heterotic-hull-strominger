# Exact radial matching for one smooth source

There is an exact compact family for one fixed smooth source in the freely forced flat scalar model. Its positive solutions have logarithmically divergent mean, bounded positive minimum, and positive closed coefficient. At every sufficiently large prescribed mean, the same source also admits the standard large-constant solution. Thus unrestricted uniqueness fails for this smooth-source scalar problem.

The source is nonanalytic and is not a source of an allowed bundle on the flat torus or a geometric K3 datum. This is a model construction, not a counterexample to the research proposition. The derivation awaits separate review.

The subsequent [analytic matching analysis](analytic-matching.md) proves that sufficiently collapsed members cannot continue differentiably along the straight source path to any fixed analytic periodic target. This rules out that particular transfer strategy, even with nonradial perturbations, while leaving other analytic constructions open.

## Fixed scalar equation

On the normal real plane write \(s=x_1^2+x_2^2\), and consider

\[
\Delta v+\det D^2\log v=4\sigma(s).
\tag{1}
\]

For radial \(v=v(s)>0\), \(u=\log v\), this is

\[
(sv')'+\bigl(s(u')^2\bigr)'=\sigma(s).
\]

Put \(w=1/v\). If \(h(s)=s^{-1}\int_0^s\sigma(t)\,dt\), the first integral and its reciprocal form are

\[
v'+\frac{(v')^2}{v^2}=h(s),
\qquad
(w')^2-w'=h(s)w^2.
\tag{2}
\]

Conversely, any smooth positive solution of (2) solves (1) with the fixed source

\[
\sigma(s)=(s h(s))'.
\tag{3}
\]

Both roots of (2) will be used, with a smooth transition where they meet.

## One source profile

Choose a smooth \(\rho:[0,\infty)\to[0,1]\) with the following properties:

* \(\rho=\rho_*\) on \([0,1/2]\), where \(\rho_*=1/4\).
* \(\rho\) is nondecreasing on \([1/2,1]\) and equals one on \([1,10]\).
* \(\rho\) is nonincreasing on \([10,12]\) and equals zero for \(s\geq12\).

Smooth step functions provide such a profile, flat at the transition endpoints. Set

\[
W(s)=1+\frac s2,\qquad
h(s)=-\frac{\rho(s)}{4W(s)^2},\qquad
\sigma(s)=(s h(s))'.
\tag{4}
\]

The profile is fixed throughout the family. On the long middle interval,

\[
h(s)=-\frac1{(s+2)^2},
\qquad
\sigma(s)=\frac{s-2}{(s+2)^3}.
\tag{5}
\]

The choice \(\rho_*>0\) makes the closed coefficient strictly positive for each positive core parameter. Choosing \(\rho_*=0\) instead gives the initially proposed exact source-free core \(w=s+\varepsilon\); the same matching proof works, with semipositivity on that open core.

## Incoming branch

For \(0\leq\varepsilon\leq1/4\), solve on \([0,1]\)

\[
w_\varepsilon(0)=\varepsilon,\qquad
w_\varepsilon'
=\frac{1+\sqrt{1-\rho(s)w_\varepsilon^2/W(s)^2}}2.
\tag{6}
\]

The zero-parameter member is used only as a reciprocal limit. The metric candidates have \(\varepsilon>0\). As long as (6) is defined, \(\tfrac12\leq w_\varepsilon'\leq1\), so

\[
\varepsilon+s/2\leq w_\varepsilon(s)\leq\varepsilon+s.
\]

For \(0\leq s\leq1\),

\[
W(s)-w_\varepsilon(s)
\geq1-\frac s2-\varepsilon\geq\frac14.
\tag{7}
\]

The discriminant stays uniformly positive: \(w/W\leq5/6\), so it is at least \(11/36\). Ordinary smooth ODE theory gives a solution on the whole interval, jointly smooth in \(s,\varepsilon\). Its endpoint satisfies

\[
\frac12\leq w_\varepsilon(1)\leq\frac54,\qquad W(1)=\frac32.
\tag{8}
\]

The dependence of \(w_\varepsilon(1)\) on \(\varepsilon\) is strictly increasing: the derivative with respect to the initial value solves a scalar homogeneous variational ODE and stays positive.

## Smooth switch on the linear interval

On \([1,10]\), where \(\rho=1\), introduce

\[
w=W\sin\theta,\qquad
\theta(1)=\arcsin\frac{w_\varepsilon(1)}{W(1)}
\in\left[\arcsin\frac13,\arcsin\frac56\right].
\]

Solve the regular equation

\[
\theta'
=\frac{1+\cos\theta/(1+\sin\theta)}{2W}.
\tag{9}
\]

It is smooth through \(\theta=\pi/2\), with derivative \(1/(2W)\) there. For \(0<\theta<\pi\), its numerator is positive. Define

\[
J(\theta)=\frac\theta2-\log\cos\frac\theta2.
\]

Equation (9) integrates exactly:

\[
J(\theta(s))=J(\theta(1))+\log\frac{W(s)}{W(1)}.
\tag{10}
\]

The function \(J\) increases from zero to infinity on \((0,\pi)\). Moreover,

\[
J(\pi/2)=\frac\pi4+\frac12\log2<\log4,
\qquad
\frac{W(10)}{W(1)}=4.
\]

Consequently every parameter in (8) crosses \(\theta=\pi/2\) at a unique point \(s_*(\varepsilon)\in(1,10)\), and \(\theta(10)\) stays in a compact subinterval of \((\pi/2,\pi)\), uniformly in \(\varepsilon\).

Differentiating \(w=W\sin\theta\), using \(W'=1/2\), gives

\[
w'=\frac{1+\cos\theta}{2},\qquad
(w')^2-w'=-\frac{\sin^2\theta}{4}
=-\frac{w^2}{4W^2}.
\tag{11}
\]

Before the crossing this is the plus root of (2); after it, it is the minus root. The same smooth \(\theta\) parametrizes both sides, so there is no cusp or loss of differentiability. At the crossing,

\[
w=W,\qquad w'=\frac12,\qquad
w''=-\frac1{4W}.
\tag{12}
\]

The switch point is explicitly

\[
W(s_*)=W(1)\exp\!\bigl(J(\pi/2)-J(\theta(1))\bigr).
\]

It decreases strictly with \(\varepsilon\). Thus this family uses a continuum of distinct switch points inside the prescribed linear interval.

## Outgoing branch and constant exterior

At \(s=10\), the ratio \(w/W\) is uniformly bounded by some \(\beta<1\). Continue with the minus root

\[
w'
=\frac{1-\sqrt{1-\rho(s)w^2/W(s)^2}}2.
\tag{13}
\]

As long as \(w<W\), this satisfies \(0\leq w'\leq1/2=W'\). Hence \(W-w\) is nondecreasing and retains a uniform positive lower bound. The discriminant stays uniformly positive on \([10,12]\), so the outgoing ODE is smooth there. It matches (11) smoothly at \(s=10\).

For \(s\geq12\), \(\rho=0\), and (13) gives \(w'=0\). The solution is exactly constant outside that radius. Flatness of the cutoff at the endpoint, or ordinary ODE regularity for the globally smooth minus-root right side, gives a smooth join to this constant.

We have obtained a jointly smooth reciprocal family on \([0,\infty)\times[0,1/4]\), positive for \(\varepsilon>0\), satisfying (2) for the same \(h\) everywhere. The inverse solves (1) for the same \(\sigma\), including at the switch point.

## Positive closed coefficient

Let \(t=w/W\). On the incoming interval,

\[
t'=\frac{w'-t/2}{W}>0.
\]

Since \(\rho'\geq0\), the quantity \(\rho t^2\) is nondecreasing, making the plus-root derivative \(w'\) nonincreasing. On the middle interval, (11) gives \(w''=-\tfrac12\sin\theta\,\theta'<0\).

On the outgoing interval,

\[
w'=\frac{1-\sqrt{1-\rho t^2}}2\leq\frac t2,
\]

so \(t'\leq0\). Together with \(\rho'\leq0\), this makes \(\rho t^2\) nonincreasing and again gives \(w''\leq0\). Thus

\[
0\leq w'\leq1,\qquad w''\leq0
\tag{14}
\]

throughout the profile. For every \(\varepsilon>0\), the upper inequality is strict on the incoming branch because \(\rho_*>0\) and \(w>0\); on the other branches \(w'<1\) is immediate.

The real Hessian of a radial function has eigenvalues \(2w'\) and \(2w'+4s w''\). Therefore

\[
\boxed{\quad I-\frac12D^2w_\varepsilon>0
\quad\text{for every }\varepsilon>0.\quad}
\tag{15}
\]

In the Kähler-surface notation, this is the closed form \(\kappa-2Dw_\varepsilon\). Its smallest eigenvalue at the core tends to zero on the order of \(\varepsilon^2\), so there is no uniform positive lower bound along the family.

## Compact placement and mass

Fix \(0<\delta<\pi^2/12\), for example \(\delta=1/16\). For the physical parameter \(0<e\leq\delta/4\), put

\[
\widetilde w_e(s)=\delta\,w_{e/\delta}(s/\delta),
\qquad
\widetilde h(s)=\delta^{-2}h(s/\delta),
\qquad
\widetilde\sigma(s)=\delta^{-2}\sigma(s/\delta).
\tag{16}
\]

Then (2)–(3) hold with tildes. The reciprocal is constant for \(s\geq12\delta\). The disk of radius \(\sqrt{12\delta}<\pi\) embeds in \(T^2=(\mathbb R/2\pi\mathbb Z)^2\); continuing by that constant gives a smooth periodic \(\widetilde w_e\). The source \(\widetilde\sigma(x_1^2+x_2^2)\) is zero outside the disk and fixed independently of \(e\).

Its integral compatibility is exact:

\[
\int_{T^2}\widetilde\sigma\,dx_1dx_2
=\pi\int_0^\infty (s\widetilde h(s))'\,ds=0.
\tag{17}
\]

The source is nonzero, as seen in (5). It vanishes on an open exterior, so it is not real analytic on the connected torus.

Near the core, uniformly in the small parameter,

\[
\widetilde w_e(s)=e+s+O\bigl(s(e+s)^2\bigr),
\qquad
\frac1{\widetilde w_e(s)}
=\frac1{e+s}+O(s).
\tag{18}
\]

Here the constants may depend on the fixed scale \(\delta\). Formula (18) follows from \(w'=1+O(w^2)\) and the incoming bounds. Thus \(v_e=1/\widetilde w_e\) satisfies

\[
\boxed{\quad
M_e:=\langle v_e\rangle_{T^2}
=\frac1{4\pi}\log(1/e)+O(1).
\quad}
\tag{19}
\]

The minimum stays bounded above and below by positive constants: the unscaled exterior value is between \(1/2\) and \(49/4\), so

\[
\frac4{49\delta}\leq\min_{T^2}v_e\leq\frac2\delta.
\tag{20}
\]

The construction extends to the flat Kähler surface \(T^4\) by independence of the two remaining real coordinates. With \(\psi=\widetilde\sigma\,\kappa^2/2\), it is an exact compact family for the same fixed smooth source in \(Dv\wedge\kappa+2(D\log v)^2=\psi\).

## Two solutions at the same large mean

The map \(e\mapsto M_e\) is continuous and unbounded as \(e\downarrow0\). Its image contains every sufficiently large real number. Each such mean is attained by a solution whose minimum obeys (20).

For the same fixed source, there is also the standard family

\[
V_M=M+\varphi_M,\qquad
\langle\varphi_M\rangle=0,\qquad
\|\varphi_M\|_{C^{2,\beta}}\leq C
\tag{21}
\]

for every sufficiently large \(M\). Set \(t=1/M\) in

\[
\Delta\varphi+\det D^2\log(1+t\varphi)
=4\widetilde\sigma.
\]

At \(t=0\), the mean-zero solution satisfies \(\Delta\varphi_0=4\widetilde\sigma\), and the derivative in \(\varphi\) is the Laplacian, an isomorphism between the mean-zero Hölder spaces. The Hessian determinant has zero torus integral, so the map preserves the mean-zero target. The implicit function theorem gives (21), positivity for large \(M\), and smoothness by elliptic regularity on this branch.

For large \(M\), the bound \(\min V_M=M+O(1)\) distinguishes (21) from the bounded-minimum solution with mean \(M\). Hence the fixed smooth source has at least two positive solutions at every sufficiently large prescribed mean. Both have positive closed coefficient; the collapsing family lacks a uniform lower bound for that coefficient.

Restoring the scalar product normalization \(f=v/M\), \(\alpha'=1/M\), gives two mean-one solutions of

\[
Df\wedge\kappa+2\alpha'(D\log f)^2=\alpha'\psi
\]

for all sufficiently small positive \(\alpha'\), in this freely forced smooth-source model.

## Analytic switch condition

For a negative analytic \(h\) on an interval, define the actual turning curve

\[
\mathcal W(s)=\frac1{2\sqrt{-h(s)}}.
\]

At an interior smooth switch with \(w=\mathcal W\), the discriminant \(1-w^2/\mathcal W^2\) is nonnegative on both sides and vanishes. Its derivative must vanish. Since \(w'=1/2\) at the root merger, this gives

\[
\boxed{\quad \mathcal W'(s_*)=\frac12.\quad}
\tag{22}
\]

If distinct switch points accumulate inside a connected analytic interval, the identity theorem forces \(\mathcal W'=1/2\) throughout that interval, hence \(\mathcal W=s/2+C\) and \(h=-1/(s+2C)^2\). The same conclusion holds when switch points fill an interval. This explains why the present continuum of distinct switches uses a linear turning curve.

It does not follow that a continuum of solution parameters must have distinct switch points. An isolated analytic switch may have a resonance supporting a whole family.

### Shared isolated switch

Write \(t=s-s_*\), set \(w=\mathcal W-t^2u\), and choose the plus root for \(t<0\) and the minus root for \(t>0\). The equation becomes

\[
t u'
=\frac{\mathcal W'-1/2}{t}-2u
+\sqrt{\frac{u}{2\mathcal W}}
\sqrt{1-\frac{t^2u}{2\mathcal W}}
=:F(t,u).
\tag{23}
\]

For \(u(0)=k>0\), with \(b=(2\mathcal W(0))^{-1/2}\),

\[
2k=\mathcal W''(0)+b\sqrt k,\qquad
F_u(0,k)=\nu-2,\qquad
\nu=\frac b{2\sqrt k}.
\]

Integer \(\nu\geq3\) can create a resonance; additional coefficient compatibility is required. There is an explicit compatible example:

\[
\mathcal W(t)=1+\frac t2-\frac{t^2}{36}+\frac{t^3}{144},
\qquad k=\frac1{72}.
\tag{24}
\]

Here \(F(0,k)=0\), \(F_u(0,k)=1\), and \(F_t(0,k)=0\). Substituting \(u=k+tC(t)\) in (23) cancels the order-\(t\) term and gives an ordinary analytic equation \(C'=G(t,C)\), with arbitrary initial value \(C(0)\). Its solutions have \(u>0\) and \(w>0\) near zero, and

\[
w'=\frac12-\frac t{12}+O(t^2).
\]

Every member switches smoothly at the same isolated point \(t=0\). The analytic source \(h=-1/(4\mathcal W^2)\) is fixed. No claim is made that these local branches extend to a global small-core compact family. The example prevents an unjustified distinctness assumption in the analytic switch argument.

## Why the compact radial source is nonanalytic

Suppose a real-analytic periodic lift \(F\) on \(\mathbb R^2\) is radial on any nonempty open annulus. The analytic identity

\[
(x_1\partial_{x_2}-x_2\partial_{x_1})F=0
\]

then holds everywhere. Translating this identity by the two real periods and subtracting the original forces both partial derivatives of \(F\) to vanish. Thus \(F\) is constant.

Accordingly, a nonconstant globally periodic analytic source cannot be made radial on an open annulus and then continued by the radial compact matching used here. This statement is specific to the flat torus. It does not exclude arbitrary analytic K3 sources or nonradial matching.

The smooth construction resolves the fixed-source problem in this enlarged model, including smooth switching, positivity, periodicity, and the same-mean comparison. Its remaining mismatch with the research datum is essential: the allowed flat-torus bundle gives zero source, while the source of the geometric K3 product reduction is analytic. Neither requirement is met by (4).
