---
label: ex:pf6-bounds-from-two-half-circles
source: Practice final 6, Problem 5
title: bounds from two half circles, off centre
placement: n13
order: 56
---
<p>Let $f$ be holomorphic on $D(0,R)$ for some $R\gt1$, and let $A,B\gt0$ with $|f(z)|\le A$ for $|z|=1$, $\operatorname{Im}z\ge0$, and $|f(z)|\le B$ for $|z|=1$, $\operatorname{Im}z\le0$.</p>
<p>(a) Show that $|f(0)|\le\frac{A+B}2$, and that $|f(0)|\le\sqrt{AB}$ if $f$ has no zeros in $\{|z|\le1\}$.</p>
<p>(b) Assume $f$ has no zeros in $\{|z|\le1\}$. Fix $0\le t\lt1$, let $\beta=\arctan t$, $a=it$ and $\varphi_a(z)=\frac{a-z}{1-\bar az}$. You may use that $\operatorname{Im}\varphi_a(e^{i\theta})=\frac{2t-(1+t^2)\sin\theta}{|1+ite^{i\theta}|^2}$ for real $\theta$. Show that
\[ |f(it)|\le A^pB^{1-p},\qquad p=\frac12+\frac2\pi\arctan t. \]
In particular $|f(i(2-\sqrt3))|\le A^{2/3}B^{1/3}$.</p>
<p>(c) Assume only that $f$ has no zeros on $|z|=1$. Show that the bound of (b) still holds.</p>
<details class="sol"><summary>Hint</summary>
(a) $f(0)$ is the circle average of $f$, and $\log|f(0)|$ the circle average of $\log|f|$. (b) Average $\log|g|$ for $g=f\circ\varphi_a$; note $\frac{2t}{1+t^2}=\sin2\beta$. (c) Divide $f$ by $\varphi_{a_1}\cdots\varphi_{a_n}$, where $a_1,\dots,a_n$ are the zeros of $f$ in $D(0,1)$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> Bounds on two arcs, a value inside: at the centre, average over the circle. At another point $a$, first move $a$ to the centre with $\varphi_a$, then measure how much of the circle lands on each arc.</p>
<p><b>(a)</b> By @thm:cauchys-integral-formula, $f(0)=\frac1{2\pi}\int_0^{2\pi}f(e^{i\theta})\,d\theta$, so $|f(0)|\le\frac1{2\pi}(\pi A+\pi B)=\frac{A+B}2$. If $f$ has no zeros in $\{|z|\le1\}$, then $\log|f|$ is harmonic near $|z|\le1$ (@lem:if-is-holomorphic-and-zero), and @thm:mean-value-property gives $\log|f(0)|=\frac1{2\pi}\int_0^{2\pi}\log|f(e^{i\theta})|\,d\theta\le\frac12(\log A+\log B)$, i.e. $|f(0)|\le\sqrt{AB}$.</p>
<p><b>(b)</b> (Check of the given formula: for $z=e^{i\theta}$, multiplying by $\overline{1+itz}=1-it\bar z$ and using $z\bar z=1$:
\[ \varphi_a(z)=\frac{2it+t^2\bar z-z}{|1+itz|^2},\qquad \operatorname{Im}\varphi_a(e^{i\theta})=\frac{2t-(1+t^2)\sin\theta}{|1+ite^{i\theta}|^2}.) \]
By @lem:is-an-automorphism-of-with, $\varphi_a$ is holomorphic near the closed disk and maps it into itself, so $g=f\circ\varphi_a$ is holomorphic on some $D(0,r)$, $r\gt1$ ([C.5](apx:C5)(a)), has no zeros on $\{|z|\le1\}$, and $g(0)=f(it)$. As in (a),
\[ \log|f(it)|=\frac1{2\pi}\int_0^{2\pi}\log|f(\varphi_a(e^{i\theta}))|\,d\theta. \]
Since $|\varphi_a(e^{i\theta})|=1$ and $\frac{2t}{1+t^2}=\sin2\beta$ with $0\le2\beta\lt\frac\pi2$, the point $\varphi_a(e^{i\theta})$ is on the upper half circle exactly when $\sin\theta\le\sin2\beta$: all of $[0,2\pi)$ except $(2\beta,\pi-2\beta)$, a set of length $\pi+4\beta$. There the integrand is $\le\log A$; on the rest (length $\pi-4\beta$) it is $\le\log B$. So
\[ \log|f(it)|\le\frac{(\pi+4\beta)\log A+(\pi-4\beta)\log B}{2\pi}=p\log A+(1-p)\log B. \]
For $t=2-\sqrt3=\tan\frac\pi{12}$, $p=\frac12+\frac16=\frac23$.</p>
<p><b>(c)</b> $f\not\equiv0$, so its zeros are isolated (@thm:isolated-zeros) and only finitely many, $a_1,\dots,a_n$ (by multiplicity), lie in $D(0,1)$; none lie on $|z|=1$, so $f\ne0$ on $1\le|z|\lt r$ for some $r\gt1$. Each $\varphi_c$ has a single simple zero at $c$, so $g=f/(\varphi_{a_1}\cdots\varphi_{a_n})$ has removable singularities at the $a_k$ (@lem:removable-singularities) and no zeros on $\{|z|\le1\}$. On $|z|=1$, $|\varphi_c|=1$, so $|g|=|f|$ satisfies the same bounds, and (b) gives $|g(it)|\le A^pB^{1-p}$. Inside, $|\varphi_{a_k}(it)|\lt1$ (@lem:is-an-automorphism-of-with), so $|f(it)|\le|g(it)|\le A^pB^{1-p}$.</p>
<p><b>Checks.</b> $t=0$ gives $p=\frac12$, the bound of (a). The weight $p$ is the value at $it$ of the harmonic function that is $1$ on the upper and $0$ on the lower half circle (@ex:pf4-a-dirichlet-problem-by-conformal-map computes it at $i/2$).</p>
<p><b>Common mistakes.</b> Taking $\log|f|$ where $f$ may vanish. Assuming $\varphi_a$ keeps the upper half circle in place: it sends $\pm1$ to $e^{i(\pi-2\beta)}$ and $e^{2i\beta}$. Swapping the two arc lengths. In (c), dividing by $z-a_k$, whose modulus is not $1$ on the circle.</p>
<p><b>Same skill.</b> @ex:bounds-from-an-arc; @ex:pf4-a-dirichlet-problem-by-conformal-map; Qual 2023-01, Problem 3; Qual 2026-05, Problem 2.</p>
</details>
