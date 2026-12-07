---
label: ex:strict-schwarz-and-derivative
source: Practice final 1, Problem 5(a)
title: strict Schwarz and derivative
placement: n14
order: 6
---
Let $f:D(0,1)\to D(0,1)$ be holomorphic with $f(0)=0$, and suppose that $f$ is not of the form $f(z)=\lambda z$ with $\lvert\lambda\rvert=1$. Show that $\lvert f(z)\rvert\lt\lvert z\rvert$ for all $z\in D(0,1)$ with $z\ne0$, and that $\lvert f'(0)\rvert\lt1$.
<details class="sol"><summary>Hint</summary>
Apply the Schwarz lemma (@thm:schwarz-lemma); the equality cases are exactly the rotations $f(z)=\lambda z$.
</details>
<details class="sol"><summary>Solution</summary>
By the Schwarz lemma (@thm:schwarz-lemma), $\lvert f(z)\rvert\le\lvert z\rvert$ for all $z\in D(0,1)$ and $\lvert f'(0)\rvert\le1$, with equality $\lvert f(z_0)\rvert=\lvert z_0\rvert$ at some $z_0\ne0$, or $\lvert f'(0)\rvert=1$, if and only if $f(z)=\lambda z$ for some $\lvert\lambda\rvert=1$. By hypothesis $f$ is not of that form, so both inequalities are strict: $\lvert f(z)\rvert\lt\lvert z\rvert$ for $z\ne0$, and $\lvert f'(0)\rvert\lt1$.
</details>
