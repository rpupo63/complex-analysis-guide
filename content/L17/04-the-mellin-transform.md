---
id: y4
slide: Slide 5
title: 'Tool 1: $L^2$ and the Mellin transform'
toc: 'Tool 1: L² and the Mellin transform'
---

<p>On the real space $L^2[0,1]$ let $\langle h_1,h_2\rangle:=\int_0^1h_1h_2\,dt$ and $\|h\|:=\langle h,h\rangle^{1/2}$. Two results are assumed ([D.8](apx:D8)):</p>
<ul>
<li><b>Projection theorem.</b> A subspace $V$ of $L^2[0,1]$ is dense if and only if $0$ is the only $h\in L^2[0,1]$ orthogonal to every element of $V$.</li>
<li><b>The polynomials are dense in $L^2[0,1]$.</b> $C[0,1]$ is dense in $L^2[0,1]$, $\|u\|\le\|u\|_\infty$, and the polynomials are dense in $C[0,1]$ ([A.18](apx:A18)).</li>
</ul>

::: definition {#def:mellin-transform name="Mellin transform"}
The <em>Mellin transform</em> of $h\in L^2[0,1]$ is
\[ F_h(z):=\int_0^1t^zh(t)\,dt\qquad(\operatorname{Re}z\gt-\tfrac12), \]
with $t^z:=e^{z\log t}$, so $|t^z|=t^{\operatorname{Re}z}$ ([C.8](apx:C8)).
:::

::: proposition {#prop:mellin-transform-properties name="properties of $F_h$"}
Let $h\in L^2[0,1]$.
<ol>
<li>The integral converges absolutely, and $F_h$ is holomorphic on $\operatorname{Re}z\gt-\frac12$.</li>
<li>$|F_h(z)|\le\dfrac{\|h\|}{\sqrt{2\operatorname{Re}z+1}}$; in particular $|F_h|\le\|h\|$ on $\operatorname{Re}z\ge0$.</li>
<li>For real $\lambda\gt-\frac12$, $F_h(\lambda)=\langle t^\lambda,h\rangle$, which is $0$ exactly when $h\perp t^\lambda$.</li>
</ol>
:::
::: proof
<ol>
<li><em>Absolute convergence and the bound.</em> For $\operatorname{Re}z=a\gt-\frac12$, $\|t^a\|^2=\int_0^1t^{2a}dt=\frac1{2a+1}$, so $t^a\in L^2[0,1]$, and by [Cauchy–Schwarz](apx:A12)
\[ \int_0^1|t^zh(t)|\,dt=\int_0^1t^a|h(t)|\,dt\le\|t^a\|\,\|h\|=\frac{\|h\|}{\sqrt{2a+1}}. \]
This proves absolute convergence and part 2.</li>
<li><em>Holomorphy.</em> The slide cites Morera's theorem and Fubini. A direct argument: for $\delta\in(0,1)$, $F_\delta(z):=\int_\delta^1t^zh(t)\,dt$ is holomorphic, by differentiation under the integral sign ([A.4](apx:A4)): $\partial_{\bar z}t^z=0$ and $|t^z\log t|$ is bounded for $t\in[\delta,1]$ and $z$ in a compact set. On $\operatorname{Re}z\ge a\gt-\frac12$, by Cauchy–Schwarz as above, $|F_h(z)-F_\delta(z)|\le\|t^a\mathbf 1_{[0,\delta]}\|\,\|h\|=\frac{\delta^{a+1/2}}{\sqrt{2a+1}}\|h\|\to0$ uniformly as $\delta\to0$. By @thm:uniform-limits, $F_h$ is holomorphic.</li>
<li><em>Zeros.</em> For real $\lambda$, $F_h(\lambda)=\int_0^1t^\lambda h(t)\,dt=\langle t^\lambda,h\rangle$.</li>
</ol>
:::
