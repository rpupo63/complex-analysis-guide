---
label: ex:integral-of-e-to-the-2-cos
source: Homework 4, Problem 1
title: integral of $e^{2\cos\theta}$
placement: f6
order: 2
---
Show that
\[ \int_0^{2\pi}e^{2\cos\theta}\,d\theta=2\pi\sum_{k=0}^\infty\frac1{(k!)^2}. \]
<details class="sol"><summary>Hint</summary>
Write $2\cos\theta=e^{i\theta}+e^{-i\theta}$, so $e^{2\cos\theta}=e^{e^{i\theta}}\,e^{e^{-i\theta}}$. Expand only the second factor, $e^{e^{-i\theta}}=\sum_k\frac{e^{-ik\theta}}{k!}$. With $z=e^{i\theta}$, each resulting integral $\int_0^{2\pi}e^{e^{i\theta}}e^{-ik\theta}\,d\theta$ is a contour integral that @thm:cauchys-formula-for-derivatives evaluates as a derivative of $e^z$ at $0$.
</details>
<details class="sol"><summary>Solution</summary>
<ol>
<li><em>Split the exponent.</em> Since $2\cos\theta=e^{i\theta}+e^{-i\theta}$ and $e^{a+b}=e^ae^b$,
\[ e^{2\cos\theta}=e^{e^{i\theta}}\,e^{e^{-i\theta}}=\sum_{k\ge0}\frac{e^{e^{i\theta}}\,e^{-ik\theta}}{k!}, \]
using the power series $e^w=\sum_kw^k/k!$ at $w=e^{-i\theta}$ ([A.19](apx:A19)).</li>
<li><em>Integrate term by term.</em> $|e^{e^{i\theta}}|=e^{\cos\theta}\le e$, so the $k$-th term is at most $\frac{e}{k!}$ in absolute value, and $\sum_k\frac e{k!}=e^2\lt\infty$. By the Weierstrass M-test the series converges uniformly on $[0,2\pi]$ and may be integrated term by term ([A.21](apx:A21)(b)):
\[ \int_0^{2\pi}e^{2\cos\theta}\,d\theta=\sum_{k\ge0}\frac1{k!}\int_0^{2\pi}e^{e^{i\theta}}e^{-ik\theta}\,d\theta. \]</li>
<li><em>Each term is a derivative of $e^z$ at $0$.</em> Parametrize $|z|=1$ by $z=e^{i\theta}$, $dz=iz\,d\theta$. Then $e^{-ik\theta}\,d\theta=z^{-k}\frac{dz}{iz}$, so
\[ \int_0^{2\pi}e^{e^{i\theta}}e^{-ik\theta}\,d\theta=\frac1i\oint_{|z|=1}\frac{e^z}{z^{k+1}}\,dz=\frac{2\pi}{k!}\cdot\frac{k!}{2\pi i}\oint_{|z|=1}\frac{e^z}{(z-0)^{k+1}}\,dz=\frac{2\pi}{k!}\,f^{(k)}(0),\qquad f(z)=e^z, \]
by @thm:cauchys-formula-for-derivatives with $z_0=w=0$ and $r=1$ ($e^z$ is entire). Since $f'=f$ (differentiate the series term by term, [A.19](apx:A19)(c)), $f^{(k)}(0)=e^0=1$, and the term equals $\frac{2\pi}{k!}$. Equivalently, it is $2\pi a_k$ for the coefficient $a_k=\frac1{k!}$ of $e^z$ in @thm:power-series.</li>
<li><em>Sum.</em>
\[ \int_0^{2\pi}e^{2\cos\theta}\,d\theta=\sum_{k\ge0}\frac1{k!}\cdot\frac{2\pi}{k!}=2\pi\sum_{k\ge0}\frac1{(k!)^2}. \]</li>
</ol>
<p><b>Remark.</b> Since $e^{e^{-i\theta}}=\overline{e^{e^{i\theta}}}$, the integrand is $|e^{z}|^2$ on $|z|=1$, and the computation says $\frac1{2\pi}\int_0^{2\pi}|f(e^{i\theta})|^2\,d\theta=\sum_k|a_k|^2$ for $f=e^z$. The same argument proves this for any $f$ holomorphic near $|z|\le1$. An elementary route also works: expand $e^{2\cos\theta}=\sum_n\frac{(e^{i\theta}+e^{-i\theta})^n}{n!}$ by the binomial theorem, and keep only the terms $e^{i0\theta}$, because $\int_0^{2\pi}e^{il\theta}\,d\theta=0$ for every integer $l\ne0$ (as in @prop:1-z-2-has-zero-charge). The term $n=2k$ then gives $\frac{2\pi}{(2k)!}\binom{2k}k=\frac{2\pi}{(k!)^2}$.</p>
</details>
