---
label: ex:entire-functions-tending-to-infinity
source: Homework 4, Problem 6
title: entire functions with $|f|\to\infty$
placement: n16
order: 6
---
Let $f$ be an entire function with $|f(z)|\to\infty$ as $|z|\to\infty$. Show that $f$ is a polynomial.
<details class="sol"><summary>Hint</summary>
The sheet's hint: $f$ has only finitely many zeros. Divide $f$ by the polynomial $P$ with the same zeros. Then $P/f$ is entire, and the growth form of Liouville's theorem (@rem:growth-bounds-the-same-proof) makes it a polynomial. Finish as in the proof of @cor:fundamental-theorem-of-algebra, which uses $|p|\to\infty$ in the same way.
</details>
<details class="sol"><summary>Solution</summary>
<ol>
<li><em>Finitely many zeros.</em> Choose $R$ with $|f(z)|\ge1$ for $|z|\ge R$. Then $f\not\equiv0$, and all zeros of $f$ lie in $|z|\le R$. As $\mathbb C$ is [connected](apx:C4), the zeros of $f$ are isolated (@thm:isolated-zeros). If there were infinitely many, they would have an accumulation point $z^*$ in the [compact](apx:C5) disk $|z|\le R$. By continuity $f(z^*)=0$, and this zero is not isolated, a contradiction. So the zeros are $a_1,\dots,a_n$, each repeated as often as its order (@def:order-of-a-zero); possibly $n=0$.</li>
<li><em>Divide.</em> Let $P(z):=\prod_{k=1}^n(z-a_k)$ and $u:=f/P$, holomorphic off the zeros. Let $a$ be a zero of order $m$; then $a$ appears exactly $m$ times in $P$. The power series of $f$ at $a$ (@thm:power-series) gives $f(z)=(z-a)^mf_1(z)$ near $a$, with $f_1$ holomorphic and $f_1(a)\ne0$ (@def:order-of-a-zero). Also $P(z)=(z-a)^mP_1(z)$ with $P_1(a)\ne0$. So $u=f_1/P_1$ near $a$, $z\ne a$: it is bounded there, so it extends holomorphically to $a$ (@lem:removable-singularities), with value $f_1(a)/P_1(a)\ne0$. Hence $u$ is entire with no zeros, and $1/u=P/f$ is entire.</li>
<li><em>Growth.</em> Let $A:=\max_k|a_k|$ ($A:=0$ if $n=0$). For $|z|\ge R$, $|1/u(z)|=|P(z)|/|f(z)|\le|P(z)|\le(|z|+A)^n\le(1+A)^n(1+|z|)^n$. On $|z|\le R$, $1/u$ is bounded by continuity. So $|1/u(z)|\le C(1+|z|)^n$ on $\mathbb C$ for some $C$, and $1/u$ is a polynomial of degree at most $n$ (@rem:growth-bounds-the-same-proof). (For $n=0$ this is Liouville's theorem, @thm:liouville.)</li>
<li><em>Conclusion.</em> The polynomial $1/u$ has no zeros, so it is a nonzero constant (@cor:fundamental-theorem-of-algebra). Hence $u$ is a constant $c\ne0$, and $f=cP$ is a polynomial of degree $n$.</li>
</ol>
</details>
