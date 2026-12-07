---
label: ex:sharpness-of-the-constant-four
source: Practice final 2, Problem 2(b)
title: sharpness of the constant four
placement: f5
order: 5
---
Show that the function $f(z)=4z$ satisfies the hypothesis of @ex:cauchy-estimate-under-a-pole-bound, so that the constant $4$ in that estimate cannot be replaced by a smaller one.
<details class="sol"><summary>Hint</summary>
Check $\lvert4z\rvert\le1/(1-\lvert z\rvert)$ on the disk, and note $f'(0)=4$.
</details>
<details class="sol"><summary>Solution</summary>
For $\lvert z\rvert\lt1$, $\lvert4z\rvert=4\lvert z\rvert$. The inequality $4r\le1/(1-r)$ for $0\le r\lt1$ is equivalent to $4r(1-r)\le1$, i.e. $4r-4r^2\le1$. The quadratic $4r-4r^2$ has maximum $1$ at $r=1/2$, so the bound holds, with equality at $\lvert z\rvert=1/2$. Thus $f(z)=4z$ satisfies the hypothesis, and $f'(0)=4$, so the constant $4$ is sharp.
</details>
