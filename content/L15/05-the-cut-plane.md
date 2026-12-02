---
id: q16
slide: Slide 7
title: The cut plane
---

<p>The slide's figure shows $\mathbb H$ above, $-\mathbb H$ below, and the interval $I$ between $\alpha$ and $\beta$ on the real line; the two rays outside $I$ are removed.</p>

<p>@thm:schwarz-reflection starts from a symmetric open set $\Omega$. Often only the upper half-plane $\mathbb H$ and an interval $I$ of the real line are given. The slide builds the largest symmetric set that fits.</p>

::: proposition {#prop:the-cut-plane name="the cut plane"}
Let $I=(\alpha,\beta)\subseteq\mathbb R$ be an open interval ($\alpha=-\infty$ or $\beta=\infty$ allowed), and
\[ \Omega:=\mathbb C\setminus(\mathbb R\setminus I)=\mathbb H\cup I\cup(-\mathbb H), \]
the plane cut along $(-\infty,\alpha]$ and $[\beta,\infty)$. Then $\Omega$ is open, symmetric about $\mathbb R$ and [connected](apx:C4), with $\Omega^+=\mathbb H$, $\Omega^-=-\mathbb H$ and $\Omega\cap\mathbb R=I$ (notation of @set:a-symmetric-open-set).
:::
::: proof
<ol>
<li><em>Open.</em> $\mathbb R\setminus I$ is closed in $\mathbb R$, and $\mathbb R$ is closed in $\mathbb C$, so $\mathbb R\setminus I$ is closed in $\mathbb C$ ([closed sets](apx:C2)). Its complement $\Omega$ is open.</li>
<li><em>Symmetric.</em> Conjugation swaps $\mathbb H$ and $-\mathbb H$ and fixes each point of $I$. The three descriptions of $\Omega^\pm$ and $\Omega\cap\mathbb R$ follow from $\Omega=\mathbb H\cup I\cup(-\mathbb H)$.</li>
<li><em>Connected.</em> $\mathbb H$ and $-\mathbb H$ are convex. Fix $x\in I$. For $z\in\mathbb H$ the segment $[z,x]$ lies in $\mathbb H\cup\{x\}$, and for $w\in-\mathbb H$ the segment $[x,w]$ lies in $(-\mathbb H)\cup\{x\}$. So any two points of $\Omega$ are joined by a polygonal path in $\Omega$ through $x$, and $\Omega$ is connected ([path-connected sets are connected](apx:C4)).</li>
</ol>
:::

::: corollary {#cor:reflection-from-the-half-plane name="reflection from the half-plane"}
Let $f$ be holomorphic on $\mathbb H$, continuous on $\mathbb H\cup I$, and real on $I$. Then $F:=f$ on $\mathbb H\cup I$, $F(z):=\overline{f(\bar z)}$ on $-\mathbb H$, is holomorphic on the cut plane $\Omega$ of @prop:the-cut-plane.
:::
::: proof
@thm:schwarz-reflection with the symmetric open set $\Omega$ of @prop:the-cut-plane.
:::
