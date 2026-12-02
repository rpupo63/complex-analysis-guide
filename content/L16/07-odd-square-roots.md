---
id: u7
slide: Slide 9
title: Odd square roots
---

::: lemma {#lem:odd-square-root name="odd square root"}
Let $f\in\mathcal S$ (@def:univalent). There is an odd $h\in\mathcal S$ with $h(z)^2=f(z^2)$ for $z\in D$, and $h(z)=z+\frac{a_2}2z^3+\cdots$.
:::
::: proof
<ol>
<li><em>A square root of $f(z)/z$.</em> The function $f(z)/z=1+a_2z+\cdots$ extends holomorphically to $D$ (@lem:removable-singularities), with value $1$ at $0$. It has no zeros: $f$ vanishes only at $0$, being injective. $D$ is simply connected (@def:simply-connected), so by @cor:logarithms-and-square-roots there is $q$ holomorphic on $D$ with $q^2=f(z)/z$; replacing $q$ by $-q$ if needed, $q(0)=1$.</li>
<li><em>Its first coefficient.</em> Write $q(w)=1+bw+\cdots$. Then $q(w)^2=1+2bw+\cdots$ and also $q(w)^2=1+a_2w+\cdots$, so $b=\frac{a_2}2$.</li>
<li><em>The function $h$.</em> Put $h(z):=z\,q(z^2)=z+\frac{a_2}2z^3+\cdots$. Then $h(z)^2=z^2\,\frac{f(z^2)}{z^2}=f(z^2)$, and $h$ is odd, as $q(z^2)$ is even. Also $h(0)=0$ and $h'(0)=q(0)=1$.</li>
<li><em>Injective.</em> If $h(z_1)=h(z_2)$, then $f(z_1^2)=f(z_2^2)$, so $z_1^2=z_2^2$ ($f$ is injective), so $z_2=\pm z_1$. If $z_2=-z_1$, then $h(z_1)=h(-z_1)=-h(z_1)$, so $h(z_1)=0$ and $f(z_1^2)=h(z_1)^2=0$; hence $z_1^2=0$ and $z_1=0=z_2$. In all cases $z_1=z_2$.</li>
</ol>
So $h\in\mathcal S$.
:::
