---
id: y2
slide: Slide 3
title: Müntz's theorem
---

::: motivation
<p>The Weierstrass theorem ([A.18](apx:A18)) uses every integer power. Dropping a few powers should not matter, but dropping most of them must. The answer turns out to depend only on how fast the exponents grow, through the same series that measured zeros in @thm:jensens-formula.</p>
:::

::: theorem {#thm:muntz name="Müntz 1914, Szász 1916"}
Let $0\lt\lambda_1\lt\lambda_2\lt\cdots$ with $\lambda_n\to\infty$, and let $M$ be the set of finite linear combinations of $1,x^{\lambda_1},x^{\lambda_2},\dots$. Then $M$ is dense in $C[0,1]$ if and only if
\[ \sum_{n\ge1}\frac1{\lambda_n}=\infty. \]
:::

<p>The constant $1$ is needed: every $x^{\lambda_n}$ vanishes at $0$, so without it every uniform limit would vanish at $0$. The proof occupies the rest of the lecture: "if" in @sec:y8 and @sec:y9, "only if" in @sec:y10 to @sec:y13.</p>

::: plain
<p>Powers of $x$ approximate every continuous function on the unit interval exactly when the reciprocals of the exponents have an infinite sum. Exponents that grow too fast leave gaps that no combination can fill.</p>
:::

::: example {#eg:muntz-examples name="dense and not dense"}
<ul>
<li><em>Dense:</em> the even exponents $2,4,6,\dots$ ($\sum\frac1{2n}=\infty$); the primes, since the sum of the reciprocals of the primes diverges (Euler; [E.21](apx:E21), not proved here).</li>
<li><em>Not dense:</em> the powers of two ($\sum2^{-k}\lt\infty$); the squares ($\sum\frac1{n^2}\lt\infty$).</li>
</ul>
:::
