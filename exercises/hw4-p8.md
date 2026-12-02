---
label: ex:a-formula-for-the-inverse
source: Homework 4, Problem 8
title: a contour integral for $f^{-1}$
placement: n9
order: 1
---
Let $f$ be holomorphic and injective on a neighborhood of the closed disk $\{|z|\le1\}$. Show that for every $w\in f(D)$,
\[ f^{-1}(w)=\frac1{2\pi i}\oint_{|z|=1}\frac{zf'(z)}{f(z)-w}\,dz. \]
<details class="sol"><summary>Hint</summary>
The integrand has exactly one pole inside the circle, at $z_0=f^{-1}(w)$. Compute its residue.
</details>
<details class="sol"><summary>Solution</summary>
Let $w=f(z_0)$ with $|z_0|\lt1$, and $h(z):=\dfrac{zf'(z)}{f(z)-w}$.
<ol>
<li><em>Where $h$ is singular.</em> As $f$ is injective on a neighbourhood $U$ of the closed disk, $f(z)=w$ only at $z=z_0$; in particular not on $|z|=1$. So $h$ is holomorphic near the closed disk except at $z_0$.</li>
<li><em>A simple pole.</em> $f'(z_0)\ne0$ by @thm:inverse. The function $\frac{f(z)-w}{z-z_0}$ extends holomorphically to $z_0$ with value $f'(z_0)\ne0$, so it has no zero near $z_0$, and
\[ (z-z_0)\,h(z)=\frac{zf'(z)}{(f(z)-w)/(z-z_0)} \]
is holomorphic near $z_0$, with value $z_0f'(z_0)/f'(z_0)=z_0$ there. So $h$ has at most a simple pole at $z_0$ with residue $z_0$ (@def:residue; if $z_0=0$, $h$ is holomorphic there and the residue is $0=z_0$).</li>
<li><em>Residue theorem.</em> By @thm:residue-theorem, $\frac1{2\pi i}\oint_{|z|=1}h\,dz=\operatorname{Res}_{z_0}h=z_0=f^{-1}(w)$.</li>
</ol>
<p>With $z$ replaced by $1$ in the numerator, the same computation gives $\frac1{2\pi i}\oint\frac{f'}{f-w}dz=1$: exactly one solution of $f(z)=w$, as the argument principle says (@thm:argument-principle).</p>
</details>
