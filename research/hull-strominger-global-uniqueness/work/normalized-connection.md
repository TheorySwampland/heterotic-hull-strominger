# Connection counterexample with fixed harmonic mean

Date: 2026-11-15. The off-shell connection counterexample can be placed on one fixed complex three torus with one fixed full harmonic mean, rather than only a fixed total mass. For every fixed \(p\geq1\), its weighted connection-to-torsion energy ratio still diverges. Thus conformal balance and the exact harmonic normalization together do not imply the proposed universal connection estimate. The metrics do not solve anomaly; the original uniqueness proposition remains unresolved. This is an exploration derivation awaiting independent review.

## Surface input and moment

Use the positive Kähler surface metrics \(K_\delta\) constructed in [complex connection counterexample](complex-connection.md), before adding the third elliptic factor. Put

\[
\rho_\delta=\det K_\delta,\qquad
e_\delta=|A_{K_\delta}|_{K_\delta}^2,\qquad
q_\delta=|\partial\log\rho_\delta|_{K_\delta}^2.
\]

The input provides a uniform lower bound \(\rho_\delta\geq c>0\) and

\[
\int\rho_\delta q_\delta\,dV_0
\leq C(1+\log(1/\delta)).
\tag{1}
\]

There is also a shrinking normal shell, over one fixed tangential annulus, on which \(\rho_\delta\) is bounded above and below independently of \(\delta\), and

\[
\int_{\mathrm{shell}}e_\delta\,dV_0\geq c\delta^{-1/3}.
\tag{2}
\]

All averages below use normalized flat volume. Choose the cutoff functions in that construction invariant under the individual involutions \(z\mapsto-z\) and \(w\mapsto-w\); radial cutoffs inside the coordinate disks and constants outside them have this property. The periodic Poisson solution can be chosen with the same symmetry. The diagonal coefficients of \(K_\delta\) and \(\rho_\delta\) are even under each involution, whereas the off-diagonal coefficient changes sign. Consequently

\[
\overline{K_\delta}=
B=\operatorname{diag}(b_1,b_2),\qquad
\overline{\rho_\delta K_\delta}
=\operatorname{diag}(m_1(\delta),m_2(\delta)).
\tag{3}
\]

Here \(b_1=\ell_0>0\) and \(b_2=\kappa>0\) are the fixed class coefficients. Kähler cohomology gives

\[
\overline{\rho_\delta}=V=b_1b_2
\tag{4}
\]

for every \(\delta\). The first coefficient \((K_\delta)_{z\bar z}\) is uniformly bounded above, so (4) gives \(m_1(\delta)\leq C\).

In contrast,

\[
m_2(\delta)\geq c\delta^{-1}\longrightarrow\infty.
\tag{5}
\]

Indeed, on a fixed positive-area region of the first elliptic curve, the construction has \(b=b_*>0\), \(\ell=L>0\), and zero off-diagonal coefficient. In the inner normal disk, with \(t=|w|^2\), \(d=\delta^2\), and \(d\leq t\leq r_0^2\),

\[
(K_\delta)_{w\bar w}\geq c\,t^{-3/4},
\qquad
\rho_\delta=L(K_\delta)_{w\bar w}.
\]

Hence \(\rho_\delta(K_\delta)_{w\bar w}\geq c t^{-3/2}\), whose radial integral is at least \(c d^{-1/2}=c\delta^{-1}\). All moments are continuous in \(\delta>0\).

## A balanced parameter

On the product with a fixed third elliptic curve of coordinate \(\zeta\), add a positive constant \(T\) to the last entry of the balanced matrix:

\[
H_{\delta,T}
=\begin{pmatrix}
\operatorname{adj}K_\delta&0\\
0&\rho_\delta+T
\end{pmatrix},
\qquad
G_{\delta,T}=\operatorname{adj}H_{\delta,T}
=\begin{pmatrix}
(\rho_\delta+T)K_\delta&0\\
0&\rho_\delta
\end{pmatrix}.
\tag{6}
\]

Both matrices are positive. The two-dimensional Kähler cofactor is divergence free, while the last row is independent of \(\zeta\). Thus \(H_{\delta,T}\) is a balanced matrix exactly, for every \(T\geq0\).

Let \(a=\rho_\delta+T\), \(u=\log\rho_\delta\), and \(s=\rho_\delta/a\). Normalize the fixed holomorphic volume form by an irrelevant constant so that

\[
\omega_{\delta,T}=a\omega_{K_\delta}+\rho_\delta E_\zeta,
\qquad
f_{\delta,T}=(\det G_{\delta,T})^{-1/2}
=\frac1{\rho_\delta a}.
\tag{7}
\]

The additional constant \(T\) will adjust the mean without destroying the energy separation.

## Energy with the additional parameter

Relative to the fixed flat holomorphic frame, the Chern connection is block diagonal:

\[
A_{G_{\delta,T}}
=\operatorname{diag}
\left(A_{K_\delta}+s\,\partial u\,I_2,\ \partial u\right).
\]

Using \(\operatorname{Tr}A_{K_\delta}=\partial u\) and the base metric \(aK_\delta\), its norm is

\[
|A_{G_{\delta,T}}|_{G_{\delta,T}}^2
=a^{-1}\left[e_\delta+(1+2s+2s^2)q_\delta\right].
\tag{8}
\]

Also

\[
\partial\omega_{\delta,T}
=\partial\rho_\delta\wedge\omega_{K_\delta}
+\partial\rho_\delta\wedge E_\zeta.
\]

These two three-form components are orthogonal. The first uses three base indices; the second uses one base index and the two fiber indices. Their scaling gives

\[
|\partial\omega_{\delta,T}|_{G_{\delta,T}}^2
=a^{-1}(1+s^2)q_\delta.
\tag{9}
\]

Since \(dV_{G_{\delta,T}}=\rho_\delta^2a^2dV_0\), the common density factor for the \(f^p\)-weighted energies is

\[
W_{\delta,T,p}=\rho_\delta^{\,2-p}a^{\,1-p}.
\]

Equations (8)–(9) therefore yield the exact ratio

\[
\mathcal R_p(\delta,T)=
\frac{\int W_{\delta,T,p}
\left[e_\delta+(1+2s+2s^2)q_\delta\right]dV_0}
{\int W_{\delta,T,p}(1+s^2)q_\delta\,dV_0}.
\tag{10}
\]

For every fixed \(p\geq1\) and every \(T\geq1\),

\[
W_{\delta,T,p}
\leq T^{1-p}\rho_\delta^{\,2-p}
\leq c^{\,1-p}T^{1-p}\rho_\delta.
\]

Thus (1) bounds the denominator in (10) by
\(C_pT^{1-p}(1+\log(1/\delta))\). On the shell in (2), \(\rho_\delta\) stays in one fixed positive compact interval, so

\[
W_{\delta,T,p}\geq c_pT^{1-p}.
\]

The numerator is consequently at least \(c_pT^{1-p}\delta^{-1/3}\). Hence, uniformly for all \(T\geq1\),

\[
\boxed{\quad
\mathcal R_p(\delta,T)
\geq
\frac{c_p\delta^{-1/3}}{1+\log(1/\delta)}
\longrightarrow\infty.
\quad}
\tag{11}
\]

In particular, the parameter can tend to infinity as rapidly as needed for the normalization.

## Exact mean normalization

Fix once and for all a positive number \(r>b_2/b_1\). From (3)–(6),

\[
\overline{G_{\delta,T}}
=\operatorname{diag}
\left(Tb_1+m_1(\delta),\ Tb_2+m_2(\delta),\ V\right).
\]

For sufficiently small \(\delta\), define

\[
T_\delta=
\frac{m_2(\delta)-r\,m_1(\delta)}{rb_1-b_2}>1,
\qquad
Q_\delta=b_1T_\delta+m_1(\delta)
=\frac{b_1m_2(\delta)-b_2m_1(\delta)}{rb_1-b_2}.
\tag{12}
\]

Then

\[
\overline{G_{\delta,T_\delta}}
=\operatorname{diag}(Q_\delta,rQ_\delta,V),
\qquad Q_\delta\longrightarrow\infty.
\]

Continuity and divergence of \(Q_\delta\) imply that, for every sufficiently large integer \(m\), some \(\delta_m>0\) satisfies

\[
Q_{\delta_m}=Vm^2.
\tag{13}
\]

The choices necessarily obey \(\delta_m\to0\), because \(Q_\delta\) is bounded on every compact interval away from zero. No monotonicity of the moment function is required.

Use the fixed-torus covering map

\[
\pi_m(z,w,\zeta)=(z,w,m\zeta),
\]

and define the new smooth positive metric

\[
\widehat\omega_m
=Q_{\delta_m}^{-1}\pi_m^*\omega_{\delta_m,T_{\delta_m}}.
\tag{14}
\]

Pullback and constant rescaling preserve conformal balance: \(\pi_m^*\Omega=m\Omega\), so its effect on the norm of the fixed \(\Omega\) is only a constant factor. Equations (12)–(14) give

\[
\boxed{\quad
\overline{\widehat\omega_m}
=E_z+rE_w+E_\zeta=:\omega_0
\quad\text{for every }m.
\quad}
\tag{15}
\]

This is the full matrix mean, not merely its trace. For a constant flat reference on the torus it is precisely the harmonic projection. The reference, complex structure, lattice, and holomorphic volume form are all fixed throughout the sequence.

The metric remains independent of the third coordinate. The covering changes its fiber coefficient and global period multiplicity but introduces no new coordinate dependence.

## Preservation of the divergent ratio

Constant metric scaling and a holomorphic covering with constant differential multiply the numerator and denominator of the weighted energy ratio by the same factor. More explicitly, under (14) both energies acquire

\[
Q_{\delta_m}^{\,3p/2-2}\,m^{\,2-p}.
\]

The first factor accounts for metric and volume scaling; the second combines covering degree \(m^2\) with the \(m^{-p}\) change in the norm of the fixed holomorphic volume form. The reference flat connection pulls back to itself.

Thus (11) proves

\[
\boxed{\quad
\frac{\int f_m^p|A_{\widehat\omega_m}|_{\widehat\omega_m}^2
\,dV_{\widehat\omega_m}}
{\int f_m^p|\partial\widehat\omega_m|_{\widehat\omega_m}^2
\,dV_{\widehat\omega_m}}
\longrightarrow\infty
\qquad\text{for every fixed }p\geq1,
\quad}
\tag{16}
\]

while (15) holds exactly.

The normalized trivial line bundle supplies the fixed zero-curvature HYM metric. Consequently this sequence satisfies positivity, conformal balance, the bundle equation, and the exact harmonic normalization for one fixed torus datum. It fails the anomaly equation. The corrected Aeppli condition is being replaced here only by the linear harmonic condition that is equivalent to it on actual solutions; no corrected Aeppli class of an off-shell curvature expression is asserted.

The inactive elliptic factor and its nonconstancy already exclude these metrics as anomaly solutions by [elliptic-translation rigidity](explicit-branch.md). The conclusion is therefore a counterexample to the proposed off-shell connection estimate even with the full fixed harmonic target, not a counterexample to the research proposition. A successful global uniqueness argument can still use the anomaly equation essentially, or a different estimate that does not require control of this coordinate connection energy by torsion.
