---
label: ex:pf5-keyhole-power-double-pole
source: Practice final 5, Problem 1
title: a keyhole contour for $\int_0^\infty x^a/(1+x)^2$
placement: h16
order: 55
---
<p>For real $a$ let $I(a)=\int_0^\infty\frac{x^a}{(1+x)^2}\,dx$.</p>
<p><b>(a)</b> Show that $I(a)$ converges absolutely when $-1\lt a\lt1$.</p>
<p><b>(b)</b> Show that $I(a)=\dfrac{\pi a}{\sin(\pi a)}$ for $-1\lt a\lt1$, $a\ne0$.</p>
<p><b>(c)</b> Deduce that for $-1\lt b\lt3$, $b\ne1$,
\[ \int_0^\infty\frac{t^b}{(1+t^2)^2}\,dt=\frac{\pi(1-b)}{4\cos(\pi b/2)}, \]
and compute $\int_0^\infty\frac{\sqrt t}{(1+t^2)^2}\,dt$.</p>
<details class="sol"><summary>Hint</summary>
For (b): on $\mathbb C\setminus[0,\infty)$ let $z^a:=e^{i\pi a}(-z)^a$, with the [principal power](apx:C8) $(-z)^a=e^{a\operatorname{Log}(-z)}$. Then $z^a=|z|^ae^{ia\theta}$ for $z=|z|e^{i\theta}$, $0\lt\theta\lt2\pi$, and $z^a$ is holomorphic with derivative $az^a/z$. For $0\lt r\lt1\lt R$ integrate $f(z)=z^a/(1+z)^2$ over the keyhole contour: from $r$ to $R$ along the upper edge of the cut $[0,\infty)$, counterclockwise around $|z|=R$, from $R$ back to $r$ along the lower edge, and clockwise around $|z|=r$. You may use the residue theorem for this contour, with $f(x)=x^a/(1+x)^2$ on the upper edge and $f(x)=e^{2\pi ia}x^a/(1+x)^2$ on the lower edge. For (c), substitute $x=t^2$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> A non-integer power $x^a$ on $(0,\infty)$ times a rational function: cut along $[0,\infty)$ and use a keyhole. Across the cut $z^a$ jumps by the factor $e^{2\pi ia}$, so the two edges give $(1-e^{2\pi ia})I(a)$ instead of cancelling.</p>
<p><b>(a)</b> The integrand is positive. On $(0,1]$ it is at most $x^a$, integrable since $a\gt-1$; on $[1,\infty)$ it is at most $x^{a-2}$, integrable since $a\lt1$ ([improper integrals](apx:A22)).</p>
<p><b>(b)</b> $f=g/(z+1)^2$ with $g(z)=z^a$ holomorphic and $g(-1)=e^{i\pi a}\ne0$, so $-1$ is a pole of order $2$ (@def:pole-of-order-m) and $\operatorname{Res}_{z=-1}f=g'(-1)=a\frac{e^{i\pi a}}{-1}=-ae^{i\pi a}$. By @thm:residue-theorem, with $C_R,C_r$ counterclockwise,
\[ (1-e^{2\pi ia})\int_r^R\frac{x^a\,dx}{(1+x)^2}+\int_{C_R}f-\int_{C_r}f=-2\pi i\,a\,e^{i\pi a}. \]
On $|z|=R$: $|z^a|=R^a$ and $|1+z|\ge R-1$, so by the [ML-estimate](apx:A25) $\bigl|\int_{C_R}f\bigr|\le2\pi R^{a+1}/(R-1)^2\to0$ (as $a\lt1$). On $|z|=r$: $|1+z|\ge1-r$, so $\bigl|\int_{C_r}f\bigr|\le2\pi r^{a+1}/(1-r)^2\to0$ (as $a\gt-1$). Letting $r\to0$, $R\to\infty$ and using (a),
\[ I(a)=\frac{-2\pi i\,a\,e^{i\pi a}}{1-e^{2\pi ia}}=\frac{-2\pi i\,a}{e^{-i\pi a}-e^{i\pi a}}=\frac{\pi a}{\sin(\pi a)}. \]</p>
<p><b>(c)</b> With $x=t^2$, $dx=2t\,dt$: $I(a)=2\int_0^\infty\frac{t^{2a+1}}{(1+t^2)^2}dt$. Put $b=2a+1\in(-1,3)$, $b\ne1$; since $\sin\bigl(\frac{\pi(b-1)}2\bigr)=-\cos\frac{\pi b}2$,
\[ \int_0^\infty\frac{t^b\,dt}{(1+t^2)^2}=\frac12\cdot\frac{\pi(b-1)/2}{\sin(\pi(b-1)/2)}=\frac{\pi(1-b)}{4\cos(\pi b/2)}. \]
At $b=\frac12$ this is $\frac{\pi/2}{4\cdot\sqrt2/2}=\frac{\pi\sqrt2}8$. (Check: $b=0$ gives $\int_0^\infty(1+t^2)^{-2}dt=\pi/4$.)</p>
<p><b>Common mistakes.</b> Treating $-1$ as a simple pole. Dropping the factor $e^{2\pi ia}$ on the lower edge (then the edges cancel and nothing is learned). Evaluating the branch with the principal argument where it differs from $0\lt\theta\lt2\pi$ (e.g. at $-i$). Not bounding the small circle, which is where $a\gt-1$ is used. Forgetting $2t$ in $dx=2t\,dt$.</p>
<p><b>Same skill.</b> @ex:pf2-a-rectangle-contour (the same $\sin(\pi a)$: for $0\lt a\lt1$, integrating by parts, $I(a)=a\int_0^\infty\frac{x^{a-1}}{1+x}dx$, and $x=e^s$ gives that problem); @ex:pf3-fourier-integral-double-pole (a double pole); @ex:integral-of-one-plus-x-to-the-n.</p>
</details>
