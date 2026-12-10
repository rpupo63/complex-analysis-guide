---
label: ex:pf1-all-zeros-of-a-monic-polynomial
source: Practice final 1, Problem 2
title: all zeros of a monic polynomial in one disk
placement: m10
order: 40
---
Let $n\ge1$, $a_0,\dots,a_{n-1}\in\mathbb C$, $p(z)=z^n+a_{n-1}z^{n-1}+\dots+a_0$ and $R=1+|a_0|+\dots+|a_{n-1}|$. Show that $p$ has exactly $n$ zeros, counted with multiplicity, in $D(0,R)$.
<details class="sol"><summary>Hint</summary>
(Official hint.) Use Rouché's theorem to compare $p(z)$ with $z^n$ on $|z|=R$. Since $R\ge1$, $R^k\le R^{n-1}$ for $0\le k\le n-1$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> "Exactly $n$ zeros in a disk" for a polynomial: Rouché against the leading term on the boundary circle.</p>
<p><b>Solution.</b> Take $f=z^n$ and $g=p$ in @thm:rouche. On $|z|=R$,
\[ |f-g|=\Bigl|\sum_{k=0}^{n-1}a_kz^k\Bigr|\le\sum_{k=0}^{n-1}|a_k|R^k\le R^{n-1}\sum_{k=0}^{n-1}|a_k|=R^{n-1}(R-1)\lt R^n=|f|. \]
So $p$ has as many zeros in $D(0,R)$ as $z^n$, which has a zero of order $n$ at $0$ (@def:zero-of-order-m). A polynomial of degree $n$ has $n$ zeros in all (@cor:fundamental-theorem-of-algebra, Lecture 12), so they all lie in $D(0,R)$.</p>
<p><b>Why.</b> $R$ is chosen so that $\sum|a_k|=R-1$, which makes the last step exact. The strict inequality comes from $R^{n-1}(R-1)=R^n-R^{n-1}\lt R^n$.</p>
<p><b>Common mistakes.</b> Using $R^k\le R^{n-1}$ without noting $R\ge1$. Ending with $\le$ instead of $\lt$.</p>
<p><b>Same skill.</b> Homework 3, Problem 3 (zeros in $|z|\lt1+\max|a_k|$); @ex:pf3-rouche-on-an-annulus.</p>
</details>
