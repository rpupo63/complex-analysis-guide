---
label: ex:monic-polynomials-on-the-circle
source: Homework 4, Problem 4
title: a monic polynomial on the circle
placement: n7
order: 1
---
Let $p(z)=z^n+a_{n-1}z^{n-1}+\cdots+a_1z+a_0$ with $n\ge1$. Show that
\[ \max_{|z|=1}|p(z)|\ge1, \]
with equality if and only if $p(z)=z^n$.
<details class="sol"><summary>Hint</summary>
The sheet's hint: the polynomial $q(z)=1+a_{n-1}z+\cdots+a_0z^n$ satisfies $|q(z)|=|p(z)|$ when $|z|=1$. (Strictly, $|q(z)|=|p(\bar z)|$ on $|z|=1$; the two maxima over the circle agree.) Compare $\max|q|$ with $|q(0)|$.
</details>
<details class="sol"><summary>Solution</summary>
<ol>
<li><em>The reversed polynomial.</em> $q(z)=z^np(1/z)$ for $z\ne0$, as $z^n\big(z^{-n}+a_{n-1}z^{-(n-1)}+\cdots+a_0\big)=1+a_{n-1}z+\cdots+a_0z^n$. On $|z|=1$, $1/z=\bar z$, so $|q(z)|=|p(\bar z)|$. As $z$ runs over the circle so does $\bar z$; hence $\max_{|z|=1}|q|=\max_{|z|=1}|p|=:M$. (If the $a_j$ are real, $|p(\bar z)|=|p(z)|$, as the hint says.)</li>
<li><em>The bound.</em> $q(0)=1$. By @lem:maximum-modulus, $1=|q(0)|\le M$.</li>
<li><em>Equality.</em> If $M=1$, then $|q|$ has its maximum over the closed disk at the interior point $0$. By @rem:maximum-modulus-again, $q$ is constant on the disk, so $q\equiv1$ and $a_{n-1}=\cdots=a_0=0$: $p(z)=z^n$. Conversely, $|z^n|=1$ on the circle.</li>
</ol>
</details>
