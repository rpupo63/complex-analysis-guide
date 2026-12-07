---
label: ex:all-zeros-inside-a-radius
source: Practice final 1, Problem 2
title: all zeros inside a radius
placement: m10
order: 7
---
Let $n\ge1$, let $a_0,\dots,a_{n-1}\in\mathbb C$, and let
\[ p(z)=z^n+a_{n-1}z^{n-1}+\cdots+a_1z+a_0,\qquad R=1+\lvert a_0\rvert+\lvert a_1\rvert+\cdots+\lvert a_{n-1}\rvert. \]
Show that $p$ has exactly $n$ zeros, counted with multiplicity, in the disk $\{z:\lvert z\rvert\lt R\}$.
<details class="sol"><summary>Hint</summary>
Use Rouché's theorem to compare $p(z)$ with $z^n$ on the circle $\lvert z\rvert=R$. Since $R\ge1$, one has $R^k\le R^{n-1}$ for $0\le k\le n-1$.
</details>
<details class="sol"><summary>Solution</summary>
On $\lvert z\rvert=R$, write $f(z):=z^n$ and $g:=p$, so $f-g=-(a_{n-1}z^{n-1}+\cdots+a_0)$. Then
\[ \lvert f-g\rvert\le\sum_{k=0}^{n-1}\lvert a_k\rvert R^k\le\Big(\sum_{k=0}^{n-1}\lvert a_k\rvert\Big)R^{n-1}, \]
using $R\ge1$ so $R^k\le R^{n-1}$. The definition of $R$ gives $\sum\lvert a_k\rvert=R-1$, hence
\[ \lvert f-g\rvert\le(R-1)R^{n-1}\lt R\cdot R^{n-1}=R^n=\lvert f\rvert. \]
By @thm:rouche, $p$ has as many zeros in $D(0,R)$ as $z^n$, namely $n$ (a zero of order $n$ at $0$, @def:zero-of-order-m).
</details>
