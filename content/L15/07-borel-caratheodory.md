---
id: q18
slide: Slides 9–11
title: Borel–Carathéodory
---

::: motivation
<p>@lem:maximum-modulus bounds $|f|$ inside a disk by $|f|$ on the circle. Often only an upper bound for $\operatorname{Re}f$ is known, for example when $f=\log g$ and $|g|$ is bounded. One value of $f$ should fix the imaginary part well enough to bound $|f|$.</p>
:::

::: theorem {#thm:borel-caratheodory name="Borel–Carathéodory"}
Let $f$ be holomorphic near $|z|\le R$, let $A:=\max_{|z|=R}\operatorname{Re}f(z)$, and let $0\lt r\lt R$. Then for $|z|\le r$,
\[ |f(z)|\le\frac{2r}{R-r}\,A+\frac{R+r}{R-r}\,|f(0)|. \]
:::
::: proof {title="Proof when $f(0)=0$."}
If $f$ is constant, then $f\equiv f(0)=0$ and there is nothing to prove. Let $f$ be non-constant.
<ol>
<li><em>$\operatorname{Re}f\lt A$ on $D(0,R)$.</em> $\operatorname{Re}f$ is harmonic (@prop:if-satisfy-the-cauchy-riemann). It is not constant: otherwise $\operatorname{Im}f$ would be constant too, by the Cauchy–Riemann equations (@thm:cauchy-riemann), and $f$ would be constant. By the maximum principle (@cor:maximum-principle) $\operatorname{Re}f\le A$ on the closed disk, and by @thm:strong-maximum-principle the value $A$ is not taken inside. In particular $A\gt\operatorname{Re}f(0)=0$.</li>
<li><em>A map into the unit disk.</em> If $\operatorname{Re}w\lt A$, then $w$ is closer to $0$ than to $2A$, because the perpendicular bisector of $0$ and $2A$ is the line $\operatorname{Re}w=A$. (The slide's picture: the half-plane $\operatorname{Re}w\lt A$ lies on the side of the vertical line through $A$ that contains $0$.) So $|w|\lt|2A-w|$. Hence $2A-f\ne0$ on $D(0,R)$, and
\[ g:=\frac{f}{2A-f} \]
is holomorphic on $D(0,R)$, with $|g|\lt1$ and $g(0)=0$.</li>
<li><em>Schwarz lemma.</em> Applied to $z\mapsto g(Rz)$ on $D(0,1)$, @thm:schwarz-lemma gives $|g(Rz)|\le|z|$, that is, $|g(z)|\le|z|/R$ for $|z|\lt R$.</li>
<li><em>Back to $f$.</em> Solving $g(2A-f)=f$ for $f$ gives $f=\dfrac{2Ag}{1+g}$, so $|f|\le\dfrac{2A|g|}{1-|g|}$. For $|z|\le r$, $|g(z)|\le r/R$, and $t\mapsto\frac{t}{1-t}$ increases on $[0,1)$. So
\[ |f(z)|\le\frac{2A\,r/R}{1-r/R}=\frac{2r}{R-r}\,A. \]</li>
</ol>
:::
::: proof {title="Proof for general $f$."}
Let $f_0:=f-f(0)$. Then $f_0(0)=0$, and on $|z|=R$, $\operatorname{Re}f_0=\operatorname{Re}f-\operatorname{Re}f(0)\le A+|f(0)|$. The bound of the first case is increasing in $A$, so it holds with any upper bound for $\max\operatorname{Re}f_0$ in place of $A$ (that maximum is $\ge\operatorname{Re}f_0(0)=0$ by the [mean value property](@thm:mean-value-property), so the upper bound $A+|f(0)|$ is $\ge0$ too). This gives $|f_0(z)|\le\frac{2r}{R-r}\big(A+|f(0)|\big)$ for $|z|\le r$. So
\[ |f(z)|\le|f_0(z)|+|f(0)|\le\frac{2r}{R-r}A+\Big(\frac{2r}{R-r}+1\Big)|f(0)|, \]
which is the claim, as $\frac{2r}{R-r}+1=\frac{R+r}{R-r}$.
:::

::: plain
<p>An upper bound on the real part of $f$ on a circle bounds all of $|f|$ on a smaller disk. The value at the centre must be added, since adding an imaginary constant leaves the real part unchanged. The constants grow as the smaller radius approaches the larger one.</p>
:::

::: remark {#rem:borel-caratheodory-is-sharp name="sharpness"}
The constant $\frac{2r}{R-r}$ cannot be lowered. For $\rho\gt R$ let $f_\rho(z):=-c\,\dfrac{z}{\rho-z}$ with $c:=A\frac{\rho+R}{R}$ and $A\gt0$. The Möbius map $z\mapsto\frac{z}{\rho-z}$ sends the circle $|z|=R$ to a circle symmetric about $\mathbb R$ through $\frac{R}{\rho-R}$ and $-\frac{R}{\rho+R}$, so $\max_{|z|=R}\operatorname{Re}f_\rho=c\frac{R}{\rho+R}=A$. Also $f_\rho(0)=0$, and
\[ |f_\rho(r)|=c\,\frac{r}{\rho-r}=A\,\frac{\rho+R}{R}\cdot\frac{r}{\rho-r}\to\frac{2r}{R-r}\,A\qquad(\rho\downarrow R). \]
:::
