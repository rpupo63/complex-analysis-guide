---
id: u9
slide: Slide 11
title: Koebe's one-quarter theorem
---

::: motivation
<p>The Koebe function omits the point $-\frac14$ (@prop:the-koebe-function). Could some other function in $\mathcal S$ omit points much closer to $0$? An omitted value can be moved to infinity by a Möbius map, which keeps the function in $\mathcal S$. @thm:bieberbach then bounds the omitted value from below.</p>
:::

::: theorem {#thm:koebe-one-quarter name="Koebe one-quarter theorem; Koebe 1907, the constant $\frac14$ Bieberbach 1916"}
If $f\in\mathcal S$, then $f(D)\supseteq D(0,\frac14)$. The Koebe function, which omits $-\frac14$, shows that $\frac14$ cannot be increased.
:::
::: proof
Let $c\notin f(D)$; we show $|c|\ge\frac14$. As $f(0)=0$, $c\ne0$.
<ol>
<li><em>A Möbius map.</em> $T(u):=\dfrac{cu}{c-u}$ is injective (a Möbius map, with inverse $v\mapsto\frac{cv}{c+v}$) and holomorphic except at $u=c$, a value that $f$ never takes. So $F:=T\circ f$ is univalent on $D$, with $F(0)=0$.</li>
<li><em>Its coefficients.</em> Near $0$,
\[ F(z)=\frac{f(z)}{1-f(z)/c}, \]
\[ F(z)=\big(z+a_2z^2+\cdots\big)\Big(1+\frac{z+\cdots}{c}+\cdots\Big), \]
\[ F(z)=z+\Big(a_2+\frac1c\Big)z^2+\cdots. \]
So $F\in\mathcal S$, with second coefficient $a_2+\frac1c$.</li>
<li><em>Bieberbach twice.</em> @thm:bieberbach for $F$ and for $f$ gives
\[ \frac1{|c|}\le\Big|a_2+\frac1c\Big|+|a_2|\le2+2=4, \]
that is, $|c|\ge\frac14$.</li>
</ol>
Every $w$ with $|w|\lt\frac14$ is therefore a value of $f$. For the Koebe function, $-\frac14\notin k(D)$ (@prop:the-koebe-function), so no larger disk works for all of $\mathcal S$.
:::

::: plain
<p>An injective function on the disk with the standard normalization covers the disk of radius one quarter about the origin. No larger radius works for every such function. So injectivity forces the image to contain a fixed disk.</p>
:::

::: corollary {#cor:koebe-for-any-univalent name="Koebe for any univalent function"}
If $f$ is univalent on $D(z_0,s)$, then $f(D(z_0,s))\supseteq D\big(f(z_0),\frac{s|f'(z_0)|}4\big)$.
:::
::: proof
$h(\zeta):=\dfrac{f(z_0+s\zeta)-f(z_0)}{sf'(z_0)}$ is univalent on $D$ ($f'(z_0)\ne0$ by @thm:inverse), with $h(0)=0$ and $h'(0)=1$. By @thm:koebe-one-quarter, $h(D)\supseteq D(0,\frac14)$. Undo the affine change of variables:
\[ f(D(z_0,s))=f(z_0)+sf'(z_0)\,h(D), \]
which contains $D\big(f(z_0),\frac{s|f'(z_0)|}4\big)$.
:::
