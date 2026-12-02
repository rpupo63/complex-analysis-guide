---
id: y10
slide: Slide 11
title: 'Proof of "only if", step 1: an explicit Blaschke product'
---

::: proposition {#prop:muntz-blaschke-product name="an explicit Blaschke product"}
Let $\lambda_n\gt0$ with $\sum_n1/\lambda_n\lt\infty$, and let
\[ B(z):=\frac{z}{(z+2)^3}\prod_{n\ge1}\frac{\lambda_n-z}{\lambda_n+z+2}. \]
Then $B$ is holomorphic on $\operatorname{Re}z\gt-2$, its zeros are exactly $0$ and the $\lambda_n$, and $|B(z)|\le|z+2|^{-2}$ on $\operatorname{Re}z\ge-1$.
:::
::: proof
<ol>
<li><em>Convergence.</em> For $\operatorname{Re}z\gt-2$, $\operatorname{Re}(\lambda_n+z+2)\gt\lambda_n$, so $|\lambda_n+z+2|\gt\lambda_n$, and
\[ \Big|1-\frac{\lambda_n-z}{\lambda_n+z+2}\Big|=\frac{|2z+2|}{|\lambda_n+z+2|}\le\frac{2|z|+2}{\lambda_n}. \]
As $\sum_n1/\lambda_n\lt\infty$, the sum of these bounds converges uniformly on each closed disk in $\operatorname{Re}z\gt-2$. By @lem:products the product converges to a holomorphic function there, vanishing exactly where a factor does, at the $\lambda_n$. The prefactor $z/(z+2)^3$ is holomorphic on $\operatorname{Re}z\gt-2$ and adds the zero $0$.</li>
<li><em>Size.</em> For $z=x+iy$ and $\lambda\ge0$,
\[ |z+\lambda+2|^2-|z-\lambda|^2=(x+\lambda+2)^2-(x-\lambda)^2=4(\lambda+1)(x+1). \]
So for $x\ge-1$, every factor $\frac{\lambda_n-z}{\lambda_n+z+2}$ has modulus $\le1$, and ($\lambda=0$) $|z|\le|z+2|$. Hence on $\operatorname{Re}z\ge-1$,
\[ |B(z)|\le\frac{|z|}{|z+2|^3}\le\frac1{|z+2|^2}. \]</li>
</ol>
:::
