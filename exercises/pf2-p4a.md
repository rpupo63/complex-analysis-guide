---
label: ex:joukowski-maps-circles-to-ellipses
source: Practice final 2, Problem 4(a)
title: Joukowski maps circles to ellipses
placement: n12
order: 1
---
Let $J(z)=\frac12\bigl(z+1/z\bigr)$ for $z\ne0$. Let $r\gt1$. Show that $J$ maps the circle $\lvert z\rvert=r$ onto the ellipse
\[ \Bigl\{x+iy:\frac{x^2}{A^2}+\frac{y^2}{B^2}=1\Bigr\},\qquad A=\frac12\Bigl(r+\frac1r\Bigr),\quad B=\frac12\Bigl(r-\frac1r\Bigr), \]
where $x$ and $y$ are real.
<details class="sol"><summary>Hint</summary>
Write $z=re^{i\theta}$ and expand $J(z)$ into real and imaginary parts.
</details>
<details class="sol"><summary>Solution</summary>
Let $z=re^{i\theta}$. Then
\[ J(z)=\frac12\Bigl(re^{i\theta}+\frac1r e^{-i\theta}\Bigr)=\frac12\Bigl(r+\frac1r\Bigr)\cos\theta+i\,\frac12\Bigl(r-\frac1r\Bigr)\sin\theta. \]
So $x=A\cos\theta$ and $y=B\sin\theta$ with $A=\frac12(r+1/r)$ and $B=\frac12(r-1/r)$. Eliminating $\theta$ gives $x^2/A^2+y^2/B^2=1$. As $\theta$ runs through $[0,2\pi)$, every point of the ellipse is hit (and $B\gt0$ since $r\gt1$). This is the content of @prop:joukowski-map for circles centred at $0$.
</details>
