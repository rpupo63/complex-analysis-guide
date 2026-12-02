---
id: z4
slide: Slide 5
title: Bloch at every scale
---

::: motivation
<p>@thm:bloch gives a disk of radius $\frac1{32}$, for functions on the unit disk. An entire function can be restricted to larger and larger disks and rescaled. Each rescaling should give a larger disk in the image.</p>
:::

::: corollary {#cor:bloch-at-every-scale name="Bloch at every scale"}
Let $H$ be entire and not constant. Then for every $r\gt0$ there is $c\in\mathbb C$ with $D(c,r)\subseteq H(\mathbb C)$.
:::
::: proof
As $H$ is not constant, $H'(z_0)\ne0$ for some $z_0$ (if $H'\equiv0$, every Taylor coefficient $H^{(n)}(0)/n!$ with $n\ge1$ vanishes, and $H$ is constant by @thm:power-series). Let $R:=32r/|H'(z_0)|$ and
\[ h(\zeta):=\frac{H(z_0+R\zeta)}{RH'(z_0)}. \]
It is entire with $h'(0)=1$. By @thm:bloch, $h(D)\supseteq D(c',\frac1{32})$ for some $c'\in\mathbb C$. So $H(\mathbb C)$ contains
\[ H(D(z_0,R))=RH'(z_0)\,h(D)\supseteq D\Big(RH'(z_0)c',\ \frac{R|H'(z_0)|}{32}\Big)=D(c,r), \]
with $c:=RH'(z_0)c'$.
:::

::: plain
<p>The image of a non-constant entire function contains disks of every radius. Bloch's theorem gives one small disk, and rescaling enlarges it. So an entire function that misses a net of points spread evenly over the plane is constant.</p>
:::
