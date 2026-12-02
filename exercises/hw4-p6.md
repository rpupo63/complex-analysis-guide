---
label: ex:entire-functions-tending-to-infinity
source: Homework 4, Problem 6
title: entire functions with $|f|\to\infty$
placement: n16
order: 6
---
Let $f$ be an entire function with $|f(z)|\to\infty$ as $|z|\to\infty$. Show that $f$ is a polynomial.
<details class="sol"><summary>Hint</summary>
The sheet's hint: $f$ has only finitely many zeros. Divide by the polynomial with the same zeros, and apply the growth form of Liouville's theorem to the reciprocal.
</details>
<details class="sol"><summary>Solution</summary>
<ol>
<li><em>Finitely many zeros.</em> Choose $R$ with $|f(z)|\ge1$ for $|z|\ge R$. All zeros lie in $|z|\le R$. $f\not\equiv0$, so its zeros are isolated (@thm:isolated-zeros). If there were infinitely many, they would have an accumulation point in the [compact](apx:C5) disk $|z|\le R$, where $f$ is holomorphic; by continuity $f$ would vanish there, and that zero would not be isolated. So the zeros are $a_1,\dots,a_n$, listed by order (@def:order-of-a-zero), possibly $n=0$.</li>
<li><em>Divide.</em> Let $P(z):=\prod_{k=1}^n(z-a_k)$. Near each $a_k$, $f=(z-a_k)^mf_1$ with $f_1(a_k)\ne0$, where $m$ is the order; so $u:=f/P$ extends to an entire function with no zeros (@lem:removable-singularities). Hence $1/u=P/f$ is entire.</li>
<li><em>Growth.</em> For $|z|\ge R$, $|1/u(z)|=|P(z)|/|f(z)|\le|P(z)|\le(|z|+A)^n$ with $A:=\max_k|a_k|$; on $|z|\le R$, $1/u$ is bounded by continuity. So $|1/u(z)|\le C(1+|z|)^n$ for some $C$, and $1/u$ is a polynomial (@rem:growth-bounds-the-same-proof).</li>
<li><em>Conclusion.</em> The polynomial $1/u$ has no zeros, so it is a nonzero constant (@cor:fundamental-theorem-of-algebra). Hence $u$ is a constant $c$, and $f=cP$ is a polynomial.</li>
</ol>
</details>
