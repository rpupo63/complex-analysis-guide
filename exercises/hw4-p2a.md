---
label: ex:zeros-of-the-derivative-in-a-half-plane
source: Homework 4, Problem 2(a)
title: zeros of $p'$ in a half-plane
placement: n16
order: 3
---
Let $p$ be a nonconstant polynomial with zeros $a_1,\dots,a_n$, listed with multiplicity. Suppose that $\operatorname{Im}a_k\ge0$ for every $k$. Show that every zero of $p'$ lies in the closed half-plane $\{\operatorname{Im}z\ge0\}$.
<details class="sol"><summary>Hint</summary>
The sheet's hint: $\dfrac{p'(z)}{p(z)}=\sum_k\dfrac1{z-a_k}$. If $\operatorname{Im}z\lt0$, every term has positive imaginary part.
</details>
<details class="sol"><summary>Solution</summary>
<ol>
<li><em>The logarithmic derivative.</em> By the fundamental theorem of algebra (@cor:fundamental-theorem-of-algebra, applied repeatedly), $p(z)=c\prod_{k=1}^n(z-a_k)$ with $c\ne0$. The product rule gives $p'(z)=c\sum_k\prod_{j\ne k}(z-a_j)$, so for $p(z)\ne0$
\[ \frac{p'(z)}{p(z)}=\sum_{k=1}^n\frac1{z-a_k}. \]</li>
<li><em>A zero of $p'$ below the axis.</em> Let $p'(w)=0$. If $p(w)=0$, then $w$ is some $a_k$ and $\operatorname{Im}w\ge0$. Otherwise $\sum_k\frac1{w-a_k}=0$. Suppose $\operatorname{Im}w\lt0$. For each $k$,
\[ \operatorname{Im}\frac1{w-a_k}=\frac{-\operatorname{Im}(w-a_k)}{|w-a_k|^2}=\frac{\operatorname{Im}a_k-\operatorname{Im}w}{|w-a_k|^2}\gt0, \]
since $\operatorname{Im}a_k\ge0\gt\operatorname{Im}w$. So the sum has positive imaginary part and is not $0$: a contradiction. Hence $\operatorname{Im}w\ge0$.</li>
</ol>
</details>
