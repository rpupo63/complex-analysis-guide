---
label: ex:no-holomorphic-exponential-decay-values
source: Practice final 2, Problem 3(b)
title: no holomorphic exponential-decay values
placement: k2
order: 5
---
Show that there is no holomorphic function $f$ on $D(0,1)$ with $f(1/n)=e^{-n}$ for every integer $n\ge2$.
<details class="sol"><summary>Hint</summary>
If $f$ is not identically zero and $f(0)=0$, then $f(z)=z^kg(z)$ with $k\ge1$, $g$ holomorphic and $g(0)\ne0$. Then look at $g(1/n)$ as $n\to\infty$.
</details>
<details class="sol"><summary>Solution</summary>
Suppose such an $f$ exists. Continuity gives $f(0)=\lim f(1/n)=\lim e^{-n}=0$. If $f\not\equiv0$, write $f(z)=z^kg(z)$ with $k\ge1$, $g$ holomorphic, and $g(0)\ne0$ (@def:zero-of-order-m; @thm:power-series). Then
\[ g(1/n)=\frac{f(1/n)}{(1/n)^k}=n^ke^{-n}\to0 \]
as $n\to\infty$, so $g(0)=0$ by continuity, a contradiction. Hence $f\equiv0$, but $e^{-n}\ne0$. Contradiction.
</details>
