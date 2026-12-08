---
label: ex:pf2-cauchy-estimate-and-choosing-the-radius
source: Practice final 2, Problem 2
title: Cauchy's estimate and choosing the radius
placement: f5
order: 40
---
Let $f$ be holomorphic on $D(0,1)$ with $|f(z)|\le\frac1{1-|z|}$. (a) Show that $|f'(0)|\le4$. (b) Show that $f(z)=4z$ satisfies the hypothesis, so $4$ cannot be replaced by a smaller constant.
<details class="sol"><summary>Hint</summary>
(Official hint.) Use Cauchy's estimate on the circle $|z|=r$, and then choose $r$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> A bound on $|f|$ that blows up at the boundary and a question about a Taylor coefficient: Cauchy's estimate on a circle of radius $r$, then the best $r$. A small circle has a weak factor $1/r$; a large one has a large $M(r)$.</p>
<p><b>(a)</b> For $0\lt r\lt1$, $f$ is holomorphic near $|z|\le r$ and $M(r)=\max_{|z|=r}|f|\le\frac1{1-r}$. Since $f'(0)=a_1$, @cor:cauchys-estimate gives
\[ |f'(0)|\le\frac{M(r)}r\le\frac1{r(1-r)}. \]
The product $r(1-r)$ is largest at $r=\frac12$, where it is $\frac14$. So $|f'(0)|\le4$.</p>
<p><b>(b)</b> $|4z|\le\frac1{1-|z|}$ means $4|z|(1-|z|)\le1$, that is $(2|z|-1)^2\ge0$, which is true. And $f'(0)=4$.</p>
<p><b>Common mistakes.</b> Letting $r\to1$, which makes the bound blow up. Not checking (b) for every $z$, only at one point.</p>
<p><b>Same skill.</b> @ex:pf4-growth-and-double-periodicity (a); @ex:entire-functions-of-square-root-growth. The front matter lists "Choose the radius to balance growth against decay" as a technique.</p>
</details>
