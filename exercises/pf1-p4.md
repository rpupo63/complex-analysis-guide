---
label: ex:pf1-polynomial-bounded-on-the-circle
source: Practice final 1, Problem 4
title: a polynomial bounded on the circle grows at most like $|z|^n$
placement: j6
order: 40
---
Let $n\ge0$ and let $p$ be a polynomial of degree at most $n$ with $|p(z)|\le1$ for $|z|=1$. Show that $|p(z)|\le|z|^n$ for all $|z|\ge1$.
<details class="sol"><summary>Hint</summary>
(Official hint.) Check that $q(w)=w^np(1/w)$, for $w\ne0$, is given by a polynomial in $w$, and apply the maximum modulus principle to this polynomial on $\{|w|\le1\}$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> A bound <em>outside</em> the disk from a bound on the circle: turn the outside into the inside with $w=1/z$, then use maximum modulus.</p>
<p><b>Solution.</b> Write $p(z)=\sum_{k=0}^nc_kz^k$. Then $q(w)=w^n\sum_kc_kw^{-k}=\sum_{k=0}^nc_kw^{n-k}$ is a polynomial, so it is holomorphic on $\mathbb C$. For $|w|=1$, $|1/w|=1$, so $|q(w)|=|p(1/w)|\le1$. By @lem:maximum-modulus, $|q(w)|\le1$ for $|w|\le1$. Now let $|z|\ge1$ and $w=1/z$, so $0\lt|w|\le1$. Then $p(z)=q(w)/w^n$, and
\[ |p(z)|=\frac{|q(w)|}{|w|^n}\le|z|^n. \]</p>
<p><b>Common mistakes.</b> Applying maximum modulus to $p$ on the unbounded region $|z|\ge1$, where it does not hold. Forgetting to check that $q$ has no negative powers (this needs $\deg p\le n$).</p>
<p><b>Same skill.</b> Homework 4, Problem 4 (the same reflection $q$); @ex:pf3-modulus-one-on-the-circle (Lecture 12).</p>
</details>
