---
id: y6
slide: Slide 7
title: 'Tool 2: the half-plane version'
---

::: motivation
<p>The Mellin transforms of Tool 1 live on a half-plane, and their zeros are the exponents $\lambda_n$. @thm:blaschke-condition is stated for the disk. A conformal map moves it to the half-plane, where the condition on the zeros becomes the divergence of $\sum1/\lambda_n$.</p>
:::

::: corollary {#cor:blaschke-half-plane name="Blaschke condition on a half-plane"}
Let $\lambda_n\gt0$ be distinct, with $\lambda_n\to\infty$ and $\sum_n1/\lambda_n=\infty$. If $F$ is bounded and holomorphic on $\{\operatorname{Re}z\gt0\}$ and $F(\lambda_n)=0$ for every $n$, then $F\equiv0$.
:::
::: proof
<ol>
<li><em>To the disk.</em> $\varphi(w):=\dfrac{1+w}{1-w}$ is a conformal map of $D(0,1)$ onto $\{\operatorname{Re}z\gt0\}$, with inverse $\varphi^{-1}(z)=\dfrac{z-1}{z+1}$ (step 3 of the proof of @prop:the-koebe-function). So $G:=F\circ\varphi$ is bounded and holomorphic on $D(0,1)$, and it vanishes at the distinct points $\alpha_n:=\varphi^{-1}(\lambda_n)=\dfrac{\lambda_n-1}{\lambda_n+1}$.</li>
<li><em>The sum diverges.</em> For $\lambda_n\ge1$, $\alpha_n\in[0,1)$ and $1-|\alpha_n|=\dfrac2{\lambda_n+1}$. Since $\frac{2/(\lambda_n+1)}{1/\lambda_n}\to2$, the series $\sum_n(1-|\alpha_n|)$ and $\sum_n1/\lambda_n$ converge or diverge together (limit comparison, [A.21](apx:A21)). So $\sum_n(1-|\alpha_n|)=\infty$.</li>
<li><em>Conclusion.</em> If $G\not\equiv0$, its zeros include the $\alpha_n$, so @thm:blaschke-condition would give $\sum_n(1-|\alpha_n|)\lt\infty$. Hence $G\equiv0$, and $F=G\circ\varphi^{-1}\equiv0$.</li>
</ol>
:::

::: plain
<p>A bounded holomorphic function on the right half-plane cannot vanish at real points that grow too slowly. Slowly means that the reciprocals have an infinite sum. Such a function is identically zero.</p>
:::

::: remark {#rem:blaschke-converse name="the converse"}
Not proved here: if $0\lt|\alpha_n|\lt1$ and $\sum_n(1-|\alpha_n|)\lt\infty$, the <em>Blaschke product</em> $\displaystyle\prod_n\frac{|\alpha_n|}{\alpha_n}\cdot\frac{\alpha_n-z}{1-\bar\alpha_nz}$ converges, is bounded by $1$ on $D(0,1)$, and vanishes exactly at the $\alpha_n$. Compare @ex:blaschke-products. The function $B$ of @sec:y10 is a half-plane version.
:::
