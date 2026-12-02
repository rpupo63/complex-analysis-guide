---
id: y7
slide: Slide 8
title: 'Tool 3: Mellin inversion'
---

::: motivation
<p>For "only if", the plan needs a function $g$ with a prescribed Mellin transform. The substitution $t=e^{-u}$ turns the Mellin transform into a Fourier transform. So Fourier inversion (@fact:fourier-inversion) should recover $g$ from its transform.</p>
:::

::: theorem {#thm:mellin-inversion name="Mellin inversion"}
Let $\sigma\in\mathbb R$, and let $G$ be continuous on the line $\operatorname{Re}z=\sigma$, with $\int_{-\infty}^\infty|G(\sigma+iy)|\,dy\lt\infty$. For $t\gt0$ let
\[ g(t):=\frac1{2\pi i}\int_{\operatorname{Re}z=\sigma}G(z)\,t^{-z-1}\,dz\qquad\text{(the line run upwards)}. \]
If $\int_0^\infty t^\sigma|g(t)|\,dt\lt\infty$, then $\int_0^\infty t^zg(t)\,dt=G(z)$ for every $z$ with $\operatorname{Re}z=\sigma$.
:::
::: proof
<ol>
<li><em>To a Fourier integral.</em> On the line, $z=\sigma+iy$, $dz=i\,dy$ and $t^{-z-1}=t^{-\sigma-1}t^{-iy}$. Let $\psi(y):=G(\sigma+iy)$, continuous and integrable. Put $t=e^{-u}$, so $t^{-\sigma-1}=e^{(\sigma+1)u}$ and $t^{-iy}=e^{iuy}$:
\[ \phi(u):=e^{-(\sigma+1)u}g(e^{-u})=\frac1{2\pi}\int_{\mathbb R}\psi(y)\,e^{iuy}\,dy. \]
With $y=2\pi\xi$ this reads $\phi(u)=\int\Psi(\xi)e^{2\pi iu\xi}d\xi$ for $\Psi(\xi):=\psi(2\pi\xi)$. So $\phi$ is continuous ([A.22](apx:A22)).</li>
<li><em>$\phi$ is integrable.</em> Substituting $t=e^{-u}$, $du=-dt/t$:
\[ \int_{\mathbb R}|\phi(u)|\,du=\int_0^\infty t^{\sigma+1}|g(t)|\,\frac{dt}t=\int_0^\infty t^\sigma|g(t)|\,dt\lt\infty. \]</li>
<li><em>Fourier inversion.</em> $\Psi$ and $\phi$ are continuous and integrable, so @fact:fourier-inversion gives $\Psi(\xi)=\int\phi(u)e^{-2\pi iu\xi}du$, that is, $\psi(y)=\int_{\mathbb R}\phi(u)e^{-iuy}du$. Undo the substitution ($e^{-iuy}=t^{iy}$):
\[ G(\sigma+iy)=\psi(y)=\int_0^\infty t^{\sigma+1}g(t)\,t^{iy}\,\frac{dt}t=\int_0^\infty t^{\sigma+iy}g(t)\,dt. \]</li>
</ol>
:::

::: plain
<p>A function on a vertical line is a Mellin transform, under two integrability conditions. The function it transforms is given by an explicit line integral. This is Fourier inversion after a logarithmic change of variable.</p>
:::
