---
label: ex:gauss-lucas-for-disks
source: Homework 4, Problem 2(b)
title: zeros of $p'$ in a disk
placement: n16
order: 4
---
Deduce from @ex:zeros-of-the-derivative-in-a-half-plane that every closed disk that contains all the zeros of $p$ also contains all the zeros of $p'$.
<details class="sol"><summary>Hint</summary>
Part (a) holds for every closed half-plane, after an affine change of variable. A point outside a closed disk is separated from it by a closed half-plane that contains the disk.
</details>
<details class="sol"><summary>Solution</summary>
Let $K=\{|z-c|\le\rho\}$ contain all zeros of $p$, and suppose $p'(w)=0$ with $|w-c|\gt\rho$.
<ol>
<li><em>A separating half-plane.</em> Let $u:=\frac{w-c}{|w-c|}$, a unit vector, and $\Pi:=\{z:\operatorname{Re}((z-c)\bar u)\le\rho\}$. For $z\in K$, $\operatorname{Re}((z-c)\bar u)\le|z-c|\le\rho$, so $K\subseteq\Pi$. But $\operatorname{Re}((w-c)\bar u)=|w-c|\gt\rho$, so $w\notin\Pi$.</li>
<li><em>Change of variable.</em> Write $z=c+u(\rho+i\zeta)$. Then $\operatorname{Re}((z-c)\bar u)=\rho-\operatorname{Im}\zeta$, so $z\in\Pi$ if and only if $\operatorname{Im}\zeta\ge0$. Let $q(\zeta):=p(c+u(\rho+i\zeta))$, a nonconstant polynomial. Its zeros correspond to the zeros of $p$, which lie in $K\subseteq\Pi$, so they have $\operatorname{Im}\zeta\ge0$.</li>
<li><em>Apply (a).</em> $q'(\zeta)=iu\,p'(c+u(\rho+i\zeta))$, so the zeros of $q'$ correspond to the zeros of $p'$. By @ex:zeros-of-the-derivative-in-a-half-plane they have $\operatorname{Im}\zeta\ge0$, so every zero of $p'$ lies in $\Pi$. This contradicts $w\notin\Pi$.</li>
</ol>
<p>The same argument, with every closed half-plane containing the zeros, gives the Gauss–Lucas theorem: the zeros of $p'$ lie in the convex hull of the zeros of $p$.</p>
</details>
