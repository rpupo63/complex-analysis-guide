---
label: ex:pf2-a-rectangle-contour
source: Practice final 2, Problem 1
title: a rectangle contour for $\int e^{ax}/(1+e^x)$
placement: h16
order: 41
---
Let $0\lt a\lt1$. Show that
\[ \int_{-\infty}^{\infty}\frac{e^{ax}}{1+e^x}\,dx=\frac{\pi}{\sin(\pi a)}. \]
<details class="sol"><summary>Hint</summary>
(Official hint.) Integrate $e^{az}/(1+e^z)$ over the boundary of the rectangle with vertices $-R,R,R+2\pi i,-R+2\pi i$, counterclockwise, and let $R\to\infty$. The integral over the top side is a constant multiple of the integral over the bottom side.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> The integrand involves $e^x$, which has period $2\pi i$. Shifting by $2\pi i$ multiplies $e^{az}/(1+e^z)$ by the constant $e^{2\pi ia}$, so the top side of a rectangle of height $2\pi$ gives back the original integral.</p>
<figure>{{fig:pf2-rect}}<figcaption>The rectangle, traversed counterclockwise. Only the pole $\pi i$ is inside. The dashed arrow is the key fact: $e^{z}$ has period $2\pi i$, so the denominator $1+e^{z}$ is the same at $x$ and at $x+2\pi i$, and only the numerator changes, by the constant factor $e^{2\pi ia}$. So the top side is $-e^{2\pi ia}$ times the bottom side (minus, because it runs right to left), and the vertical sides tend to $0$.</figcaption></figure>
<p><b>Solution.</b> Let $f(z)=\frac{e^{az}}{1+e^z}$ and $I=\int_{-\infty}^\infty f(x)\,dx$. It converges: the integrand is at most $e^{ax}$ as $x\to-\infty$ and at most $e^{(a-1)x}$ as $x\to\infty$. The poles are where $e^z=-1$, at $z=(2k+1)\pi i$; only $z=\pi i$ lies in the rectangle. It is simple, with
\[ \operatorname{Res}_{z=\pi i}f=\frac{e^{a\pi i}}{(e^z)'|_{z=\pi i}}=\frac{e^{\pi ia}}{e^{\pi i}}=-e^{\pi ia}. \]
<em>Top side.</em> $f(x+2\pi i)=e^{2\pi ia}f(x)$, and the top is traversed from right to left, so it contributes $-e^{2\pi ia}\int_{-R}^Rf(x)\,dx$.<br>
<em>Vertical sides.</em> At $z=R+iy$: $|e^{az}|=e^{aR}$ and $|1+e^z|\ge e^R-1$, so $|f|\le\frac{e^{aR}}{e^R-1}\to0$ (as $a\lt1$). At $z=-R+iy$: $|e^{az}|=e^{-aR}$ and $|1+e^z|\ge1-e^{-R}$, so $|f|\le\frac{e^{-aR}}{1-e^{-R}}\to0$ (as $a\gt0$). Each side has length $2\pi$, so both integrals tend to $0$ by the [ML-estimate](apx:A25).<br>
<em>Conclusion.</em> By @thm:residue-theorem on the rectangle (@prop:other-contours), letting $R\to\infty$,
\[ (1-e^{2\pi ia})I=-2\pi ie^{\pi ia},\qquad I=\frac{-2\pi i}{e^{-\pi ia}-e^{\pi ia}}=\frac{-2\pi i}{-2i\sin\pi a}=\frac{\pi}{\sin\pi a}. \]</p>
<p><b>Common mistakes.</b> Forgetting the minus sign for the top side. Bounding the vertical sides without using both $a\lt1$ (right side) and $a\gt0$ (left side). Picking up the pole at $3\pi i$, which is outside.</p>
<p><b>Same skill.</b> @ex:pf4-fresnel-integrals (a second edge that is known); @sec:h3 (shifting the line for the Gaussian).</p>
</details>
