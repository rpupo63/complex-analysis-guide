---
id: q20
slide: Slide 14
title: Phragmén–Lindelöf
---

::: motivation
<p>@lem:maximum-modulus-on-a-bounded-region needs a bounded region. On the strip $0\lt\operatorname{Re}z\lt1$ it fails: $\exp(ie^{-i\pi z})$ has modulus $1$ on both edges and is unbounded inside. Some growth condition is therefore needed. Exponential growth turns out to be slow enough.</p>
:::

::: theorem {#thm:phragmen-lindelof name="Phragmén–Lindelöf, for a strip"}
Let $S:=\{0\lt\operatorname{Re}z\lt1\}$. Let $f$ be holomorphic on $S$ and continuous on $\overline S$, with $|f|\le1$ on $\partial S$ and $|f(z)|\le Ke^{K|z|}$ on $S$ for a constant $K\gt0$. Then $|f|\le1$ on $S$.
:::
::: proof
The slide states this without proof. The idea: multiply $f$ by a factor that decays faster than $e^{K|z|}$ grows, apply the maximum principle on a rectangle, then let the factor tend to $1$.
<ol>
<li><em>The damping factor.</em> For $\varepsilon\gt0$ let $g_\varepsilon(z):=f(z)\,e^{\varepsilon(z-1/2)^2}$. For $z=x+iy$ with $0\le x\le1$,
\[ \operatorname{Re}(z-\tfrac12)^2=(x-\tfrac12)^2-y^2,\qquad\text{so}\qquad e^{\varepsilon((x-1/2)^2-y^2)}\le e^{\varepsilon/4}e^{-\varepsilon y^2}. \]
So $|g_\varepsilon|\le e^{\varepsilon/4}$ on $\partial S$, and on $\overline S$, using $|z|\le1+|y|$,
\[ |g_\varepsilon(z)|\le Ke^{K(1+|y|)}e^{\varepsilon/4}e^{-\varepsilon y^2}\to0\qquad(|y|\to\infty). \]</li>
<li><em>A rectangle.</em> Choose $T$ so large that $|g_\varepsilon|\le e^{\varepsilon/4}$ when $|y|\ge T$. On the rectangle $R_T:=\{0\lt x\lt1,\ |y|\lt T\}$, $g_\varepsilon$ is holomorphic and continuous up to the boundary. Its boundary lies in $\partial S$ or on the lines $|y|=T$, where $|g_\varepsilon|\le e^{\varepsilon/4}$. By @lem:maximum-modulus-on-a-bounded-region, $|g_\varepsilon|\le e^{\varepsilon/4}$ on $R_T$. By the choice of $T$ it also holds where $|y|\ge T$, so on all of $S$.</li>
<li><em>Remove the factor.</em> For fixed $z=x+iy\in S$,
\[ |f(z)|=|g_\varepsilon(z)|\,e^{-\varepsilon((x-1/2)^2-y^2)}\le e^{\varepsilon/4}e^{\varepsilon y^2}. \]
Let $\varepsilon\to0$: $|f(z)|\le1$.</li>
</ol>
:::

::: plain
<p>On a strip, the maximum principle still holds for functions that grow at most exponentially. Bounded by one on both edges means bounded by one inside. Without a growth condition this fails, as the example in the motivation shows.</p>
:::

::: remark {#rem:phragmen-lindelof-growth name="how much growth is allowed"}
The proof works whenever $|f(z)|e^{-\varepsilon y^2}\to0$ as $|y|\to\infty$ for each $\varepsilon\gt0$, for example $|f(z)|\le Ke^{K|z|^{c}}$ with $c\lt2$. With the factor $\exp(-\varepsilon\cos(a(z-\frac12)))$ in place of $e^{\varepsilon(z-1/2)^2}$, any growth $|f|\le K\exp(e^{b|y|})$ with $b\lt\pi$ is allowed: take $b\lt a\lt\pi$, and note $\operatorname{Re}\cos(a(z-\frac12))\ge\cos\frac a2\cosh(ay)$ on $\overline S$. The example $\exp(ie^{-i\pi z})$ of the motivation shows that $b=\pi$ is too much. On the edges, $e^{-i\pi z}=e^{-i\pi x}e^{\pi y}$ equals $\pm e^{\pi y}$, which is real, so the modulus is $1$ there. On the line $x=\frac12$, $ie^{-i\pi z}=e^{\pi y}$, so the modulus is $\exp(e^{\pi y})$, unbounded as $y\to+\infty$.
:::
