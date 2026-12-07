---
label: ex:no-holomorphic-alternating-values
source: Practice final 2, Problem 3(a)
title: no holomorphic alternating values
placement: k2
order: 4
---
Show that there is no holomorphic function $f$ on $D(0,1)$ with $f(1/n)=(-1)^n/n$ for every integer $n\ge2$.
<details class="sol"><summary>Hint</summary>
Compare the values at the even points $1/(2k)$ with the function $z$.
</details>
<details class="sol"><summary>Solution</summary>
Suppose such an $f$ exists. At the points $1/(2k)$ ($k\ge1$), one has $f(1/(2k))=1/(2k)$. So $f$ and the identity function $z$ agree on a sequence with limit $0\in D(0,1)$. By the identity theorem (@thm:identity-theorem-l10) on the connected set $D(0,1)$, $f(z)=z$ for all $z\in D(0,1)$. But then $f(1/3)=1/3\ne-1/3=(-1)^3/3$. Contradiction.
</details>
