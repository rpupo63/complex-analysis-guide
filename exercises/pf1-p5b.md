---
label: ex:uniform-strict-schwarz-on-a-subdisk
source: Practice final 1, Problem 5(b)
title: uniform strict Schwarz on a subdisk
placement: n14
order: 7
---
Let $f:D(0,1)\to D(0,1)$ be holomorphic with $f(0)=0$, and suppose that $f$ is not of the form $f(z)=\lambda z$ with $\lvert\lambda\rvert=1$. Fix $r$ with $0\lt r\lt1$. Show that there is a constant $c\lt1$ such that $\lvert f(z)\rvert\le c\lvert z\rvert$ whenever $\lvert z\rvert\le r$.
<details class="sol"><summary>Hint</summary>
The function $g(z)=f(z)/z$ for $z\ne0$, $g(0)=f'(0)$, is holomorphic on $D(0,1)$, and a continuous function on the closed disk $\{\lvert z\rvert\le r\}$ attains its maximum.
</details>
<details class="sol"><summary>Solution</summary>
Define $g(z):=f(z)/z$ for $z\ne0$ and $g(0):=f'(0)$. Then $g$ is holomorphic on $D(0,1)$ (removable singularity at $0$, @lem:removable-singularities; or the power series of $f$ starts at degree $1$). By @ex:strict-schwarz-and-derivative, $\lvert g(z)\rvert\lt1$ for every $z\in D(0,1)$. On the compact disk $\lvert z\rvert\le r$, the continuous function $\lvert g\rvert$ attains a maximum $c:=\max_{\lvert z\rvert\le r}\lvert g(z)\rvert$. That maximum is strictly less than $1$ (each value is $\lt1$), so $c\lt1$, and $\lvert f(z)\rvert=\lvert g(z)\rvert\,\lvert z\rvert\le c\lvert z\rvert$ for $\lvert z\rvert\le r$.
</details>
