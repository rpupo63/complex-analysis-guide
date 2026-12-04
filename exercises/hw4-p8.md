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
By @thm:inverse, $f'\ne0$ on the neighbourhood, so $z_0:=f^{-1}(w)$ is a simple zero of $f-w$, and by injectivity the only one. The integrand has a single pole inside the circle, at $z_0$; compute its residue as in @prop:simple-poles-of-a-quotient and apply @thm:residue-theorem.
</details>
<details class="sol"><summary>Solution</summary>
Let $U$ be an open neighbourhood of $\{|z|\le1\}$ on which $f$ is holomorphic and injective. Let $w\in f(D)$, so $w=f(z_0)$ with $|z_0|\lt1$ and $z_0=f^{-1}(w)$. Put $h(z):=\dfrac{zf'(z)}{f(z)-w}$.
<ol>
<li><em>Where $h$ is singular.</em> By injectivity, $f(z)=w$ on $U$ only at $z=z_0$; in particular not on $|z|=1$. So $h$ is holomorphic on $U\setminus\{z_0\}$, a neighbourhood of the closed disk minus the point $z_0$.</li>
<li><em>The zero of $f-w$ is simple.</em> By @thm:inverse (applied to $f$ on $U$), $f'(z_0)\ne0$. Expand $f$ about $z_0$ (@thm:power-series): $f(z)-w=\sum_{n\ge1}a_n(z-z_0)^n$ near $z_0$, with $a_1=f'(z_0)$. So $B_1(z):=\sum_{n\ge1}a_n(z-z_0)^{n-1}$ is holomorphic near $z_0$, $f(z)-w=(z-z_0)B_1(z)$, and $B_1(z_0)=f'(z_0)\ne0$. This replaces the factor theorem in the proof of @prop:simple-poles-of-a-quotient (which is stated for a polynomial denominator).</li>
<li><em>The residue.</em> By continuity $B_1\ne0$ near $z_0$, so $g(z):=zf'(z)/B_1(z)$ is holomorphic near $z_0$, $h=g/(z-z_0)$ off $z_0$, and $g(z_0)=z_0f'(z_0)/f'(z_0)=z_0$. If $z_0\ne0$, this is @def:pole-of-order-m with $m=1$, and by @def:residue $\operatorname{Res}_{z_0}h=g(z_0)=z_0$, exactly the value $A(z_0)/B'(z_0)$ of @prop:simple-poles-of-a-quotient with $A=zf'$, $B=f-w$. If $z_0=0$, then $h=g/z$ near $0$ with $g(0)=0$, so $h$ extends holomorphically to $0$ and $h$ is holomorphic near the closed disk.</li>
<li><em>Residue theorem.</em> If $z_0\ne0$, @thm:residue-theorem with $R=1$ and the single pole $z_0$ gives
\[ \frac1{2\pi i}\oint_{|z|=1}h\,dz=\operatorname{Res}_{z_0}h=z_0=f^{-1}(w). \]
If $z_0=0$, @thm:cauchys-theorem gives $\oint_{|z|=1}h\,dz=0=f^{-1}(w)$. In both cases the formula holds.</li>
</ol>
<p>With $z$ replaced by $1$ in the numerator, the same computation gives $\frac1{2\pi i}\oint_{|z|=1}\frac{f'}{f-w}\,dz=\operatorname{Res}_{z_0}\frac{f'}{f-w}=1$: one solution of $f(z)=w$ in the disk, as the argument principle says (@thm:argument-principle). The formula expresses the inverse given by @thm:inverse through values of $f$ on the circle alone.</p>
</details>
