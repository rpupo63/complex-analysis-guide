---
label: ex:polynomial-bound-outside-the-disk
source: Practice final 1, Problem 4
title: polynomial bound outside the disk
placement: j6
order: 5
---
Let $n\ge0$ be an integer, and let $p$ be a polynomial of degree at most $n$ such that $\lvert p(z)\rvert\le1$ whenever $\lvert z\rvert=1$. Show that $\lvert p(z)\rvert\le\lvert z\rvert^n$ for all $z\in\mathbb C$ with $\lvert z\rvert\ge1$.
<details class="sol"><summary>Hint</summary>
Check that $q(w)=w^n p(1/w)$, defined for $w\ne0$, is given by a polynomial in $w$, and apply the maximum modulus principle to this polynomial on $\{\lvert w\rvert\le1\}$.
</details>
<details class="sol"><summary>Solution</summary>
Write $p(z)=\sum_{k=0}^n a_kz^k$. For $w\ne0$,
\[ q(w):=w^n p(1/w)=\sum_{k=0}^n a_kw^{n-k} \]
is a polynomial (of degree at most $n$), so it extends holomorphically to $w=0$ by setting $q(0)=a_n$. On $\lvert w\rvert=1$ one has $\lvert1/w\rvert=1$, so $\lvert q(w)\rvert=\lvert p(1/w)\rvert\le1$. By maximum modulus (@lem:maximum-modulus) on the closed unit disk, $\lvert q(w)\rvert\le1$ for $\lvert w\rvert\le1$. Now take $z$ with $\lvert z\rvert\ge1$ and set $w=1/z$: then $\lvert w\rvert\le1$, and
\[ \lvert p(z)\rvert=\lvert z\rvert^n\lvert q(1/z)\rvert\le\lvert z\rvert^n. \]
</details>
