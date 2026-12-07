---
label: ex:cauchy-estimate-under-a-pole-bound
source: Practice final 2, Problem 2(a)
title: Cauchy estimate under a pole bound
placement: f5
order: 4
---
Let $f$ be holomorphic on $D=D(0,1)$ with $\lvert f(z)\rvert\le\dfrac{1}{1-\lvert z\rvert}$ for all $z\in D$. Show that $\lvert f'(0)\rvert\le4$.
<details class="sol"><summary>Hint</summary>
Use Cauchy's estimate on the circle $\lvert z\rvert=r$, and then choose $r$.
</details>
<details class="sol"><summary>Solution</summary>
On $\lvert z\rvert=r\lt1$, $\lvert f\rvert\le1/(1-r)$. Cauchy's estimate (@cor:cauchys-estimate) gives $\lvert f'(0)\rvert\le(1/r)\cdot1/(1-r)$. The function $r\mapsto1/(r(1-r))$ on $(0,1)$ is minimized at $r=1/2$, where its value is $4$. Hence $\lvert f'(0)\rvert\le4$.
</details>
