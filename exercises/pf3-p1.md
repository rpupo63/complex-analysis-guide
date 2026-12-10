---
label: ex:pf3-fourier-integral-double-pole
source: Practice final 3, Problem 1
title: a Fourier integral with a double pole
placement: h16
order: 50
---
Show that
\[ \int_{-\infty}^{\infty}\frac{\cos 2x}{(1+x^2)^2}\,dx=\frac{3\pi}{2e^2}. \]
<details class="sol"><summary>Hint</summary>
Integrate $e^{2iz}/(1+z^2)^2$ over the boundary of the half-disk $\{|z|\lt R,\ \operatorname{Im}z\gt0\}$ and let $R\to\infty$. The pole inside is a double pole. Note $|e^{2iz}|\le1$ when $\operatorname{Im}z\ge0$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> A trigonometric function over a polynomial whose degree is at least $2$ more: close the segment $[-R,R]$ with a large semicircle and use the residue theorem. Replace $\cos 2x$ by $e^{2iz}$, which is small in the upper half-plane; $\cos 2z$ is not.</p>
<p><b>Solution.</b> Let $f(z)=e^{2iz}/\bigl((z-i)^2(z+i)^2\bigr)$, with poles of order $2$ at $\pm i$ (@def:pole-of-order-m). For $R\gt1$ let $\Gamma_R$ be $[-R,R]$ followed by the arc $C_R=\{Re^{it}:0\le t\le\pi\}$. Only $i$ lies inside, so by @thm:residue-theorem in its half-disk form @prop:other-contours,
\[ \int_{-R}^{R}f(x)\,dx+\int_{C_R}f=2\pi i\operatorname{Res}_{z=i}f. \]
<em>Residue.</em> At a pole of order $2$, $\operatorname{Res}_{z=i}f=\frac{d}{dz}\bigl[(z-i)^2f(z)\bigr]_{z=i}$ (@def:residue with $m=2$), and
\[ \frac{d}{dz}\Bigl[\frac{e^{2iz}}{(z+i)^2}\Bigr]=e^{2iz}\Bigl(\frac{2i}{(z+i)^2}-\frac{2}{(z+i)^3}\Bigr). \]
At $z=i$, with $(2i)^2=-4$ and $(2i)^3=-8i$:
\[ \operatorname{Res}_{z=i}f=e^{-2}\Bigl(-\frac i2+\frac1{4i}\Bigr)=-\frac{3i}{4e^2},\qquad 2\pi i\operatorname{Res}_{z=i}f=\frac{3\pi}{2e^2}. \]
<em>Arc.</em> On $C_R$, $|e^{2iz}|=e^{-2\operatorname{Im}z}\le1$ and $|1+z^2|\ge R^2-1$. By the [ML-estimate](apx:A25), $\bigl|\int_{C_R}f\bigr|\le\pi R/(R^2-1)^2\to0$.</p>
<p><em>Conclusion.</em> $|f(x)|\le(1+x^2)^{-2}$, so the real integral converges absolutely, and letting $R\to\infty$ gives $\int_{-\infty}^\infty e^{2ix}(1+x^2)^{-2}\,dx=\frac{3\pi}{2e^2}$. Take real parts. (The imaginary part, $\int\sin 2x\,(1+x^2)^{-2}dx$, is $0$ because the integrand is odd: a check that the answer had to come out real.)</p>
<p><b>Common mistakes.</b> Using $\cos 2z$ (it grows like $\frac12e^{2|\operatorname{Im}z|}$, so the arc does not vanish). Treating $i$ as a simple pole. Writing $|1+z^2|\ge R^2$, which is false; the reverse triangle inequality gives $R^2-1$.</p>
<p><b>Same skill.</b> @ex:integral-of-one-plus-x-to-the-n; Practice final 1, Problem 1 (simple pole). For a pole of order $m$: $\operatorname{Res}_{a}f=\frac1{(m-1)!}\lim_{z\to a}\frac{d^{m-1}}{dz^{m-1}}\bigl[(z-a)^mf(z)\bigr]$.</p>
</details>
