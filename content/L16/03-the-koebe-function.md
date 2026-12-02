---
id: u3
slide: Slide 4
title: The Koebe function
---

::: motivation
<p>Bounds on the coefficients of $\mathcal S$ (@def:univalent) are only interesting if some function shows how large they can be. The candidate should map the disk onto as much of the plane as an injective map allows. The Koebe function omits only a ray.</p>
:::

::: proposition {#prop:the-koebe-function name="the Koebe function"}
The <em>Koebe function</em>
\[ k(z):=\frac{z}{(1-z)^2}=\sum_{n\ge1}nz^n\qquad(|z|\lt1) \]
is in $\mathcal S$, with $a_n=n$, and $k(D)=\mathbb C\setminus(-\infty,-\frac14]$.
:::
::: proof
<ol>
<li><em>The series.</em> Differentiating $\frac1{1-z}=\sum_{n\ge0}z^n$ term by term ([A.19](apx:A19)) gives $\frac1{(1-z)^2}=\sum_{n\ge1}nz^{n-1}$; multiply by $z$.</li>
<li><em>A factorization.</em> Since $(1+z)^2-(1-z)^2=4z$,
\[ k(z)=\frac14\Big[\Big(\frac{1+z}{1-z}\Big)^2-1\Big]. \]
So $k$ is the composite of three maps.</li>
<li><em>$z\mapsto u=\frac{1+z}{1-z}$ maps $D$ onto $\{\operatorname{Re}u\gt0\}$.</em> It is a Möbius map with inverse $u\mapsto\frac{u-1}{u+1}$, and $\big|\frac{u-1}{u+1}\big|\lt1$ exactly when $u$ is closer to $1$ than to $-1$, that is, when $\operatorname{Re}u\gt0$.</li>
<li><em>$u\mapsto v=u^2$ maps $\{\operatorname{Re}u\gt0\}$ onto $\mathbb C\setminus(-\infty,0]$.</em> Its inverse is the principal square root, which takes values with positive real part ([C.8](apx:C8)); and the square of a number with positive real part has argument in $(-\pi,\pi)$, so it is not in $(-\infty,0]$.</li>
<li><em>$v\mapsto\frac{v-1}4$ maps $\mathbb C\setminus(-\infty,0]$ onto $\mathbb C\setminus(-\infty,-\frac14]$.</em> It is affine.</li>
</ol>
All three maps are bijections, so $k$ is injective on $D$ with $k(D)=\mathbb C\setminus(-\infty,-\frac14]$. Also $k(0)=0$ and $k'(0)=a_1=1$, so $k\in\mathcal S$.
:::

<p>The slide's figure shows the images of the circles $|z|=r$ and of the radii under $k$. As $r\to1$ the image curves fill the plane minus the slit $(-\infty,-\frac14]$; the radius ending at $z=-1$ maps onto the part of the slit's complement on the negative axis, $(-\frac14,0]$, since $k(-t)=-t/(1+t)^2$ decreases from $0$ to $-\frac14$.</p>

::: plain
<p>The Koebe function is injective on the disk and fills the plane except for one ray. Its coefficients are $1,2,3,\dots$. It will show that the bounds of this lecture cannot be improved.</p>
:::

::: remark {#rem:rotations-of-koebe name="rotations"}
For real $\theta$, $k_\theta(z):=e^{-i\theta}k(e^{i\theta}z)=\dfrac{z}{(1-e^{i\theta}z)^2}$ is also in $\mathcal S$, with $a_2=2e^{i\theta}$. It omits the ray $e^{-i\theta}(-\infty,-\frac14]$.
:::
