---
label: ex:eax-over-1-plus-ex
source: Practice final 2, Problem 1
title: $\int e^{ax}/(1+e^x)\,dx$
placement: h1
order: 1
---
Let $0\lt a\lt1$. Show that
\[ \int_{-\infty}^\infty\frac{e^{ax}}{1+e^x}\,dx=\frac{\pi}{\sin(\pi a)}. \]
<details class="sol"><summary>Hint</summary>
Integrate $e^{az}/(1+e^z)$ over the boundary of the rectangle with vertices $-R$, $R$, $R+2\pi i$, $-R+2\pi i$, traversed counterclockwise, and let $R\to\infty$. The integral over the top side is a constant multiple of the integral over the bottom side.
</details>
<details class="sol"><summary>Solution</summary>
<ol>
<li><em>The pole.</em> Inside the rectangle with vertices $\pm R$, $\pm R+2\pi i$ ($R$ large), $1+e^z=0$ at the simple zero $z=i\pi$. The residue of $e^{az}/(1+e^z)$ there is $e^{ai\pi}/e^{i\pi}=-e^{i\pi a}$. By @prop:other-contours the contour integral equals $2\pi i(-e^{i\pi a})=-2\pi i\,e^{i\pi a}$.</li>
<li><em>Top versus bottom.</em> On the top side $z=x+2\pi i$, one has $e^{az}=e^{ax}e^{2\pi ia}$ and $e^z=e^x$, so the integrand is $e^{2\pi ia}\,e^{ax}/(1+e^x)$. Traversing from $R$ to $-R$, the top side contributes $-e^{2\pi ia}$ times $\int_{-R}^R e^{ax}/(1+e^x)\,dx$.</li>
<li><em>Vertical sides vanish.</em> On $\operatorname{Re}z=R$ with $0\le\operatorname{Im}z\le2\pi$, $\lvert e^{az}\rvert=e^{aR}$ and $\lvert1+e^z\rvert\sim e^R$, so the integrand is $O(e^{-(1-a)R})$. On $\operatorname{Re}z=-R$ it is $O(e^{-aR})$. By the [ML estimate](apx:A25) both vertical integrals tend to $0$ as $R\to\infty$, since $0\lt a\lt1$.</li>
<li><em>The limit.</em> Writing $I_R=\int_{-R}^R e^{ax}/(1+e^x)\,dx$, one gets $I_R(1-e^{2\pi ia})\to-2\pi i\,e^{i\pi a}$. The improper integral $I$ converges, and $I(1-e^{2\pi ia})=-2\pi i\,e^{i\pi a}$. Factor $1-e^{2\pi ia}=-2i\,e^{i\pi a}\sin(\pi a)$ to conclude $I=\pi/\sin(\pi a)$.</li>
</ol>
</details>
