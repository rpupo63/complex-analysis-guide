---
id: z8
slide: Slide 10
title: "Proof of Bloch's theorem: a disk in the image"
---

<p>It remains to prove Bloch's theorem (@thm:bloch). The first step is a lemma: where $f'$ stays close to $f'(z_0)$, $f$ is injective, and Koebe's theorem gives a disk.</p>

::: lemma {#lem:bloch-injective-disk name="an injective disk"}
Let $z_0\in\mathbb C$, $s\gt0$, and let $f$ be holomorphic on $D(z_0,s)$ with $|f'(z)-f'(z_0)|\lt|f'(z_0)|$ for all $z\in D(z_0,s)$. Then $f$ is injective on $D(z_0,s)$, and
\[ f(D(z_0,s))\supseteq D\Big(f(z_0),\frac{s|f'(z_0)|}4\Big). \]
:::
::: proof
<ol>
<li><em>Positive real part.</em> The hypothesis says $\big|\frac{f'(z)}{f'(z_0)}-1\big|\lt1$, so $\operatorname{Re}\frac{f'(z)}{f'(z_0)}\gt0$ on $D(z_0,s)$.</li>
<li><em>Injective.</em> Let $z_1\ne z_2$ in $D(z_0,s)$. The segment $[z_1,z_2]$ lies in the disk (it is convex). Integrating $f'$ along it ([A.9](apx:A9)),
\[ f(z_2)-f(z_1)=\int_{[z_1,z_2]}f'(\zeta)\,d\zeta=(z_2-z_1)\,f'(z_0)\int_0^1\frac{f'(z_1+t(z_2-z_1))}{f'(z_0)}\,dt. \]
The last integral has positive real part, so it is not $0$, and $f(z_1)\ne f(z_2)$.</li>
<li><em>Koebe.</em> By @cor:koebe-for-any-univalent, $f(D(z_0,s))\supseteq D\big(f(z_0),\frac{s|f'(z_0)|}4\big)$.</li>
</ol>
:::
