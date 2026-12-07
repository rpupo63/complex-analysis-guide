---
label: ex:joukowski-injective-outside-the-disk
source: Practice final 2, Problem 4(b)
title: Joukowski injective outside the disk
placement: n12
order: 2
---
Let $J(z)=\frac12\bigl(z+1/z\bigr)$ for $z\ne0$. Show that $J$ is injective on $\{z\in\mathbb C:\lvert z\rvert\gt1\}$.
<details class="sol"><summary>Hint</summary>
$J(z)-J(z')=\frac12(z-z')\bigl(1-1/(zz')\bigr)$.
</details>
<details class="sol"><summary>Solution</summary>
The identity $J(z)-J(z')=\frac12(z-z')\bigl(1-1/(zz')\bigr)$ holds for $z,z'\ne0$. If $J(z)=J(z')$ and $z\ne z'$, then $zz'=1$. But if $\lvert z\rvert\gt1$ and $\lvert z'\rvert\gt1$, then $\lvert zz'\rvert\gt1$, so $zz'\ne1$. Hence $J(z)=J(z')$ forces $z=z'$ on $\{\lvert z\rvert\gt1\}$. (This is part of @prop:joukowski-map.)
</details>
