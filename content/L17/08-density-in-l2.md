---
id: y8
slide: Slide 9
title: 'Proof of "if", step 1: density in $L^2$'
toc: 'Proof of "if", step 1: density in L²'
---

::: proposition {#prop:muntz-density-in-l2 name="density in $L^2$"}
Let $\lambda_n\gt0$ be distinct, with $\lambda_n\to\infty$ and $\sum_n1/\lambda_n=\infty$. Then $\operatorname{span}\{t^{\lambda_n}:n\ge1\}$ is dense in $L^2[0,1]$.
:::
::: proof
Let $h\in L^2[0,1]$ with $h\perp t^{\lambda_n}$ for every $n$.
<ol>
<li>The Mellin transform $F_h$ is holomorphic on $\operatorname{Re}z\gt-\frac12$, bounded by $\|h\|$ on $\operatorname{Re}z\gt0$, and $F_h(\lambda_n)=\langle t^{\lambda_n},h\rangle=0$ (@prop:mellin-transform-properties).</li>
<li>By @cor:blaschke-half-plane, $F_h\equiv0$ on $\operatorname{Re}z\gt0$. The half-plane $\operatorname{Re}z\gt-\frac12$ is connected, so $F_h\equiv0$ there too (@thm:identity-theorem-l10).</li>
<li>So $\langle t^j,h\rangle=F_h(j)=0$ for $j=0,1,2,\dots$: $h$ is orthogonal to the polynomials, which are dense in $L^2[0,1]$ ([D.8](apx:D8)). By the projection theorem ([D.8](apx:D8)) applied to the polynomials, $h=0$.</li>
<li>So $0$ is the only element orthogonal to every $t^{\lambda_n}$, hence to their span, and the projection theorem gives the claim.</li>
</ol>
:::
