---
label: ex:pf2-joukowski-circles-and-injectivity
source: Practice final 2, Problem 4
title: 'Joukowski: circles to ellipses, injective outside the disk'
placement: n12
order: 40
---
Let $J(z)=\frac12(z+1/z)$ for $z\ne0$. (a) Let $r\gt1$. Show that $J$ maps the circle $|z|=r$ onto the ellipse $\{x+iy:\frac{x^2}{A^2}+\frac{y^2}{B^2}=1\}$ with $A=\frac12(r+\frac1r)$, $B=\frac12(r-\frac1r)$. (b) Show that $J$ is injective on $\{|z|\gt1\}$.
<details class="sol"><summary>Hint</summary>
(Official hint for (b).) $J(z)-J(z')=\frac12(z-z')\bigl(1-\frac1{zz'}\bigr)$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> Images of circles: parametrise $z=re^{i\theta}$ and separate real and imaginary parts. Injectivity: factor $J(z)-J(z')$.</p>
<p><b>(a)</b> For $z=re^{i\theta}$, $1/z=r^{-1}e^{-i\theta}$, so
\[ J(z)=\tfrac12(r+\tfrac1r)\cos\theta+i\,\tfrac12(r-\tfrac1r)\sin\theta=A\cos\theta+iB\sin\theta. \]
So $x=A\cos\theta$, $y=B\sin\theta$ satisfy $\frac{x^2}{A^2}+\frac{y^2}{B^2}=\cos^2\theta+\sin^2\theta=1$ ($A,B\gt0$ as $r\gt1$). Conversely every point of the ellipse is $(A\cos\theta,B\sin\theta)$ for some $\theta$, and it is $J(re^{i\theta})$. So the image is the whole ellipse.</p>
<p><b>(b)</b> $J(z)-J(z')=\frac12\bigl(z-z'+\frac{z'-z}{zz'}\bigr)=\frac12(z-z')\bigl(1-\frac1{zz'}\bigr)$. If $|z|,|z'|\gt1$ then $|zz'|\gt1$, so $\frac1{zz'}\ne1$. Hence $J(z)=J(z')$ forces $z=z'$.</p>
<p><b>Why.</b> (b) fails on all of $\mathbb C\setminus\{0\}$: $J(z)=J(1/z)$. Removing the unit disk removes one point of each pair $z,1/z$. Combined with (a), $J$ maps the exterior of the disk conformally onto $\mathbb C\setminus[-1,1]$ (@prop:joukowski-map, with the factor $\frac12$).</p>
<p><b>Common mistakes.</b> Showing the image lies on the ellipse but not that it is all of it. In (b), dividing by $z-z'$ without care.</p>
<p><b>Same skill.</b> Practice midterms 1–3, Problem 4(a); @ex:pf4-a-dirichlet-problem-by-conformal-map.</p>
</details>
