---
label: ex:values-come-arbitrarily-close
source: Practice final 1, Problem 3
title: values come arbitrarily close
placement: n16
order: 8
---
Let $f$ be a non-constant entire function. Show that the values of $f$ come arbitrarily close to every complex number: for every $w_0\in\mathbb C$ and every $r\gt0$ there is a point $z\in\mathbb C$ with $\lvert f(z)-w_0\rvert\lt r$.
<details class="sol"><summary>Hint</summary>
If not, then $1/(f-w_0)$ is a bounded entire function.
</details>
<details class="sol"><summary>Solution</summary>
Suppose not: for some $w_0$ and some $r\gt0$, $\lvert f(z)-w_0\rvert\ge r$ for all $z$. Then $g:=1/(f-w_0)$ is entire (the denominator never vanishes) and $\lvert g\rvert\le1/r$, so $g$ is bounded. By Liouville (@thm:liouville), $g$ is constant, hence $f$ is constant, a contradiction.
</details>
