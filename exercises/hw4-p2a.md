---
label: ex:zeros-of-the-derivative-in-a-half-plane
source: Homework 4, Problem 2(a)
title: zeros of $p'$ in a half-plane
placement: n16
order: 3
---
Let $p$ be a nonconstant polynomial with zeros $a_1,\dots,a_n$, listed with multiplicity. Suppose that $\operatorname{Im}a_k\ge0$ for every $k$. Show that every zero of $p'$ lies in the closed half-plane $\{\operatorname{Im}z\ge0\}$.
<details class="sol"><summary>Hint</summary>
The sheet's hint: $\dfrac{p'(z)}{p(z)}=\sum_k\dfrac1{z-a_k}$. The fundamental theorem of algebra (@cor:fundamental-theorem-of-algebra) splits $p$ into linear factors, and this sum is the logarithmic derivative of that product. If $\operatorname{Im}z\lt0$, every term has positive imaginary part.
</details>
<details class="sol"><summary>Solution</summary>
<ol>
<li><em>Linear factors.</em> Let $d:=\deg p\ge1$. For any $b$, each $z^j-b^j=(z-b)(z^{j-1}+z^{j-2}b+\dots+b^{j-1})$, so $p(z)-p(b)=(z-b)\,r(z)$ with $r$ a polynomial of degree $d-1$. By @cor:fundamental-theorem-of-algebra, $p$ has a zero $b$, so $p=(z-b)\,r$. Repeat with $r$ while its degree is $\ge1$. After $d$ steps,
\[ p(z)=c\prod_{j=1}^{d}(z-b_j),\qquad c\ne0. \]
Group equal factors: $p=(z-b)^m g$ with $g$ a polynomial and $g(b)\ne0$. Then the Taylor coefficients of $p$ at $b$ vanish below index $m$ and the $m$-th one is $g(b)\ne0$, so $b$ is a zero of order $m$ (@def:order-of-a-zero). Hence the $b_j$ are exactly the zeros $a_1,\dots,a_n$ listed with multiplicity, $n=d$, and $p(z)=c\prod_{k=1}^n(z-a_k)$.</li>
<li><em>The logarithmic derivative.</em> The product rule gives $p'(z)=c\sum_k\prod_{j\ne k}(z-a_j)$. So, for $p(z)\ne0$,
\[ \frac{p'(z)}{p(z)}=\sum_{k=1}^n\frac1{z-a_k}. \]
This is the logarithmic derivative $p'/p$ of @lem:logarithmic-derivative. A zero $a$ of order $m$ contributes $\frac m{z-a}$, the same product-rule computation as in the pole case of that lemma's proof, with $-m$ replaced by $m$. The constant $c$ contributes nothing.</li>
<li><em>A zero of $p'$ below the axis.</em> Let $p'(w)=0$. If $p(w)=0$, then $w$ is some $a_k$ and $\operatorname{Im}w\ge0$. Otherwise $\sum_k\frac1{w-a_k}=0$. Suppose $\operatorname{Im}w\lt0$. For each $k$,
\[ \operatorname{Im}\frac1{w-a_k}=\frac{-\operatorname{Im}(w-a_k)}{|w-a_k|^2}=\frac{\operatorname{Im}a_k-\operatorname{Im}w}{|w-a_k|^2}\gt0, \]
since $\operatorname{Im}a_k\ge0\gt\operatorname{Im}w$. So the sum has positive imaginary part and is not $0$. This is a contradiction. Hence $\operatorname{Im}w\ge0$.</li>
</ol>
</details>
