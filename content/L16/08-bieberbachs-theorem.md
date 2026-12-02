---
id: u8
slide: Slide 10
title: Bieberbach's theorem
---

::: motivation
<p>@thm:area-theorem bounds $c_1$ for functions with a pole, not $a_2$ for functions in $\mathcal S$. Inverting $f$ would give a pole at $0$, but then $c_1$ involves both $a_2$ and $a_3$. The odd square root of @lem:odd-square-root removes the even terms, so that $c_1$ sees $a_2$ alone.</p>
:::

::: theorem {#thm:bieberbach name="Bieberbach 1916"}
If $f\in\mathcal S$, then $|a_2|\le2$, with equality only for the functions $\dfrac{z}{(1-e^{i\theta}z)^2}$, $\theta\in\mathbb R$ (@rem:rotations-of-koebe).
:::
::: proof
<ol>
<li><em>A function in $\Sigma$.</em> Let $h\in\mathcal S$ be odd with $h(z)^2=f(z^2)$ and $h(z)=z+\frac{a_2}2z^3+\cdots$ (@lem:odd-square-root). Let $F:=1/h$ on $D^*$. It is defined, as $h\ne0$ on $D^*$ ($h$ is injective with $h(0)=0$), and injective, as $h$ is.</li>
<li><em>Its expansion.</em> The function $p(z):=z/h(z)=1/q(z^2)$ is holomorphic and even on $D$, with $p(0)=1$. Since $\frac1{1+u}=1-u+\cdots$,
\[ p(z)=\Big(1+\frac{a_2}2z^2+\cdots\Big)^{-1}=1-\frac{a_2}2z^2+\cdots, \]
with only even powers. So $F(z)=\dfrac{p(z)}z=\dfrac1z-\dfrac{a_2}2z+\cdots$ on $D^*$, with only odd powers of $z$. Thus $F\in\Sigma$ (@def:class-sigma) with $c_0=0$ and $c_1=-\frac{a_2}2$.</li>
<li><em>The bound.</em> @thm:area-theorem gives $\big|\frac{a_2}2\big|=|c_1|\le1$.</li>
<li><em>Equality.</em> If $|c_1|=1$, the area theorem forces $c_n=0$ for $n\ge2$, and $c_0=0$ (only odd powers). So $F(z)=\frac1z+c_1z$, $h(z)=\dfrac{z}{1+c_1z^2}$, and $f(z^2)=h(z)^2=\dfrac{z^2}{(1+c_1z^2)^2}$. Hence
\[ f(w)=\frac{w}{(1+c_1w)^2}=\frac{w}{(1-e^{i\theta}w)^2},\qquad e^{i\theta}:=-c_1. \]
Conversely these functions are in $\mathcal S$ with $|a_2|=2$ (@rem:rotations-of-koebe).</li>
</ol>
:::

::: plain
<p>An injective function on the disk, normalized at the centre, has second coefficient of modulus at most two. Only the Koebe function and its rotations reach two. The proof turns injectivity into an area that must stay positive.</p>
:::

::: remark {#rem:bieberbach-conjecture name="the Bieberbach conjecture"}
Bieberbach conjectured in 1916 that $|a_n|\le n$ for every $f\in\mathcal S$ and every $n$, as for the Koebe function. Louis de Branges proved this in 1985.
:::
