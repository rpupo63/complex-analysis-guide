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
The sheet's hint: the polynomial $q(z)=1+a_{n-1}z+\cdots+a_0z^n$ satisfies $|q(z)|=|p(z)|$ when $|z|=1$. (Strictly, $|q(z)|=|p(\bar z)|$ on $|z|=1$; the two maxima over the circle agree.) Compare $\max|q|$ with $|q(0)|=1$ by @lem:maximum-modulus. For equality, apply the open mapping theorem (@thm:open-mapping) to $q$ on the unit disk.
</details>
<details class="sol"><summary>Solution</summary>
<ol>
<li><em>The reversed polynomial.</em> $q(z)=z^np(1/z)$ for $z\ne0$, as $z^n\big(z^{-n}+a_{n-1}z^{-(n-1)}+\cdots+a_0\big)=1+a_{n-1}z+\cdots+a_0z^n$. On $|z|=1$, $1/z=\bar z$, so $|q(z)|=|z|^n|p(\bar z)|=|p(\bar z)|$. As $z$ runs over the circle so does $\bar z$; hence $\max_{|z|=1}|q|=\max_{|z|=1}|p|=:M$. (If the $a_j$ are real, $|p(\bar z)|=|\overline{p(z)}|=|p(z)|$, as the hint says.)</li>
<li><em>The bound.</em> $q$ is a polynomial, so it is holomorphic on all of $\mathbb C$, in particular near $|z|\le1$. As $q(0)=1$, @lem:maximum-modulus gives $1=|q(0)|\le M$, that is, $\max_{|z|=1}|p|\ge1$.</li>
<li><em>Equality.</em> Suppose $M=1$. By @lem:maximum-modulus, $|q(z)|\le1$ for all $|z|\le1$, so $q$ maps the open unit disk $D:=D(0,1)$ into the closed unit disk. The disk $D$ is open and connected. If $q$ were not constant on $D$, then by @thm:open-mapping the set $q(D)$ would be open; it contains $q(0)=1$, so it would contain a disk $D(1,\delta)$ and hence the point $1+\delta/2$ of modulus $\gt1$, a contradiction. (This is the argument of @rem:maximum-modulus-again: $|q|$ has an interior maximum at $0$.) So $q\equiv q(0)=1$ on $D$. Then the polynomial $q-1=a_{n-1}z+\cdots+a_0z^n$ vanishes on $D$, so all its coefficients vanish (the $k$-th coefficient is $(q-1)^{(k)}(0)/k!=0$). Thus $a_{n-1}=\cdots=a_0=0$ and $p(z)=z^n$.<br>Conversely, if $p(z)=z^n$, then $|p(z)|=1$ on $|z|=1$, so the maximum is exactly $1$.</li>
</ol>
</details>
