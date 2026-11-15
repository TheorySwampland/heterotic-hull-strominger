# Global Cartan primitive and the skew energy

The fiber-integrated anomaly equation has an exact global energy identity. Its Cartan term admits a concrete primitive obtained by contracting the imaginary balanced sector to zero. However, the resulting energy has both signs on positive conformally balanced fields with the same harmonic normalization. One sign can even be adjusted to satisfy the integrated identity at arbitrarily small positive couplings for one fixed datum. These fields fail the local anomaly equation, so this is an obstruction to an energy-only proof, not a counterexample to the research proposition. The derivations await separate review.

## Global primitive

Use the real-coordinate-dependent torus notation of [mixed torus](mixed-torus.md):

\[
H=S+iC(b)>0,\qquad \operatorname{div}S=0,
\qquad b=b_0+\nabla\phi,
\qquad G=\operatorname{adj}H.
\]

The necessary scalar equation obtained from the full anomaly is

\[
\operatorname{div}(S\nabla\phi)+\alpha'\rho(G)=0,
\qquad
\rho(G)\,dx_{123}
=\frac{i}{12}\operatorname{Tr}(G^{-1}dG)^3.
\tag{1}
\]

All derivatives in this note act on the real three torus. Define the positive homotopy

\[
H_t=S+itC(b),\qquad G_t=\operatorname{adj}H_t,
\qquad 0\leq t\leq1.
\]

Indeed \(H_t=(1-t)S+tH\), and both endpoints are positive. Put

\[
A_t=G_t^{-1}dG_t,\qquad
V_t=G_t^{-1}\partial_tG_t.
\]

The Maurer–Cartan and variation identities are

\[
dA_t=-A_t^2,
\qquad
\partial_tA_t=dV_t+[A_t,V_t].
\]

Graded cyclicity gives

\[
\partial_t\operatorname{Tr}(A_t^3)
=3d\operatorname{Tr}(V_tA_t^2).
\tag{2}
\]

For example, the commutator contribution has zero trace, and \(d(A_t^2)=0\), so the right side is \(3\operatorname{Tr}(dV_tA_t^2)\).

At \(t=0\), the matrix \(G_0\) is real symmetric positive. Its derivative matrices can be conjugated to real symmetric matrices by \(G_0^{-1/2}\). The alternating cubic trace therefore vanishes pointwise: it is a multiple of the trace of a real symmetric matrix times a real skew-symmetric commutator. Integrating (2) proves the explicit primitive formula

\[
\boxed{
\gamma=\frac{i}{4}\int_0^1\operatorname{Tr}(V_tA_t^2)\,dt,
\qquad
d\gamma=\rho(G)\,dx_{123}.
}
\tag{3}
\]

The form is globally defined and real. This formula refines the contractibility argument for exactness: it expresses the primitive directly in the real and imaginary balanced coefficients, without choosing a logarithm chart or a local potential.

## Exact skew energy identity

Multiply (1) by the periodic function \(\phi\) and integrate. Since \(\operatorname{div}S=0\),

\[
\boxed{
E:=\int_{T^3}\nabla\phi\cdot S\nabla\phi\,dx
=\alpha'\int_{T^3}\phi\rho(G)\,dx
=-\alpha'\int_{T^3}d\phi\wedge\gamma.
}
\tag{4}
\]

The left side is nonnegative, and vanishes only when \(\phi\) is constant. The identity is invariant under adding a constant to \(\phi\), because \(\int\rho=0\).

A tempting rigidity argument would show that the right side is nonpositive from positivity, balance, or harmonic normalization. The following global periodic calculation rules out that inference. It uses no varying real matrix and therefore is not merely a repetition of the local mixed-commutator obstruction.

## Opposite signs in one harmonic normalization

Let all three real periods be \(2\pi\), and use normalized averages \(\langle\cdot\rangle\). Set

\[
\Phi_d(x)=\cos x_1+\cos x_2+\cos x_3
+d\cos(x_1+x_2+x_3),
\qquad d\in\{-1,1\},
\]

\[
\phi_d=\varepsilon\Phi_d,\qquad
b_d=\nabla\phi_d,\qquad H_d=I+iC(b_d).
\]

For sufficiently small common \(\varepsilon>0\), both matrices are positive. For instance, \(|b_d|\leq2\sqrt3\varepsilon<1\) is sufficient. They are conformally balanced because \(b_d\) is a gradient.

The skew-sector calculation gives

\[
\rho(G_d)=\frac12 K(b_d)\det D^2\phi_d,
\qquad K(b)=\frac{1+|b|^2}{(1-|b|^2)^2}.
\]

An exact trigonometric integral is

\[
\left\langle\Phi_d\det D^2\Phi_d\right\rangle=-\frac d2.
\tag{5}
\]

To compute it, write \(c_j=\cos x_j\), \(c_T=\cos(x_1+x_2+x_3)\). The rank-one determinant formula gives

\[
\det D^2\Phi_d
=-c_1c_2c_3-dc_T(c_1c_2+c_2c_3+c_3c_1).
\]

The only nonzero averaged products after multiplication by \(\Phi_d\) are the four copies of

\[
\langle c_Tc_1c_2c_3\rangle=\frac18,
\]

with coefficient \(-d\), proving (5). Since \(K(\varepsilon\nabla\Phi_d)=1+O(\varepsilon^2)\) uniformly,

\[
\boxed{
W_d:=\langle\phi_d\rho(G_d)\rangle
=-\frac d4\varepsilon^4+O(\varepsilon^6).
}
\tag{6}
\]

Thus \(W_+<0\) and \(W_->0\) for every sufficiently small common \(\varepsilon\).

The two metric averages are exactly equal, not just equal to leading order. By \(G=I-bb^T-iC(b)\) and elementary Fourier orthogonality,

\[
\langle b_d\rangle=0,
\qquad
\langle b_db_d^T\rangle
=\frac{\varepsilon^2}{2}(I+\mathbf1\mathbf1^T),
\]

so

\[
\boxed{
\langle G_+\rangle=\langle G_-\rangle
=Q:=I-\frac{\varepsilon^2}{2}(I+\mathbf1\mathbf1^T)>0.
}
\tag{7}
\]

Choose the fixed flat reference form with coefficient matrix \(Q\). Harmonic projection for that reference is coefficientwise torus averaging, so both positive balanced fields obey \(H_0\omega_d=\omega_0\). They satisfy the same harmonic normalization and have opposite signs in (6).

They are not anomaly solutions. In particular, the curvature-corrected expression in the original question need not be pluriclosed off shell and is not being assigned an Aeppli class here. The assertion concerns the harmonic normalization, equivalently the always-pluriclosed projected form \(P_0\omega_d\), which every actual normalized solution would satisfy.

## An integrated balance at arbitrarily small coupling

The positive sign in (6) can be made to satisfy the necessary identity (4) at arbitrarily small positive couplings, without solving the scalar or full anomaly equation.

Fix the \(d=-1\) field and its reference \(Q\) once. For positive integers \(m\), set

\[
\phi_m(x)=\frac1m\phi_-(mx),
\qquad b_m(x)=b_-(mx),\qquad G_m(x)=G_-(mx).
\]

All fields remain positive and balanced and have average \(Q\). Their normalized Dirichlet energies are equal:

\[
E_m=\langle|\nabla\phi_m|^2\rangle
=E_1=3\varepsilon^2.
\]

The cubic density scales as \(\rho(G_m)(x)=m^3\rho(G_-)(mx)\), hence

\[
W_m=\langle\phi_m\rho(G_m)\rangle=m^2W_->0.
\]

Choose

\[
\alpha'_m=\frac{E_1}{m^2W_-}\downarrow0.
\tag{8}
\]

Then \(E_m=\alpha'_mW_m\) exactly for the same fixed reference data. Nevertheless the fields are nonconstant and have constant real balanced part, so [skew-sector rigidity](skew-sector.md) proves that none solves the local scalar condition (1), and therefore none solves the full system.

This establishes the precise limitation of (4): even positivity, balance, harmonic normalization, and the exact global integrated equality together do not imply local anomaly or rigidity. Replacing the full equation by this energy test would discard essential information.

## Remaining global route

The primitive (3) is available for pairing with the other anomaly components or for deriving estimates in a more restrictive class. But an unconditional sign of the skew energy cannot be supplied by the current kinematic hypotheses. A successful proof must use additional local anomaly relations to control the Cartan term, or another mechanism that does not reduce the system to (4). No such sign or complete rigidity theorem for the mixed family has been obtained here.
