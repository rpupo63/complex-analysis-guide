---
id: q19
slide: Slides 12–13
title: Hadamard's three circles theorem
---

<p>The proofs in this section and the next use the maximum modulus principle on regions other than disks. The slides use it without comment; here is the form needed.</p>

::: lemma {#lem:maximum-modulus-on-a-bounded-region name="maximum modulus on a bounded region"}
Let $U$ be a bounded connected open set, and let $g$ be holomorphic on $U$ and continuous on $\overline U$. Then $|g(z)|\le\max_{\partial U}|g|$ for every $z\in\overline U$.
:::
::: proof
$\overline U$ is closed and bounded, hence [compact](apx:C5), so the continuous function $|g|$ has a maximum on $\overline U$ at some point $z_1$. If $z_1\in\partial U$ we are done. If $z_1\in U$ and $g$ is not constant, @rem:maximum-modulus-again forbids an interior maximum of $|g|$. If $g$ is constant, $|g|$ equals its value on $\partial U$, which is nonempty since $U$ is bounded and $\ne\mathbb C$.
:::

::: motivation
<p>For an entire function, $\class{ntn-Mr}{M}(r)$ increases with $r$ (@lem:maximum-modulus). That says nothing about how fast it increases between two radii. For $f(z)=z^k$, $\log\class{ntn-Mr}{M}(r)=k\log r$ is linear in $\log r$. Hadamard's theorem says that linear is the extreme case: the graph always bends upward.</p>
:::

::: theorem {#thm:three-circles name="Hadamard's three circles theorem"}
Let $0\lt r_1\lt r_2$, let $f$ be holomorphic near the closed annulus $r_1\le|z|\le r_2$, and let $\class{ntn-Mr}{M}(r):=\max_{|z|=r}|f|$. If $r=r_1^{1-\lambda}r_2^{\lambda}$ with $0\le\lambda\le1$, then
\[ \class{ntn-Mr}{M}(r)\le\class{ntn-Mr}{M}(r_1)^{1-\lambda}\,\class{ntn-Mr}{M}(r_2)^{\lambda}. \]
Equivalently, if $f\not\equiv0$, then $\log\class{ntn-Mr}{M}(r)$ is a convex function of $\log r$ on $[\log r_1,\log r_2]$.
:::

<p>The slide's figure plots $\log\class{ntn-Mr}{M}$ against $\log r$ between $\log r_1$ and $\log r_2$: the graph lies below the chord joining its endpoints.</p>
::: proof
If $f\equiv0$ there is nothing to prove. Otherwise $f$ is not identically $0$ on either boundary circle (@thm:identity-theorem-l10, on a connected open neighbourhood of the annulus), so $M_1:=\class{ntn-Mr}{M}(r_1)\gt0$ and $M_2:=\class{ntn-Mr}{M}(r_2)\gt0$.
<ol>
<li><em>An auxiliary function.</em> For $q\in\mathbb Z$ and an integer $b\ge1$, the function $z^qf(z)^b$ is holomorphic near the annulus, as $0$ is not in it. By @lem:maximum-modulus-on-a-bounded-region on the open annulus, for $|z|=r$,
\[ r^q|f(z)|^b\le\max\big(r_1^qM_1^b,\ r_2^qM_2^b\big). \]</li>
<li><em>Any real exponent.</em> Take $b$-th roots: $r^{q/b}|f(z)|\le\max\big(r_1^{q/b}M_1,\ r_2^{q/b}M_2\big)$. Both sides are continuous functions of the exponent $q/b$, and every real $\alpha$ is a limit of rationals $q/b$. So for every $\alpha\in\mathbb R$ and $|z|=r$,
\[ |f(z)|\le\max\Big(\big(\tfrac{r_1}{r}\big)^\alpha M_1,\ \big(\tfrac{r_2}{r}\big)^\alpha M_2\Big). \]</li>
<li><em>Balancing.</em> Choose $\alpha:=\log(M_2/M_1)/\log(r_1/r_2)$, so that $r_1^\alpha M_1=r_2^\alpha M_2=:K$. Then $r^\alpha\class{ntn-Mr}{M}(r)\le K$. Since $r^\alpha=(r_1^\alpha)^{1-\lambda}(r_2^\alpha)^\lambda$,
\[ r^\alpha\class{ntn-Mr}{M}(r)\le K=K^{1-\lambda}K^\lambda=(r_1^\alpha M_1)^{1-\lambda}(r_2^\alpha M_2)^\lambda=r^\alpha M_1^{1-\lambda}M_2^\lambda. \]
Divide by $r^\alpha$.</li>
<li><em>Convexity.</em> Taking logarithms, $\log\class{ntn-Mr}{M}(r)\le(1-\lambda)\log M_1+\lambda\log M_2$ when $\log r=(1-\lambda)\log r_1+\lambda\log r_2$. The same holds for every pair of radii $r_1\le s_1\lt s_2\le r_2$ in place of $r_1,r_2$ ($f$ is holomorphic near the smaller annulus). This is the definition of convexity of $\log r\mapsto\log\class{ntn-Mr}{M}(r)$.</li>
</ol>
:::

::: plain
<p>The logarithm of the maximum of $|f|$ on a circle is a convex function of the logarithm of the radius. The maximum on a middle circle is at most a weighted geometric mean of the maxima on two outer circles. Powers of $z$ give equality.</p>
:::
