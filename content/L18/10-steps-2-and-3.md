---
id: z10
slide: Slide 12
title: "Proof of Bloch's theorem, steps 2 and 3"
---

::: proof {title="Proof of Bloch's theorem."}
Let $D(z_0,\rho)$ be the disk of @lem:bloch-good-disk, and $a:=|f'(z_0)|$, so $|f'|\le2a$ on $D(z_0,\rho)$ and $a\rho\ge\frac12$.
<ol>
<li><em>A bound for $f''$.</em> Let $|z-z_0|\le\frac\rho2$ and $0\lt r\lt\frac\rho2$. The circle $|\zeta-z|=r$ lies in $D(z_0,\rho)$. By Cauchy's formula for the derivative of $f'$ (@thm:cauchys-formula-for-derivatives with $n=1$, applied to $f'$, which is holomorphic by @cor:holomorphic-functions-are-smooth) and the [ML estimate](apx:A25),
\[ |f''(z)|=\Big|\frac1{2\pi i}\oint_{|\zeta-z|=r}\frac{f'(\zeta)}{(\zeta-z)^2}\,d\zeta\Big|\le\frac1{2\pi}\cdot\frac{2a}{r^2}\cdot2\pi r=\frac{2a}r. \]
Letting $r\to\frac\rho2$ gives $|f''(z)|\le\frac{4a}\rho$.</li>
<li><em>$f'$ stays close to $f'(z_0)$.</em> For $z\in D(z_0,\frac\rho4)$, integrating $f''$ along $[z_0,z]$, which lies in $|\zeta-z_0|\le\frac\rho2$,
\[ |f'(z)-f'(z_0)|\le\frac{4a}\rho\,|z-z_0|\lt a=|f'(z_0)|. \]</li>
<li><em>The disk.</em> By @lem:bloch-injective-disk with $s:=\frac\rho4$,
\[ f(D)\supseteq f\big(D(z_0,\tfrac\rho4)\big)\supseteq D\Big(f(z_0),\frac{a\rho}{16}\Big)\supseteq D\Big(f(z_0),\frac1{32}\Big). \]</li>
</ol>
:::

<p>This completes the proof of @thm:bloch, and with it the proof of @thm:picard-little.</p>
