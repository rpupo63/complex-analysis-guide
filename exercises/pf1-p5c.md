---
label: ex:iterates-tend-to-zero
source: Practice final 1, Problem 5(c)
title: iterates tend to zero
placement: n14
order: 8
---
Let $f:D(0,1)\to D(0,1)$ be holomorphic with $f(0)=0$, and suppose that $f$ is not of the form $f(z)=\lambda z$ with $\lvert\lambda\rvert=1$. Let $f_1=f$ and $f_{k+1}=f\circ f_k$ for $k\ge1$. Deduce that $f_k(z)\to0$ as $k\to\infty$, for every $z\in D(0,1)$.
<details class="sol"><summary>Hint</summary>
Fix $z$ and choose $r$ with $\lvert z\rvert\le r\lt1$. Use @ex:uniform-strict-schwarz-on-a-subdisk to get $\lvert f_k(z)\rvert\le c^k\lvert z\rvert$.
</details>
<details class="sol"><summary>Solution</summary>
Fix $z\in D(0,1)$ and choose $r$ with $\lvert z\rvert\le r\lt1$. By @ex:uniform-strict-schwarz-on-a-subdisk there is $c\lt1$ with $\lvert f(w)\rvert\le c\lvert w\rvert$ whenever $\lvert w\rvert\le r$. In particular $\lvert f(z)\rvert\le c\lvert z\rvert\le r$, so by induction $\lvert f_k(z)\rvert\le r$ for every $k$, and
\[ \lvert f_{k+1}(z)\rvert=\lvert f(f_k(z))\rvert\le c\lvert f_k(z)\rvert. \]
Hence $\lvert f_k(z)\rvert\le c^{k-1}\lvert f(z)\rvert\le c^k\lvert z\rvert\to0$ as $k\to\infty$.
</details>
