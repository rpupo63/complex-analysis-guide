---
id: q21
slide: Slide 15
title: The three lines theorem
---

::: motivation
<p>@thm:three-circles compares maxima on three circles. On a strip, vertical lines play the role of circles, and $\log r$ becomes $\operatorname{Re}z$. @thm:phragmen-lindelof gives the maximum principle on the strip, so the same convexity should follow.</p>
:::

::: corollary {#cor:three-lines name="three lines theorem"}
Let $S:=\{0\lt\operatorname{Re}z\lt1\}$, let $f$ be holomorphic on $S$, continuous and bounded on $\overline S$, and let $M_x:=\sup_{y\in\mathbb R}|f(x+iy)|$ for $0\le x\le1$. Then
\[ M_x\le M_0^{1-x}M_1^{x}\qquad(0\lt x\lt1). \]
If $f\not\equiv0$, then $\log M_x$ is a convex function of $x$ on $[0,1]$.
:::
::: proof
The slide gives only the hint for convexity.
<ol>
<li><em>Positive edge bounds.</em> Let $a\gt M_0$ and $b\gt M_1$ be positive numbers (this avoids $M_0=0$ or $M_1=0$). For $c\gt0$ write $c^w:=e^{w\log c}$, an entire function of $w$ with $|c^w|=c^{\operatorname{Re}w}$.</li>
<li><em>Normalize.</em> Let $g(z):=f(z)\,a^{z-1}b^{-z}$. It is holomorphic on $S$, continuous on $\overline S$, and $|g(x+iy)|=|f(x+iy)|\,a^{x-1}b^{-x}$. On $x=0$ this is $\le M_0/a\lt1$, and on $x=1$ it is $\le M_1/b\lt1$. As $f$ is bounded and $a^{x-1}b^{-x}$ is bounded for $0\le x\le1$, $g$ is bounded, so the growth condition of @thm:phragmen-lindelof holds.</li>
<li><em>Apply Phragmén–Lindelöf.</em> @thm:phragmen-lindelof gives $|g|\le1$ on $S$, that is, $|f(x+iy)|\le a^{1-x}b^x$. Take the supremum over $y$, and let $a\downarrow M_0$, $b\downarrow M_1$: $M_x\le M_0^{1-x}M_1^x$.</li>
<li><em>Convexity.</em> Let $f\not\equiv0$. Then every $M_x\gt0$: for $0\lt x\lt1$, $M_x=0$ would make $f=0$ on a line in $S$, so $f\equiv0$ (@thm:identity-theorem-l10); and $M_0=0$ or $M_1=0$ would give $M_x=0$ for $0\lt x\lt1$ by step 3. For $0\le x_1\lt x_2\le1$, the function $f(x_1+(x_2-x_1)z)$ satisfies the hypotheses, and its suprema on the lines $\operatorname{Re}z=0,1$ are $M_{x_1},M_{x_2}$. So $M_{(1-t)x_1+tx_2}\le M_{x_1}^{1-t}M_{x_2}^t$ for $0\le t\le1$; taking logarithms gives convexity.</li>
</ol>
:::

::: plain
<p>Take the largest value of $|f|$ on a vertical line in the strip. It is at most a weighted geometric mean of the largest values on the two edges. The weights depend on how far the line is from each edge.</p>
:::
