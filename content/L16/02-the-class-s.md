---
id: u2
slide: Slide 3
title: The class $\mathcal S$
toc: The class S
---

::: definition {#def:univalent name="univalent; the class $\mathcal S$"}
A holomorphic function on an open set is <em>univalent</em> if it is injective. Let
\[ \mathcal S:=\{f\ \text{univalent on}\ D:\ f(0)=0,\ f'(0)=1\}, \]
and write $f(z)=z+a_2z^2+a_3z^3+\cdots$ for $f\in\mathcal S$ (the Taylor series at $0$, which converges on $D$ by @thm:power-series).
:::

::: proposition {#prop:normalizing-to-s name="normalizing to $\mathcal S$"}
If $f$ is univalent on $D$, then $f'(0)\ne0$, and $\dfrac{f-f(0)}{f'(0)}\in\mathcal S$.
:::
::: proof
$f'(0)\ne0$ by the inverse theorem (@thm:inverse). The map $w\mapsto(w-f(0))/f'(0)$ is affine and injective, so the composite is univalent; it vanishes at $0$ and its derivative there is $f'(0)/f'(0)=1$.
:::

<p>So the normalization costs nothing: every univalent function on the disk is an affine image of a function in $\mathcal S$, and statements about $\mathcal S$ transfer by this affine map.</p>
