---
label: ex:periodic-entire-functions-of-bounded-type
source: Homework 4, Problem 7(b)
title: periodic entire functions of exponential type $2\pi$
placement: n16
order: 7
---
In @ex:periodic-entire-functions-factor-through-exp, suppose in addition that there is a constant $M$ with $|f(z)|\le Me^{2\pi|\operatorname{Im}z|}$ for all $z\in\mathbb C$. Show that $f(z)=\alpha e^{-2\pi iz}+\beta+\gamma e^{2\pi iz}$ for some constants $\alpha,\beta,\gamma$.
<details class="sol"><summary>Hint</summary>
The sheet's hint: estimate the Laurent coefficients of $g$. With the tools of this lecture: show $|g(w)|\le M\max(|w|,1/|w|)$. Then $G(w):=w\,g(w)$ is bounded near $0$ (@lem:removable-singularities), so it is entire, and $|G(w)|\le M(1+|w|)^2$. Apply the growth form of Liouville's theorem (@rem:growth-bounds-the-same-proof).
</details>
<details class="sol"><summary>Solution</summary>
Let $g$ be as in @ex:periodic-entire-functions-factor-through-exp, so $g$ is holomorphic on $\mathbb C\setminus\{0\}$ and $f(z)=g(e^{2\pi iz})$.
<ol>
<li><em>The bound for $g$.</em> Let $w\ne0$ and choose $z$ with $e^{2\pi iz}=w$. Then $|w|=e^{-2\pi\operatorname{Im}z}$, so $e^{2\pi|\operatorname{Im}z|}=\max(|w|,1/|w|)$, and
\[ |g(w)|=|f(z)|\le M\max\big(|w|,1/|w|\big). \]</li>
<li><em>Remove the singularity at $0$.</em> Put $G(w):=w\,g(w)$, holomorphic on $\mathbb C\setminus\{0\}$. For $0\lt|w|\le1$, step 1 gives $|G(w)|\le|w|\cdot M/|w|=M$. So $G$ is bounded near $0$, and by @lem:removable-singularities it extends to an entire function, still called $G$.</li>
<li><em>Growth of $G$.</em> For $|w|\le1$, $|G(w)|\le M$ (step 2, and at $w=0$ by continuity). For $|w|\ge1$, step 1 gives $|G(w)|\le|w|\cdot M|w|=M|w|^2$. So $|G(w)|\le M(1+|w|)^2$ for all $w$.</li>
<li><em>$G$ is a quadratic polynomial.</em> Write $G(w)=\sum_{n\ge0}a_nw^n$ on $\mathbb C$ (@thm:power-series). Cauchy's estimate (@cor:cauchys-estimate) on $|w|=R$ gives $|a_n|\le M(1+R)^2R^{-n}$, which tends to $0$ as $R\to\infty$ when $n\ge3$. So $a_n=0$ for $n\ge3$ (this is @rem:growth-bounds-the-same-proof with $k=2$), and $G(w)=a_0+a_1w+a_2w^2$.</li>
<li><em>Conclusion.</em> For $w\ne0$, $g(w)=G(w)/w=a_0w^{-1}+a_1+a_2w$. So
\[ f(z)=g(e^{2\pi iz})=\alpha e^{-2\pi iz}+\beta+\gamma e^{2\pi iz},\qquad \alpha=a_0,\ \beta=a_1,\ \gamma=a_2. \]</li>
</ol>
<p>The $a_n$ are the [Laurent coefficients](apx:E5) of $g$, shifted by one: $a_n=c_{n-1}$. Step 4 is the sheet's hint for $n-1\ge2$. Step 2 replaces the hint for $n-1\le-2$, where one would let the circle shrink to $0$ instead.</p>
</details>
