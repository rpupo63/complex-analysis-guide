---
label: ex:cos-over-1-plus-x-squared
source: Practice final 1, Problem 1
title: $\int\cos x/(1+x^2)\,dx$
placement: h2
order: 1
---
Show that $\displaystyle\int_{-\infty}^\infty\frac{\cos x}{1+x^2}\,dx=\frac\pi e$.
<details class="sol"><summary>Hint</summary>
Integrate $e^{iz}/(1+z^2)$ over the boundary of the half-disk $\{z:\lvert z\rvert\lt R,\ \operatorname{Im}z\gt0\}$, traversed counterclockwise, and let $R\to\infty$. Note that $\lvert e^{iz}\rvert\le1$ when $\operatorname{Im}z\ge0$.
</details>
<details class="sol"><summary>Solution</summary>
<ol>
<li><em>Which half-plane?</em> For $z=x+iy$, $\lvert e^{iz}\rvert=\lvert e^{i(x+iy)}\rvert=e^{-y}$. This is $\le1$ precisely when $y=\operatorname{Im}z\ge0$. So close $[-R,R]$ by a semicircle in the upper half-plane, as in @prop:for (there the sign of the frequency forced the lower half-plane; here $e^{iz}$ forces the upper one).</li>
<li><em>The contour.</em> Let $\Gamma_R$ be the boundary of the upper half-disk of radius $R\gt1$, oriented counterclockwise. The only pole of $e^{iz}/((z-i)(z+i))$ inside is the simple pole at $i$. By @prop:other-contours,
\[ \oint_{\Gamma_R}\frac{e^{iz}}{1+z^2}\,dz=2\pi i\cdot\class{ntn-res}{\operatorname{Res}}_i\frac{e^{iz}}{(z-i)(z+i)}=2\pi i\cdot\frac{e^{i\cdot i}}{2i}=\pi e^{-1}. \]</li>
<li><em>The arc vanishes.</em> On the arc, $\lvert e^{iz}\rvert\le1$ and $\lvert1+z^2\rvert\ge R^2-1$, so by the [ML estimate](apx:A25) the integral over the arc is at most $\pi R/(R^2-1)\to0$ as $R\to\infty$ (compare @sec:h1).</li>
<li><em>The real line.</em> The integral over $[-R,R]$ tends to $\int_{-\infty}^\infty e^{ix}/(1+x^2)\,dx$. Taking real parts (the imaginary part $\int\sin x/(1+x^2)\,dx$ is odd and vanishes),
\[ \int_{-\infty}^\infty\frac{\cos x}{1+x^2}\,dx=\frac\pi e. \]</li>
</ol>
</details>
