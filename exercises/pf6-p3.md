---
label: ex:pf6-natural-boundary-vs-continuation
source: Practice final 6, Problem 3
title: radius of convergence, a natural boundary, and a continuation
placement: m2
order: 56
---
<p>Let $f(z)=\sum_{n\ge0}\bigl(2+(-1)^n\bigr)^nz^n$, $g(z)=\sum_{n\ge0}\frac{n^n}{n!}z^n$ ($0^0:=1$) and $G(z)=\sum_{n\ge1}n\,z^{n!}$.</p>
<p>(a) Find the radius of convergence of each series. Explain why the ratio test cannot be used for $f$ and for $G$.</p>
<p>(b) Show that the unit circle is a natural boundary of $G$.</p>
<p>(c) Show that $f$ is a rational function on its disk of convergence. Deduce that $f$ has a unique continuation $F$ to $\mathbb C\setminus\{\pm1,\pm\frac13\}$, and compute $F(2)$. Show that $f$ has no continuation to $D(0,\frac13)\cup D(\frac13,\delta)$ for any $\delta\gt0$.</p>
<details class="sol"><summary>Hint</summary>
(a) Use $1/\rho=\limsup|c_n|^{1/n}$ for $f$ and $G$. (b) If $\zeta=e^{2\pi ip/q}$, then $\zeta^{n!}=1$ for $n\ge q$; look at $G(r\zeta)$ as $r\to1^-$. (c) Split the series for $f$ into even and odd $n$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> Radius of convergence: Cauchy–Hadamard ([A.19](apx:A19)); the ratio test only when $|c_{n+1}/c_n|$ has a limit. Gap exponents with non-negative coefficients: a natural boundary, by the radial argument of @prop:the-unit-circle-is-a. Geometric coefficient patterns: a rational sum, which continues to $\mathbb C$ minus its poles.</p>
<p><b>(a)</b> For $f$, $|c_n|^{1/n}$ is $3$ ($n$ even) or $1$ ($n$ odd), so $\limsup=3$ and $\rho_f=\frac13$ ([A.19](apx:A19)); the ratios $c_{n+1}/c_n$ alternate between $3^{-n}$ and $3^{n+1}$ and have no limit. For $g$, $\frac{c_{n+1}}{c_n}=\bigl(1+\frac1n\bigr)^n\to e$, so $\rho_g=1/e$ by the ratio test. For $G$, the coefficient of $z^k$ is $n$ if $k=n!$ and $0$ otherwise (so ratios are undefined infinitely often), and $n^{1/n!}=e^{\ln n/n!}\to1$; hence $\limsup_k|c_k|^{1/k}=1$ and $\rho_G=1$.</p>
<p><b>(b)</b> Suppose $H$ is holomorphic on $D(0,1)\cup D(w_0,\delta)$ with $H=G$ on $D(0,1)$ (@def:natural-boundary). The arc of the circle inside $D(w_0,\delta)$ has length $\ell\gt0$; for $q\gt2\pi/\ell$ it contains some $\zeta=e^{2\pi ip/q}$. For $r\lt1$ near $1$, $r\zeta$ lies where $H=G$, so by continuity $H(\zeta)=\lim_{r\to1^-}G(r\zeta)$. For $n\ge q$, $q\mid n!$, so $\zeta^{n!}=1$ and
\[ G(r\zeta)=\sum_{n\lt q}n(r\zeta)^{n!}+\sum_{n\ge q}n\,r^{n!}. \]
The first sum has modulus $\lt q^2$; the second has positive terms and is $\ge\sum_{n=q}^{q+M-1}r^{n!}\to M$ as $r\to1^-$, for every $M$. So $|H(\zeta)|\ge M-q^2$ for all $M$, a contradiction.</p>
<p><b>(c)</b> For $|z|\lt\frac13$ the series converges absolutely, so it may be split ([A.21](apx:A21)):
\[ f(z)=\sum_m(9z^2)^m+z\sum_m(z^2)^m=\frac1{1-9z^2}+\frac z{1-z^2}=:R(z). \]
$R$ is holomorphic on $W=\mathbb C\setminus\{\pm1,\pm\frac13\}$, which is open and connected, and $R=f$ on $D(0,\frac13)$; so $F=R$ is a continuation (@def:continuation), unique by @prop:gluing-and-uniqueness (2). $F(2)=-\frac1{35}-\frac23=-\frac{73}{105}$, although the series diverges at $2$. If $H$ continued $f$ to $D(0,\frac13)\cup D(\frac13,\delta)$, then $H(\frac13)=\lim_{r\to1^-}f(\frac r3)$; but $f(\frac r3)\ge\frac1{1-r^2}\to\infty$.</p>
<p><b>Common mistakes.</b> Using the ratio test for $f$ or $G$; giving $\rho_f=1$ from the odd terms. In (b), showing only that the series diverges at $z=1$, which says nothing about continuation; every arc must be blocked. Claiming uniqueness in (c) without connectedness of $W$. Evaluating the divergent series at $z=2$ instead of the continuation.</p>
<p><b>Same skill.</b> @prop:the-unit-circle-is-a (the same argument for $\sum z^{2^n}$); @ex:radius-of-z-over-e-to-the-z-minus-one (radius = distance to the nearest singularity); Qual 2014-01 P2, 2018-09 P4.</p>
</details>
