---
label: ex:pf7-residue-at-infinity-and-indentation
source: Practice final 7, Problem 1
title: the residue at $\infty$, and an indented contour
placement: h16
order: 57
---
<p>Circles are oriented counterclockwise.</p>
<p><b>(a)</b> Let $f$ be holomorphic on $\mathbb C$ except for poles at finitely many points $z_1,\dots,z_m$, and suppose that $L=\lim_{|z|\to\infty}zf(z)$ exists in $\mathbb C$. Show that $\sum_{j}\operatorname{Res}_{z=z_j}f=L$.</p>
<p><b>(b)</b> Compute (i) $\displaystyle\oint_{|z|=2}\frac{dz}{(z^{10}+2)(z-3)}$ and (ii) $\displaystyle\oint_{|z|=2}\frac{z^k}{z^n-1}\,dz$ for all integers $n\ge1$, $k\ge0$.</p>
<p><b>(c)</b> Show that $\displaystyle\int_0^\infty\frac{\sin x}{x(x^2+4)}\,dx=\frac\pi8\bigl(1-e^{-2}\bigr)$.</p>
<details class="sol"><summary>Hint</summary>
(a) On $|z|=R$ with $R\gt\max_j|z_j|$ write $f=\frac Lz+\bigl(f-\frac Lz\bigr)$. (b)(ii) For $k\ge n$, $z^k=z^{k-n}(z^n-1)+z^{k-n}$. (c) Integrate $e^{iz}/(z(z^2+4))$ over the boundary of $\{\varepsilon\le|z|\le R,\ \operatorname{Im}z\ge0\}$. You may use: if $g$ has a simple pole at $0$ with residue $c$, and $\gamma_\varepsilon$ is the upper half of $|z|=\varepsilon$ traversed clockwise, then $\int_{\gamma_\varepsilon}g\,dz\to-\pi i\,c$ as $\varepsilon\to0$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> A big circle around many poles, and an integrand that decays at $\infty$: the sum of <em>all</em> residues is read off at $\infty$, so only the poles outside the circle need computing. In (c) the pole $0$ lies on the real axis: indent around it.</p>
<p><b>(a)</b> For $R\gt\max_j|z_j|$, @thm:residue-theorem gives $\oint_{|z|=R}f=2\pi iS$ with $S=\sum_j\operatorname{Res}_{z_j}f$, the same for all such $R$. With $\eta(R)=\max_{|z|=R}|zf(z)-L|\to0$, we have $|f-\frac Lz|\le\eta(R)/R$ on $|z|=R$, so by the [ML-estimate](apx:A25)
\[ |2\pi iS-2\pi iL|=\Bigl|\oint_{|z|=R}\Bigl(f-\frac Lz\Bigr)dz\Bigr|\le2\pi\eta(R)\to0. \]
Hence $S=L$. ($-L$ is the residue at $\infty$: all residues on the Riemann sphere add to $0$.)</p>
<p><b>(b)(i)</b> $zf(z)\to0$, so by (a) the residues at the ten roots of $z^{10}=-2$ (modulus $2^{1/10}\lt2$) add up to $-\operatorname{Res}_{z=3}f=-\frac1{3^{10}+2}$ (@prop:simple-poles-of-a-quotient). By @thm:residue-theorem on $|z|\le2$, where $3$ is outside,
\[ \oint_{|z|=2}\frac{dz}{(z^{10}+2)(z-3)}=-\frac{2\pi i}{59051}. \]</p>
<p><b>(b)(ii)</b> All poles are $n$-th roots of unity, inside $|z|=2$. For $0\le k\le n-1$, $\frac{z\cdot z^k}{z^n-1}=\frac{z^{k+1-n}}{1-z^{-n}}$ tends to $0$ if $k\le n-2$ and to $1$ if $k=n-1$, so by (a) the integral is $0$, resp. $2\pi i$. For $k\ge n$, $\frac{z^k}{z^n-1}=z^{k-n}+\frac{z^{k-n}}{z^n-1}$ and $\oint z^{k-n}dz=0$ by @thm:cauchys-theorem, so the integral for $k$ equals the one for $k-n$. Hence
\[ \oint_{|z|=2}\frac{z^k}{z^n-1}\,dz=2\pi i\ \text{ if }k\equiv n-1\ (\mathrm{mod}\ n),\qquad 0\ \text{ otherwise.} \]</p>
<p><b>(c)</b> Let $f(z)=\frac{e^{iz}}{z(z^2+4)}$. The boundary of the half-annulus is $[-R,-\varepsilon]$, $\gamma_\varepsilon$, $[\varepsilon,R]$ and the arc $C_R$; inside lies only the pole $2i$, with residue $\frac{e^{-2}}{3(2i)^2+4}=-\frac{e^{-2}}8$ (@prop:simple-poles-of-a-quotient). By @prop:other-contours,
\[ 2i\int_\varepsilon^R\frac{\sin x}{x(x^2+4)}dx+\int_{\gamma_\varepsilon}f+\int_{C_R}f=-\frac{\pi i}4e^{-2}, \]
where the two segments were combined with $x\mapsto-x$ ($x(x^2+4)$ is odd). On $C_R$, $|e^{iz}|\le1$ and $|z(z^2+4)|\ge R(R^2-4)$, so $|\int_{C_R}f|\le\frac{\pi}{R^2-4}\to0$ ([ML](apx:A25)). $\operatorname{Res}_0f=\frac14$, so $\int_{\gamma_\varepsilon}f\to-\frac{\pi i}4$ by the hint. The real integral converges absolutely (the integrand is at most $\frac1{x^2+4}$). Letting $\varepsilon\to0$, $R\to\infty$: $2iI-\frac{\pi i}4=-\frac{\pi i}4e^{-2}$, so $I=\frac\pi8(1-e^{-2})$.</p>
<p><b>Common mistakes.</b> In (b)(i), forgetting the minus sign (inside $=-$ outside), or counting $3$ as inside. Applying (a) when $k\ge n$, where $zf(z)\to\infty$. Giving the small semicircle a full residue, or the wrong sign: it is half a circle, clockwise. Taking imaginary parts of $\int_{\mathbb R}e^{ix}/(x(x^2+4))$ before combining the segments ($\cos x/(x(x^2+4))$ is not integrable at $0$).</p>
<p><b>Same skill.</b> @ex:pf1-cosine-over-one-plus-x-squared and @ex:pf3-fourier-integral-double-pole (half-disk with $|e^{iz}|\le1$); @ex:pf5-keyhole-power-double-pole (another contour that avoids a bad point); Qual 2025-01 P1, 2019-09 P5.</p>
</details>
