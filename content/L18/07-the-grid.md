---
id: z7
slide: Slides 8–9
title: 'Steps 3 and 4: the grid $\Gamma$'
toc: 'Steps 3 and 4: the grid Γ'
---

::: lemma {#lem:picard-grid name="the grid $\Gamma$"}
For $n\ge1$ let $b_n:=\log\big(\sqrt n+\sqrt{n-1}\big)$, and let
\[ \Gamma:=\{\pm b_n+2\pi ik:\ n\ge1,\ k\in\mathbb Z\}. \]
The slide's figure plots these points for $n\le15$, $|k|\le1$: three horizontal rows at heights $0,\pm2\pi$, each spreading out from $0$ with gaps shrinking like $\frac1{2n}$ (as $b_n\approx\frac12\log(4n)$).
<ol>
<li>$\cosh^2$ takes the value $n$ at each point $\pm b_n+2\pi ik$.</li>
<li>Every disk of radius $4$ meets $\Gamma$.</li>
</ol>
:::
::: proof
<ol>
<li>$e^{b_n}=\sqrt n+\sqrt{n-1}$, and $e^{-b_n}=\sqrt n-\sqrt{n-1}$, as the product of the two is $n-(n-1)=1$. So $\cosh b_n=\frac{e^{b_n}+e^{-b_n}}2=\sqrt n$ and $\cosh^2b_n=n$. As $\cosh$ is even and $2\pi i$-periodic, $\cosh^2(\pm b_n+2\pi ik)=n$.</li>
<li><em>Gaps on the real line.</em> $b_1=\log1=0$, and $b_n$ increases to $\infty$. As $\sqrt n+\sqrt{n-1}\ge\sqrt n$,
\[ b_{n+1}-b_n=\log\frac{\sqrt{n+1}+\sqrt n}{\sqrt n+\sqrt{n-1}}\le\log\Big(1+\sqrt{1+\tfrac1n}\Big)\le\log(1+\sqrt2)\lt1. \]
So consecutive points of $\{\pm b_n\}$ are less than $1$ apart, and every real number is within $\frac12$ of some $\pm b_n$.</li>
<li><em>In the plane.</em> Let $w=x+iy$. Take $k\in\mathbb Z$ with $|y-2\pi k|\le\pi$, and $\pm b_n$ within $\frac12$ of $x$. Then
\[ |w-(\pm b_n+2\pi ik)|\le\sqrt{\tfrac14+\pi^2}\lt4. \]
So the disk of radius $4$ about $w$ contains a point of $\Gamma$.</li>
</ol>
:::
