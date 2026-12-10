---
label: ex:pf6-series-by-residues-cot
source: Practice final 6, Problem 1
title: summing $\sum 1/(n^2+a^2)$ with $\pi\cot\pi z$
placement: f9
order: 56
---
Fix $a\gt0$ and let $f(z)=\dfrac{\pi\cot(\pi z)}{z^2+a^2}$. For an integer $N\gt a$ let $\Gamma_N$ be the boundary of the square with vertices $\pm(N+\frac12)\pm i(N+\frac12)$, counterclockwise.
<p>(a) Find the poles of $f$, show that they are simple, and show that $\operatorname{Res}_{z=n}f=\frac1{n^2+a^2}$ for $n\in\mathbb Z$ and $\operatorname{Res}_{z=\pm ia}f=-\frac{\pi\coth(\pi a)}{2a}$.</p>
<p>(b) Show that $\displaystyle\sum_{n=-\infty}^{\infty}\frac1{n^2+a^2}=\frac{\pi}{a}\coth(\pi a)$.</p>
<p>(c) Deduce $\displaystyle\sum_{n=1}^{\infty}\frac1{n^2+a^2}=\frac{\pi a\coth(\pi a)-1}{2a^2}$, compute $\sum_{n\ge1}\frac1{n^2+1}$, and let $a\to0^+$ to get $\sum_{n\ge1}\frac1{n^2}=\frac{\pi^2}6$.</p>
<details class="sol"><summary>Hint</summary>
You may use the residue theorem for the square $\Gamma_N$, and that $|\cot(\pi z)|\le2$ on $\Gamma_N$ for every $N\ge0$. Idea: on the vertical sides $z=\pm(N+\frac12)+iy$, $\cot(\pi z)=-i\tanh(\pi y)$; on the horizontal sides write $\cot(\pi z)=i\frac{e^{i\pi z}+e^{-i\pi z}}{e^{i\pi z}-e^{-i\pi z}}$ and use $|e^{\pm i\pi z}|=e^{\mp\pi y}$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> A sum $\sum_{n\in\mathbb Z}g(n)$ with $g$ rational and $g(n)=O(1/n^2)$. Multiply $g$ by $\pi\cot(\pi z)$, which has a simple pole of residue $1$ at each integer. The squares through $\pm(N+\frac12)$ keep $\cot(\pi z)$ bounded.</p>
<p><b>(a)</b> $\sin(\pi z)=0$ iff $e^{2\pi iz}=1$ iff $z\in\mathbb Z$, and $z^2+a^2=0$ iff $z=\pm ia$, not an integer. At $n\in\mathbb Z$ the derivative of $\sin(\pi z)$ is $\pi(-1)^n\ne0$, so the zero is simple (@def:order-of-a-zero) and $\sin(\pi z)=(z-n)h(z)$ with $h(n)=\pi(-1)^n$ (@thm:power-series). Then $f=g/(z-n)$ with $g=\pi\cos(\pi z)/\bigl(h(z)(z^2+a^2)\bigr)$ and $g(n)=\frac1{n^2+a^2}\ne0$: a simple pole with that residue (@def:pole-of-order-m, @def:residue). At $\pm ia$, $A=\pi\cot(\pi z)$ is holomorphic since $\sin(\pm i\pi a)=\pm i\sinh(\pi a)\ne0$, and $A(\pm ia)=\mp i\pi\coth(\pi a)$ (use $\cos iy=\cosh y$, $\sin iy=i\sinh y$). With $B=z^2+a^2$, $B'(\pm ia)=\pm2ia$, so by @prop:simple-poles-of-a-quotient both residues equal $\frac{\mp i\pi\coth(\pi a)}{\pm2ia}=-\frac{\pi\coth(\pi a)}{2a}$.</p>
<p><b>(b)</b> Put $L=N+\frac12$. Inside $\Gamma_N$ lie $n=-N,\dots,N$ and $\pm ia$ ($a\lt N$); no pole lies on $\Gamma_N$. By @thm:residue-theorem (for the square, as the hint allows) and (a),
\[ \oint_{\Gamma_N}f=2\pi i\Bigl(\sum_{|n|\le N}\frac1{n^2+a^2}-\frac{\pi\coth(\pi a)}a\Bigr). \]
<em>Bound.</em> On vertical sides $|\cot(\pi z)|=|\tanh(\pi y)|\le1$. On horizontal sides $|y|=L\ge\frac12$ and the triangle inequality gives $|\cot(\pi z)|\le\coth(\pi|y|)\le\coth\frac\pi2=\frac{e^\pi+1}{e^\pi-1}\lt2$. On $\Gamma_N$, $|z|\ge L$, so $|z^2+a^2|\ge L^2-a^2\gt0$. The length is $8L$, so by the [ML-estimate](apx:A25) $\bigl|\oint_{\Gamma_N}f\bigr|\le\frac{16\pi L}{L^2-a^2}\to0$. The series converges absolutely ($\frac1{n^2+a^2}\le\frac1{n^2}$, [comparison](apx:A21)), so the symmetric partial sums tend to its sum, and
\[ \sum_{n\in\mathbb Z}\frac1{n^2+a^2}=\frac\pi a\coth(\pi a). \]</p>
<p><b>(c)</b> The terms for $\pm n$ agree and the $n=0$ term is $\frac1{a^2}$, so $\frac1{a^2}+2\sum_{n\ge1}\frac1{n^2+a^2}=\frac{\pi\coth(\pi a)}a$, which gives the formula. At $a=1$: $\sum_{n\ge1}\frac1{n^2+1}=\frac{\pi\coth\pi-1}2\approx1.0767$. As $a\to0^+$: the left side tends to $\sum\frac1{n^2}$, because the difference is $\sum\frac{a^2}{n^2(n^2+a^2)}\le a^2\sum\frac1{n^4}$. On the right put $x=\pi a$; from the power series $\cosh x=1+\frac{x^2}2+O(x^4)$, $\frac{\sinh x}x=1+\frac{x^2}6+O(x^4)$, so $\frac{x\coth x-1}{x^2}=\frac{\cosh x-\sinh x/x}{x^2\,\sinh x/x}\to\frac13$ and $\frac{\pi a\coth(\pi a)-1}{2a^2}=\frac{\pi^2}2\cdot\frac{x\coth x-1}{x^2}\to\frac{\pi^2}6$. This recovers the [Basel sum](apx:E18), which the course gets from @thm:euler (Lecture 10).</p>
<p><b>Common mistakes.</b> Writing $\cot(i\pi a)=\coth(\pi a)$ (it is $-i\coth(\pi a)$; the sum must come out real and positive). Using circles $|z|=R$, on which $\cot(\pi z)$ is unbounded when $R$ is near an integer. Not checking that the zero of $\sin(\pi z)$ at $n$ is simple. Forgetting the $n=0$ term in (c), or passing $a\to0$ termwise without a bound.</p>
<p><b>Same skill.</b> Qualifying exam 2021-09, Problem 3 ($\pi\cot(\pi z)/z^2$); Qualifying exam 2012-01, Problem 1 ($\sum(-1)^k/k^2$, with $\pi/\sin(\pi z)$); @ex:pf3-fourier-integral-double-pole.</p>
</details>
