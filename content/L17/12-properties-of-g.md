---
id: y12
slide: Slide 13
title: 'Proof of "only if", step 3: properties of $g$'
toc: 'Proof of "only if", step 3: properties of g'
---

::: proposition {#prop:properties-of-muntz-g name="properties of $g$"}
The function $g$ of @lem:g-does-not-depend-on-sigma satisfies:
<ol>
<li>$|g(t)|\le\dfrac{t^{-\sigma-1}}{2(\sigma+2)}$ for every $\sigma\ge-1$ and $t\gt0$;</li>
<li>$g(t)=0$ for $t\gt1$;</li>
<li>$|g(t)|\le\frac12$ for all $t\gt0$;</li>
<li>$\displaystyle\int_0^1t^sg(t)\,dt=B(s)$ for every $s$ with $\operatorname{Re}s\gt-1$.</li>
</ol>
:::
::: proof
<ol>
<li>By the two estimates in @def:muntz-g,
\[ |g(t)|\le\frac{t^{-\sigma-1}}{2\pi}\int_{\mathbb R}\frac{dy}{(\sigma+2)^2+y^2}=\frac{t^{-\sigma-1}}{2\pi}\cdot\frac\pi{\sigma+2}=\frac{t^{-\sigma-1}}{2(\sigma+2)}. \]</li>
<li>For $t\gt1$, the bound of part 1 tends to $0$ as $\sigma\to\infty$; and $g(t)$ does not depend on $\sigma$.</li>
<li>Take $\sigma=-1$ in part 1.</li>
<li>Let $\sigma\gt-1$. By parts 2 and 3, $\int_0^\infty t^\sigma|g(t)|\,dt=\int_0^1t^\sigma|g(t)|\,dt\le\frac1{2(\sigma+1)}\lt\infty$. On the line $\operatorname{Re}z=\sigma$, $B$ is continuous and integrable (@prop:muntz-blaschke-product), and $g=g_\sigma$ is its inverse Mellin integral. So @thm:mellin-inversion applies: $\int_0^1t^sg(t)\,dt=B(s)$ for $\operatorname{Re}s=\sigma$. Every $s$ with $\operatorname{Re}s\gt-1$ lies on such a line.</li>
</ol>
:::
