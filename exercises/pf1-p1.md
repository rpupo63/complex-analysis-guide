---
label: ex:pf1-cosine-over-one-plus-x-squared
source: Practice final 1, Problem 1
title: $\int\cos x/(1+x^2)$
placement: h16
order: 40
---
Show that
\[ \int_{-\infty}^{\infty}\frac{\cos x}{1+x^2}\,dx=\frac{\pi}{e}. \]
<details class="sol"><summary>Hint</summary>
(Official hint.) Integrate $e^{iz}/(1+z^2)$ over the boundary of the half-disk $\{|z|\lt R,\ \operatorname{Im}z\gt0\}$, counterclockwise, and let $R\to\infty$. Note that $|e^{iz}|\le1$ when $\operatorname{Im}z\ge0$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> A cosine over a polynomial of degree $2$ more: close $[-R,R]$ with a semicircle in the upper half-plane. Use $e^{iz}$, which is bounded there; $\cos z$ is not.</p>
<p><b>Solution.</b> Let $f(z)=\frac{e^{iz}}{(z-i)(z+i)}$. For $R\gt1$ only the simple pole $z=i$ lies inside, with $\operatorname{Res}_{z=i}f=\frac{e^{i\cdot i}}{2i}=\frac{1}{2ie}$ (@prop:simple-poles-of-a-quotient). By @thm:residue-theorem in its half-disk form @prop:other-contours,
\[ \int_{-R}^Rf(x)\,dx+\int_{C_R}f=2\pi i\cdot\frac1{2ie}=\frac\pi e, \]
where $C_R$ is the arc. On $C_R$, $|e^{iz}|=e^{-\operatorname{Im}z}\le1$ and $|1+z^2|\ge R^2-1$, so by the [ML-estimate](apx:A25) $\bigl|\int_{C_R}f\bigr|\le\frac{\pi R}{R^2-1}\to0$. Since $|f(x)|\le\frac1{1+x^2}$, the real integral converges absolutely, and $\int_{-\infty}^\infty\frac{e^{ix}}{1+x^2}dx=\frac\pi e$. Take real parts.</p>
<p><b>Common mistakes.</b> Using $\cos z$ on the arc. Writing $|1+z^2|\ge R^2$. Forgetting to say why $|e^{iz}|\le1$ on the arc.</p>
<p><b>Same skill.</b> @ex:pf3-fourier-integral-double-pole (a double pole); @ex:integral-of-one-plus-x-to-the-n.</p>
</details>
