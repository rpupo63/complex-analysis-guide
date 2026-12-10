---
label: ex:pf4-rouche-with-an-exponential
source: Practice final 4, Problem 2
title: Rouché with an exponential
placement: m10
order: 51
---
Let $\lambda\gt1$ and $h(z)=\lambda-z-e^{-z}$. (a) Show that every zero $z$ of $h$ with $\operatorname{Re}z\ge0$ lies in $D(\lambda,1)$. (b) Show that $h$ has exactly one zero in $D(\lambda,1)$, counted with multiplicity. (c) Deduce that $h$ has exactly one zero in $\{\operatorname{Re}z\gt0\}$, and that it is real and lies in $(\lambda-1,\lambda)$.
<details class="sol"><summary>Hint</summary>
(a) At a zero, $|\lambda-z|=|e^{-z}|=e^{-\operatorname{Re}z}$. (b) Rouché with $\lambda-z$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> Polynomial plus exponential: Rouché with the exponential as the small term. @thm:rouche is stated for disks, so find a disk on whose boundary $|e^{-z}|\lt|\lambda-z|$. Part (a) uses the equation itself to locate the zeros first.</p>
<p><b>(a)</b> If $h(z)=0$ and $\operatorname{Re}z\ge0$, then $|\lambda-z|=e^{-\operatorname{Re}z}\le1$. Equality would force $\operatorname{Re}z=0$, $z=iy$, but then $|\lambda-iy|\ge\lambda\gt1$. So $|\lambda-z|\lt1$.</p>
<p><b>(b)</b> On $|z-\lambda|=1$, $\operatorname{Re}z\ge\lambda-1\gt0$, so with $f=\lambda-z$, $g=h$: $|f-g|=e^{-\operatorname{Re}z}\lt1=|f|$. By @thm:rouche $h$ has as many zeros in $D(\lambda,1)$ as $\lambda-z$, namely one.</p>
<p><b>(c)</b> $D(\lambda,1)$ lies in $\{\operatorname{Re}z\gt0\}$; by (a) it contains every zero there, and by (b) exactly one. On $\mathbb R$, $h(\lambda-1)=1-e^{1-\lambda}\gt0$ and $h(\lambda)=-e^{-\lambda}\lt0$, so by the [intermediate value theorem](apx:A24) $h$ has a real zero in $(\lambda-1,\lambda)$. It is positive, so it is that unique zero.</p>
<p><b>Common mistakes.</b> Rouché on a half-disk or on a large circle $|z|=R$ (on its left half $e^{-z}$ is huge). Forgetting the boundary case $\operatorname{Re}z=0$ in (a). Showing a real zero exists but not that it is the only one.</p>
<p><b>Same skill.</b> @ex:counting-solutions-with-rouche; Practice midterm 1, Problem 3.</p>
</details>
