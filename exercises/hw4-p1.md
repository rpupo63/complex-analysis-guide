---
label: ex:integral-of-e-to-the-2-cos
source: Homework 4, Problem 1
title: integral of $e^{2\cos\theta}$
placement: h16
order: 5
---
Show that
\[ \int_0^{2\pi}e^{2\cos\theta}\,d\theta=2\pi\sum_{k=0}^\infty\frac1{(k!)^2}. \]
<details class="sol"><summary>Hint</summary>
Expand $e^{2\cos\theta}$ in its power series and integrate term by term, writing $2\cos\theta=e^{i\theta}+e^{-i\theta}$. Equivalently, with $z=e^{i\theta}$ the integral is $\oint_{|z|=1}e^{z+1/z}\,\frac{dz}{iz}$, and the answer is $2\pi$ times the constant term of $e^ze^{1/z}$.
</details>
<details class="sol"><summary>Solution</summary>
<ol>
<li><em>Expand.</em> $e^{2\cos\theta}=\sum_{n\ge0}\frac{(2\cos\theta)^n}{n!}$, and the $n$-th term is at most $\frac{2^n}{n!}$ in absolute value, with $\sum\frac{2^n}{n!}=e^2\lt\infty$. So the series converges uniformly on $[0,2\pi]$ and may be integrated term by term ([A.17](apx:A17), [A.21](apx:A21)).</li>
<li><em>One term.</em> By the binomial theorem,
\[ \int_0^{2\pi}(2\cos\theta)^n\,d\theta=\int_0^{2\pi}\big(e^{i\theta}+e^{-i\theta}\big)^nd\theta=\sum_{j=0}^n\binom nj\int_0^{2\pi}e^{i(2j-n)\theta}\,d\theta. \]
The integral of $e^{im\theta}$ over $[0,2\pi]$ is $2\pi$ for $m=0$ and $0$ otherwise. So only $2j=n$ contributes: the term is $2\pi\binom{2k}k$ if $n=2k$ is even, and $0$ if $n$ is odd.</li>
<li><em>Sum.</em>
\[ \int_0^{2\pi}e^{2\cos\theta}\,d\theta=\sum_{k\ge0}\frac{2\pi}{(2k)!}\binom{2k}k=2\pi\sum_{k\ge0}\frac{(2k)!}{(2k)!\,(k!)^2}=2\pi\sum_{k\ge0}\frac1{(k!)^2}. \]</li>
</ol>
<p><b>The contour view.</b> With $z=e^{i\theta}$, $d\theta=\frac{dz}{iz}$ and $2\cos\theta=z+\frac1z$, so the integral is $\frac1i\oint_{|z|=1}\frac{e^ze^{1/z}}z\,dz=2\pi\operatorname{Res}_0\frac{e^ze^{1/z}}z$. The singularity at $0$ is essential, so the residue comes from the Laurent series ([E.5](apx:E5)): the coefficient of $z^{-1}$ in $\frac1z\sum_j\frac{z^j}{j!}\sum_l\frac{z^{-l}}{l!}$ is $\sum_{j=l}\frac1{j!\,l!}=\sum_k\frac1{(k!)^2}$. The term-by-term computation above is the same calculation without Laurent series.</p>
</details>
