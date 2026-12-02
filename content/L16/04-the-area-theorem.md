---
id: u4
slide: Slide 5
title: The area theorem
---

::: definition {#def:class-sigma name="the class $\Sigma$"}
Let $D^*:=D\setminus\{0\}$, and let $\Sigma$ be the set of univalent functions $F$ on $D^*$ of the form
\[ F(z)=\frac1z+c_0+c_1z+c_2z^2+\cdots\qquad(0\lt|z|\lt1), \]
that is, $F-\frac1z$ extends holomorphically to $D$ (so $F$ has a simple pole at $0$ with residue $1$), with Taylor coefficients $c_0,c_1,\dots$.
:::

::: motivation
<p>A coefficient bound for $\mathcal S$ (@def:univalent) needs some quantity that injectivity keeps positive. Area is such a quantity. An injective map sends a circle to a simple closed curve, which encloses a positive area. Writing that area in terms of the coefficients turns positivity into an inequality.</p>
:::

::: theorem {#thm:area-theorem name="area theorem; Gronwall 1914"}
If $F\in\Sigma$, then
\[ \sum_{n\ge1}n|c_n|^2\le1. \]
In particular $|c_1|\le1$.
:::

<p>The proof takes the next two sections: @sec:u5 computes an area as a contour integral, and @sec:u6 evaluates that integral with the series of $F$.</p>

::: plain
<p>For an injective function with a simple pole at the centre, the coefficients after the pole are small in a weighted sense. Their weighted squares add up to at most one. The reason is that the image of each circle must enclose a positive area.</p>
:::

::: example {#eg:joukowski-in-sigma name="$\frac1z+z$"}
$F(z)=\frac1z+z$ is in $\Sigma$, with $c_1=1$: equality in @thm:area-theorem.
<ul>
<li><em>Injective.</em> If $\frac1{z_1}+z_1=\frac1{z_2}+z_2$, then $(z_1-z_2)\big(1-\frac1{z_1z_2}\big)=0$, and $z_1z_2\ne1$ on $D^*$ since $|z_1z_2|\lt1$. So $z_1=z_2$.</li>
<li><em>The image curves.</em> For $z=re^{i\vartheta}$, $F(z)=\big(\frac1r+r\big)\cos\vartheta-i\big(\frac1r-r\big)\sin\vartheta$: an ellipse with semi-axes $\frac1r+r$ and $\frac1r-r$, of area $\pi\big(\frac1r+r\big)\big(\frac1r-r\big)=\pi(r^{-2}-r^2)$. As $r\to1$ the ellipse collapses onto the segment $[-2,2]$, whose area is $0$.</li>
</ul>
This is the Joukowski map of @prop:joukowski-map, which @sec:u6 explains: the area enclosed by the image of $|z|=r$ is $\pi\big(r^{-2}-\sum n|c_n|^2r^{2n}\big)$, and here it tends to $0$.
:::
