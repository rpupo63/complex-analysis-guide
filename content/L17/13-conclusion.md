---
id: y13
slide: Slide 14
title: 'Proof of "only if", step 4: conclusion'
---

::: proof {title="Proof of “only if” in Müntz's theorem."}
Let $\sum_n1/\lambda_n\lt\infty$, and let $B$ and $g$ be as in @prop:muntz-blaschke-product and @prop:properties-of-muntz-g.
<ol>
<li><em>An integer exponent that is missing.</em> Some integer $m\ge1$ is not among the $\lambda_n$: otherwise $\sum_n1/\lambda_n\ge\sum_{m\ge1}1/m=\infty$. Then $B(m)\ne0$, as the zeros of $B$ are $0$ and the $\lambda_n$.</li>
<li><em>$g$ is orthogonal to $M$.</em> Let $p=c_0+\sum_{n\le N}c_nx^{\lambda_n}\in M$. By @prop:properties-of-muntz-g, $\int_0^1g=B(0)=0$ and $\int_0^1t^{\lambda_n}g=B(\lambda_n)=0$. So
\[ 0\lt|B(m)|=\Big|\int_0^1\big(t^m-p(t)\big)g(t)\,dt\Big|\le\frac12\,\|x^m-p\|_\infty, \]
using $|g|\le\frac12$ on $[0,1]$.</li>
<li><em>Conclusion.</em> $\|x^m-p\|_\infty\ge2|B(m)|\gt0$ for every $p\in M$. So $x^m$ is not a uniform limit of elements of $M$, and $M$ is not dense.</li>
</ol>
:::

<p>With @sec:y9 this completes the proof of @thm:muntz.</p>
