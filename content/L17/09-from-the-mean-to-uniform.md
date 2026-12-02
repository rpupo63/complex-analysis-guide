---
id: y9
slide: Slide 10
title: 'Proof of "if", step 2: from the mean to uniform'
---

::: proof {title="Proof of “if” in Müntz's theorem."}
Let $\sum_n1/\lambda_n=\infty$, and recall that $M$ is the set of finite linear combinations of $1,x^{\lambda_1},x^{\lambda_2},\dots$ (@thm:muntz).
<ol>
<li><em>Reduction.</em> The closure of $M$ in $C[0,1]$ is a closed subspace. If it contains every $x^m$ ($m\ge1$ an integer), it contains all polynomials (the constant $1$ is in $M$), and so, by Weierstrass ([A.18](apx:A18)), all of $C[0,1]$. Fix $m\ge1$ and $\varepsilon\gt0$; we find $Q\in M$ with $\|x^m-Q\|_\infty\lt m\varepsilon$.</li>
<li><em>Mean.</em> Drop the finitely many $\lambda_n\le1$; the sum of the reciprocals of the others still diverges. For them let $\mu_n:=\lambda_n-1\gt0$. The $\mu_n$ are distinct, tend to $\infty$, and $\sum1/\mu_n=\infty$, as $\mu_n\lt\lambda_n$. By @prop:muntz-density-in-l2 for the $\mu_n$, some finite sum $q=\sum_nc_nt^{\mu_n}$ has $\|u\|\lt\varepsilon$, where $u:=t^{m-1}-q$.</li>
<li><em>Integrate.</em> Let $Q(x):=m\int_0^xq(t)\,dt=\sum_nc_n\frac m{\lambda_n}x^{\lambda_n}$, which is in $M$ as $\mu_n+1=\lambda_n$. As $x^m=m\int_0^xt^{m-1}dt$, for $0\le x\le1$, by [Cauchy–Schwarz](apx:A12) on $[0,1]$,
\[ |x^m-Q(x)|=m\Big|\int_0^xu(t)\,dt\Big|\le m\int_0^1|u(t)|\,dt\le m\|u\|\lt m\varepsilon. \]</li>
</ol>
:::

<p>The step from $L^2$ to uniform convergence costs one integration: an $L^2$-small function has a uniformly small integral. That is why the exponents were lowered by $1$ before applying step 1.</p>
