---
label: ex:pf4-fresnel-integrals
source: Practice final 4, Problem 1
title: the Fresnel integrals
placement: h16
order: 51
---
Show that
\[ \int_0^{\infty}\cos(x^2)\,dx=\int_0^{\infty}\sin(x^2)\,dx=\frac{\sqrt{2\pi}}{4}. \]
You may use $\int_0^\infty e^{-t^2}dt=\sqrt\pi/2$.
<details class="sol"><summary>Hint</summary>
Integrate $e^{iz^2}$ over the boundary of the sector $\{|z|\lt R,\ 0\lt\arg z\lt\pi/4\}$. On the arc, use $\sin\varphi\ge2\varphi/\pi$ for $0\le\varphi\le\pi/2$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> $e^{iz^2}$ is entire, so the closed integral is $0$; the information must come from a second edge where the integrand is known. On the ray $z=te^{i\pi/4}$, $iz^2=-t^2$: a Gaussian. That is why the angle is $\pi/4$.</p>
<p><b>Solution.</b> Let $f(z)=e^{iz^2}$. The sector boundary is $[0,R]$, the arc $C_R=\{Re^{i\theta}:0\le\theta\le\pi/4\}$, and the segment $I_2$ from $Re^{i\pi/4}$ back to $0$. By @thm:cauchys-theorem on the sector (@prop:other-contours),
\[ \int_0^Re^{ix^2}dx+\int_{C_R}f+\int_{I_2}f=0. \]
<em>Slanted edge.</em> With $z=te^{i\pi/4}$, $dz=e^{i\pi/4}dt$ and $iz^2=i\cdot it^2=-t^2$, so $\int_{I_2}f=-e^{i\pi/4}\int_0^Re^{-t^2}dt\to-e^{i\pi/4}\sqrt\pi/2$.<br>
<em>Arc.</em> $|e^{iz^2}|=e^{-R^2\sin2\theta}$ on $z=Re^{i\theta}$. For $0\le\theta\le\pi/4$, $\sin2\theta\ge4\theta/\pi$, so
\[ \Bigl|\int_{C_R}f\Bigr|\le\int_0^{\pi/4}e^{-R^2\sin2\theta}R\,d\theta\le R\int_0^\infty e^{-4R^2\theta/\pi}d\theta=\frac{\pi}{4R}\to0. \]
<em>Conclusion.</em> $\int_0^Re^{ix^2}dx=-\int_{C_R}f-\int_{I_2}f$ converges as $R\to\infty$, so the improper integral exists and
\[ \int_0^\infty e^{ix^2}dx=e^{i\pi/4}\frac{\sqrt\pi}2=\frac{\sqrt{2\pi}}4+i\,\frac{\sqrt{2\pi}}4. \]
Take real and imaginary parts.</p>
<p><b>Why.</b> The plain [ML-estimate](apx:A25) fails: $|f|\le1$ on the arc, but the arc has length $\pi R/4\to\infty$. You need that $|f|$ is exponentially small on most of the arc; $\sin\varphi\ge2\varphi/\pi$ (the chord lies below the concave graph of $\sin$) makes this precise. The contour argument also proves that $\int_0^\infty e^{ix^2}dx$ converges, which is not absolute.</p>
<p><b>Common mistakes.</b> "Length times maximum" on the arc. Forgetting the factor $e^{i\pi/4}$ from $dz$, or the minus sign (the edge runs inward).</p>
<p><b>Same skill.</b> @ex:integral-of-one-plus-x-to-the-n; Practice final 2, Problem 1 (a rectangle, where a shifted edge is a multiple of the first).</p>
</details>
