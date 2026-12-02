---
label: ex:periodic-entire-functions-of-bounded-type
source: Homework 4, Problem 7(b)
title: periodic entire functions of exponential type $2\pi$
placement: p4
order: 5
---
In @ex:periodic-entire-functions-factor-through-exp, suppose in addition that there is a constant $M$ with $|f(z)|\le Me^{2\pi|\operatorname{Im}z|}$ for all $z\in\mathbb C$. Show that $f(z)=\alpha e^{-2\pi iz}+\beta+\gamma e^{2\pi iz}$ for some constants $\alpha,\beta,\gamma$.
<details class="sol"><summary>Hint</summary>
The sheet's hint: estimate the Laurent coefficients of $g$ on the circle $|w|=\rho$, and let $\rho\to\infty$ or $\rho\to0$.
</details>
<details class="sol"><summary>Solution</summary>
<ol>
<li><em>Laurent series.</em> $g$ is holomorphic on $0\lt|w|\lt\infty$, so $g(w)=\sum_{n\in\mathbb Z}c_nw^n$ there, with
\[ c_n=\frac1{2\pi i}\oint_{|w|=\rho}g(w)\,w^{-n-1}\,dw\qquad\text{for every }\rho\gt0 \]
([E.5](apx:E5), cited). By the [ML estimate](apx:A25), $|c_n|\le\rho^{-n}\max_{|w|=\rho}|g|$.</li>
<li><em>The bound on a circle.</em> If $w=e^{2\pi iz}$, then $|w|=e^{-2\pi\operatorname{Im}z}$. So on $|w|=\rho$, $e^{2\pi|\operatorname{Im}z|}=\max(\rho,1/\rho)$, and $|g(w)|=|f(z)|\le M\max(\rho,1/\rho)$.</li>
<li><em>Most coefficients vanish.</em> For $n\ge2$ and $\rho\ge1$: $|c_n|\le M\rho^{1-n}\to0$ as $\rho\to\infty$. For $n\le-2$ and $\rho\le1$: $|c_n|\le M\rho^{-n-1}\to0$ as $\rho\to0$. So $c_n=0$ for $|n|\ge2$.</li>
<li><em>Conclusion.</em> $g(w)=c_{-1}w^{-1}+c_0+c_1w$, so $f(z)=g(e^{2\pi iz})=\alpha e^{-2\pi iz}+\beta+\gamma e^{2\pi iz}$ with $\alpha=c_{-1}$, $\beta=c_0$, $\gamma=c_1$.</li>
</ol>
</details>
