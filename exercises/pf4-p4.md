---
label: ex:pf4-a-dirichlet-problem-by-conformal-map
source: Practice final 4, Problem 4
title: a Dirichlet problem by conformal map
placement: n3
order: 50
---
Let $\mathbb H$ be the upper half-plane and $\operatorname{Arg}z\in(0,\pi)$ for $z\in\mathbb H$. (a) Show that $u(z)=1-\frac1\pi\operatorname{Arg}z$ is harmonic on $\mathbb H$, and find $\lim u(z)$ as $z\to x$, for real $x\ne0$. (b) Let $G(w)=i\frac{1-w}{1+w}$. Show that $G$ maps $D(0,1)$ bijectively onto $\mathbb H$, and that $G(e^{i\theta})=\tan(\theta/2)$ for $\theta\in(0,2\pi)$, $\theta\ne\pi$. (c) Find a harmonic $U$ on $D(0,1)$ with $U(w)\to1$ as $w\to e^{i\theta}$, $0\lt\theta\lt\pi$, and $U(w)\to0$ as $w\to e^{i\theta}$, $\pi\lt\theta\lt2\pi$. Compute $U(0)$ and $U(i/2)$.
<details class="sol"><summary>Hint</summary>
(a) $\operatorname{Arg}=\operatorname{Im}\operatorname{Log}$. (b) Compute $\operatorname{Re}\frac{1-w}{1+w}$. (c) $U=u\circ G$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> Piecewise constant boundary data on a disk: solve on the half-plane, where the angle $\operatorname{Arg}$ is harmonic and constant on each half of the boundary, then transport with a conformal map (@thm:harmonic-composed-with-holomorphic). Always check where the map sends the boundary, not just the interior.</p>
<p><b>(a)</b> On $\mathbb H$ the [principal logarithm](apx:C8) $\operatorname{Log}z=\ln|z|+i\operatorname{Arg}z$ is holomorphic, so $\operatorname{Arg}=\operatorname{Im}\operatorname{Log}$ is harmonic (@prop:if-satisfy-the-cauchy-riemann), and so is $u$. Extended to $\{\operatorname{Im}z\ge0\}\setminus\{0\}$, $\operatorname{Arg}$ is continuous, $0$ on $(0,\infty)$ and $\pi$ on $(-\infty,0)$. So $u(z)\to1$ as $z\to x\gt0$ and $u(z)\to0$ as $z\to x\lt0$.</p>
<p><b>(b)</b> $\frac{1-w}{1+w}=\frac{1-|w|^2+(\bar w-w)}{|1+w|^2}$ and $\bar w-w$ is imaginary, so $\operatorname{Im}G(w)=\operatorname{Re}\frac{1-w}{1+w}=\frac{1-|w|^2}{|1+w|^2}\gt0$ on $D(0,1)$. Solving $z=G(w)$ gives $w=\frac{i-z}{i+z}$, and for $z\in\mathbb H$, $|i-z|\lt|i+z|$, so $w\in D(0,1)$: this is a two-sided inverse, and $G$ is a bijection. On the circle,
\[ \frac{1-e^{i\theta}}{1+e^{i\theta}}=\frac{e^{-i\theta/2}-e^{i\theta/2}}{e^{-i\theta/2}+e^{i\theta/2}}=-i\tan\frac\theta2,\qquad G(e^{i\theta})=\tan\frac\theta2, \]
positive for $\theta\in(0,\pi)$ and negative for $\theta\in(\pi,2\pi)$.</p>
<p><b>(c)</b> $U(w)=u(G(w))=1-\frac1\pi\operatorname{Arg}\bigl(i\frac{1-w}{1+w}\bigr)$ is harmonic by @thm:harmonic-composed-with-holomorphic. $G$ is continuous at $e^{i\theta}\ne-1$, so as $w\to e^{i\theta}$, $G(w)\to\tan(\theta/2)$ from inside $\mathbb H$, and (a) gives the limits $1$ (upper arc) and $0$ (lower arc). Values: $G(0)=i$, so $U(0)=\frac12$. $G(i/2)=i\cdot\frac45\bigl(\frac34-i\bigr)=\frac45+\frac35i$, so $U(i/2)=1-\frac1\pi\arctan\frac34\approx0.795$.</p>
<p><b>Checks.</b> $U(0)=\frac12$ is the average of the boundary data, as @thm:mean-value-property predicts. $U(i/2)$ is close to $1$ because $i/2$ is near the upper arc.</p>
<p><b>Common mistakes.</b> Using the Cayley map in the wrong direction. Choosing $i\frac{1+w}{1-w}$: it also maps the disk onto $\mathbb H$, but sends the upper arc to the negative axis, which gives $1-U$. Calling $\operatorname{Arg}$ harmonic without naming $\operatorname{Log}$.</p>
<p><b>Same skill.</b> Practice midterms 1–3, Problem 4(a); Homework 4, Problem 11; @cor:transporting-harmonic-functions.</p>
</details>
