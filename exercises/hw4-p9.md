---
label: ex:two-zeros-at-plus-minus-one-half
source: Homework 4, Problem 9
title: two zeros at $\pm\frac12$
placement: n14
order: 4
---
Let $f:D\to D$ be holomorphic with $f(1/2)=f(-1/2)=0$. Show that $|f(0)|\le1/4$, and find all such $f$ for which equality holds.
<details class="sol"><summary>Hint</summary>
Divide $f$ by $B:=\varphi_{1/2}\,\varphi_{-1/2}$ (@def:automorphism-varphi-a), which has modulus $1$ on the circle, and apply the maximum modulus principle to the quotient.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>Answer.</b> $|f(0)|\le\frac14$, with equality exactly for $f(z)=c\,\dfrac{4z^2-1}{4-z^2}$, $|c|=1$.</p>
<ol>
<li><em>The Blaschke factor.</em> Let $B(z):=\varphi_{1/2}(z)\,\varphi_{-1/2}(z)$, with $\varphi_a(z)=\frac{a-z}{1-\bar az}$. It is holomorphic for $|z|\lt2$, has simple zeros at $\pm\frac12$ and no others, and $|B|=1$ on $|z|=1$: for real $a$ and $|z|=1$, $|1-az|=|\bar z-a|=|z-a|$. Also $B(0)=\frac12\cdot(-\frac12)=-\frac14$, and
\[ B(z)=\frac{(\frac12-z)(-\frac12-z)}{(1-\frac z2)(1+\frac z2)}=\frac{z^2-\frac14}{1-\frac{z^2}4}=\frac{4z^2-1}{4-z^2}. \]</li>
<li><em>The quotient.</em> $G:=f/B$ is holomorphic on $D$ except at $\pm\frac12$. There, $f$ vanishes and $B$ has a simple zero, so $G$ is bounded nearby and extends holomorphically (@lem:removable-singularities).</li>
<li><em>$|G|\le1$.</em> $B$ is continuous on the closed disk with $|B|=1$ on the circle, so $m(r):=\min_{|z|=r}|B|\to1$ as $r\to1$ ([uniform continuity](apx:A16)). For $r$ near $1$ and $|z|\le r$, @lem:maximum-modulus gives $|G(z)|\le\max_{|\zeta|=r}\frac{|f(\zeta)|}{|B(\zeta)|}\le\frac1{m(r)}$. Let $r\to1$: $|G|\le1$ on $D$.</li>
<li><em>The bound.</em> $|f(0)|=|B(0)|\,|G(0)|=\frac14|G(0)|\le\frac14$.</li>
<li><em>Equality.</em> If $|f(0)|=\frac14$, then $|G(0)|=1=\sup_D|G|$, so $G$ is a constant $c$ with $|c|=1$ (@rem:maximum-modulus-again), and $f=cB$. Conversely $cB$ maps $D$ into $D$ ($|B|\lt1$ inside, by the same maximum modulus argument and $B$ non-constant), vanishes at $\pm\frac12$, and $|cB(0)|=\frac14$.</li>
</ol>
</details>
