---
id: y5
slide: Slide 6
title: 'Tool 2: zeros of bounded functions in the disk'
---

::: motivation
<p>A bounded holomorphic function on the disk can have infinitely many zeros. @thm:jensens-formula bounds the zeros in each smaller disk by the growth of the function. For a bounded function the bound survives the limit $r\to1$, and it limits how slowly the zeros may approach the circle.</p>
:::

::: theorem {#thm:blaschke-condition name="Blaschke condition"}
Let $G\not\equiv0$ be bounded and holomorphic on $D(0,1)$, with zeros $\alpha_1,\alpha_2,\dots$ repeated by multiplicity. Then
\[ \sum_n(1-|\alpha_n|)\lt\infty. \]
:::
::: proof
This is @ex:the-blaschke-condition (Homework 2).
<ol>
<li><em>Normalize.</em> Let $k$ be the order of the zero of $G$ at $0$ ($k=0$ if $G(0)\ne0$). Then $G(z)/z^k$ extends holomorphically to $D(0,1)$ (@lem:removable-singularities), does not vanish at $0$, and is still bounded: by $2^k\sup|G|$ on $|z|\ge\frac12$, and by continuity on $|z|\le\frac12$. It has the same zeros as $G$ except the $k$ zeros at $0$, which add nothing to the sum. Dividing by a constant, assume $|G|\le1$ and $G(0)\ne0$.</li>
<li><em>Jensen.</em> Let $0\lt r\lt1$ with no zeros on $|z|=r$ (all but countably many $r$, since the zeros are isolated, @thm:isolated-zeros). By @thm:jensens-formula on $|z|\le r$, and $\log|G|\le0$,
\[ \sum_{|\alpha_n|\lt r}\log\frac r{|\alpha_n|}=\frac1{2\pi}\int_0^{2\pi}\log|G(re^{i\theta})|\,d\theta-\log|G(0)|\le\log\frac1{|G(0)|}. \]</li>
<li><em>Let $r\to1$.</em> The terms are positive. Fix $N$; for $r$ close to $1$ the sum contains $\alpha_1,\dots,\alpha_N$, so $\sum_{n\le N}\log\frac r{|\alpha_n|}\le\log\frac1{|G(0)|}$. Let $r\to1$, then $N\to\infty$: $\sum_n\log\frac1{|\alpha_n|}\le\log\frac1{|G(0)|}$.</li>
<li><em>Compare.</em> $1-x\le\log\frac1x$ for $0\lt x\le1$ (the function $\log\frac1x-(1-x)$ is $0$ at $x=1$ and has derivative $1-\frac1x\le0$). So $\sum_n(1-|\alpha_n|)\le\log\frac1{|G(0)|}\lt\infty$.</li>
</ol>
:::

::: plain
<p>The zeros of a bounded holomorphic function on the disk must crowd toward the circle quickly. Their distances to the circle have a finite sum. Otherwise the function is identically zero.</p>
:::
