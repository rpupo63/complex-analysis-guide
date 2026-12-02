---
id: y11
slide: Slide 12
title: 'Proof of "only if", step 2: the inverse Mellin transform of $B$'
toc: 'Proof of "only if", step 2: the inverse Mellin transform of B'
---

::: definition {#def:muntz-g name="the function $g$"}
For $t\gt0$ and $\sigma\ge-1$ let
\[ g_\sigma(t):=\frac1{2\pi i}\int_{\operatorname{Re}z=\sigma}B(z)\,t^{-z-1}\,dz, \]
with $B$ as in @prop:muntz-blaschke-product. For $z=\sigma+iy$, $|t^{-z-1}|=t^{-\sigma-1}$ and $|B(z)|\le|z+2|^{-2}=\dfrac1{(\sigma+2)^2+y^2}$, so the integral converges absolutely.
:::

::: lemma {#lem:g-does-not-depend-on-sigma name="$g_\sigma$ does not depend on $\sigma$"}
For $-1\le\sigma_1\lt\sigma_2$ and $t\gt0$, $g_{\sigma_1}(t)=g_{\sigma_2}(t)$. Write $g(t)$ for this common value.
:::
::: proof
Let $T\gt0$.
<ol>
<li>$B(z)\,t^{-z-1}$ is holomorphic on $\operatorname{Re}z\gt-2$. By Cauchy's theorem for a rectangle (@prop:other-contours), its integral around the rectangle with vertices $\sigma_1\pm iT$, $\sigma_2\pm iT$ is $0$.</li>
<li>On the two horizontal sides, $|B(z)|\le|z+2|^{-2}\le T^{-2}$ (as $|z+2|\ge|\operatorname{Im}z|=T$) and $|t^{-z-1}|\le\max(t^{-\sigma_1-1},t^{-\sigma_2-1})$. The sides have length $\sigma_2-\sigma_1$, so by the [ML estimate](apx:A25) both integrals tend to $0$ as $T\to\infty$.</li>
<li>The integrals over the right and left sides tend to $2\pi i\,g_{\sigma_2}(t)$ and $-2\pi i\,g_{\sigma_1}(t)$ (the left side runs downwards).</li>
</ol>
So $2\pi i\,(g_{\sigma_2}(t)-g_{\sigma_1}(t))=0$.
:::
