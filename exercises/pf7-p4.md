---
label: ex:pf7-reflection-in-the-unit-circle-and-gluing
source: Practice final 7, Problem 4
title: reflection in the unit circle, Liouville, and gluing
placement: q17
order: 57
---
<p>Let $\mathbb H=\{\operatorname{Im}z\gt0\}$ and $L=\{\operatorname{Im}z\lt0\}$. Let $f$ be holomorphic on $\mathbb H$, continuous on $\mathbb H\cup\mathbb R$, with $|f(x)|=1$ for every real $x$.</p>
<p>(a) Assume $f$ has no zeros in $\mathbb H$. Show that $f$ extends to an entire $F$ with $F(\bar z)\overline{F(z)}=1$ for all $z\in\mathbb C$, and that $F$ has no zeros.</p>
<p>(b) Assume the zeros of $f$ in $\mathbb H$ are exactly $a_1,\dots,a_n$ (with multiplicity) and $|f(z)|\to1$ as $|z|\to\infty$ in $\mathbb H$. Show that $f(z)=c\prod_{k=1}^n\frac{z-a_k}{z-\bar a_k}$ with $|c|=1$. Find $f$ if its only zero is a simple zero at $2i$ and $f(0)=1$, and compute $f(i)$.</p>
<p>(c) (Gluing.) Let $f$ be as in (a), and $h$ holomorphic on $L$, continuous on $L\cup\mathbb R$, with $h=f$ on $\mathbb R$. Show that $h(z)=1/\overline{f(\bar z)}$ on $L$, so that $f$ and $h$ glue to an entire function.</p>
<details class="sol"><summary>Hint</summary>
(a) Reflection in a circle. (b) Divide $f$ by the product, apply (a), and bound the extension on $L$ by the mirror formula; then Liouville. (c) $\overline{h(\bar z)-F(\bar z)}$ is holomorphic on $\mathbb H$ and $0$ on $\mathbb R$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> $|f|=1$ on $\mathbb R$ means the boundary values lie on a circle, so $f$ reflects across $\mathbb R$ by $F(\bar z)=1/\overline{F(z)}$. Once the function is entire, Liouville determines it. Two pieces that agree on $\mathbb R$ coincide by the uniqueness half of reflection.</p>
<p><b>(a)</b> By @cor:reflection-in-a-circle (with $\Omega=\mathbb C$, $I=\mathbb R$, circle $|w|=1$), $f$ extends to $F$ holomorphic on $\mathbb C$ except for poles at the points $\bar z$ with $f(z)=0$, $z\in\mathbb H$; there are none, so $F$ is entire, and $F(\bar z)\overline{F(z)}=1$ for $z\in\mathbb H$. For $z\in L$ apply this to $\bar z$ and conjugate; for real $x$ it is $|f(x)|^2=1$. A zero $z_0$ of $F$ would give $F(\bar z_0)\overline{F(z_0)}=0\ne1$.</p>
<p><b>(b)</b> Let $B(z)=\prod_k\frac{z-a_k}{z-\bar a_k}$: holomorphic on $\mathbb C\setminus\{\bar a_k\}\supseteq\mathbb H\cup\mathbb R$, $|B(x)|=1$ on $\mathbb R$ (since $x-\bar a_k=\overline{x-a_k}$), $|B(z)|\to1$ at $\infty$, zeros exactly the $a_k$. At a common zero $a$ of order $m$, $f=(z-a)^mf_1$ and $B=(z-a)^mB_1$ with $f_1(a),B_1(a)\ne0$ (@thm:power-series), so $g=f/B$ has a removable singularity at $a$ (@lem:removable-singularities) with $g(a)\ne0$. Thus $g$ is holomorphic and zero-free on $\mathbb H$, continuous on $\mathbb H\cup\mathbb R$, $|g|=1$ on $\mathbb R$, and by (a) it extends to an entire $G$ with $G(\bar z)\overline{G(z)}=1$. Choose $R$ with $\frac12\le|g|\le2$ on $\mathbb H\cup\mathbb R$ outside $|z|\le R$; on the [compact](apx:C5) set $\{\operatorname{Im}z\ge0,|z|\le R\}$ the continuous zero-free $g$ has $0\lt m\le|g|\le M$. So $m'\le|G|\le M'$ on $\mathbb H\cup\mathbb R$, and $|G(z)|=1/|G(\bar z)|\le1/m'$ on $L$. By @thm:liouville, $G\equiv c$, with $|c|=|g(0)|=1$, so $f=cB$. Example: $f=c\frac{z-2i}{z+2i}$, $f(0)=-c=1$, so $f(z)=\frac{2i-z}{2i+z}$ and $f(i)=\frac13$.</p>
<p><b>(c)</b> Put $k(z)=\overline{h(\bar z)-F(\bar z)}$ for $z\in\mathbb H\cup\mathbb R$. Its difference quotients are conjugates of those of $h-F$ at $\bar z$ (step 1 of @thm:schwarz-reflection), so $k$ is holomorphic on $\mathbb H$; it is continuous on $\mathbb H\cup\mathbb R$ and $k(x)=\overline{h(x)-f(x)}=0$. By @rem:zero-on-a-segment (part 2 of @cor:consequences-of-reflection), $k\equiv0$. So $h=F=1/\overline{f(\bar z)}$ on $L$, and the glued function is $F$, which is entire.</p>
<p><b>Why the hypothesis at $\infty$.</b> $f(z)=e^{iz}$ has $|f|=1$ on $\mathbb R$ and no zeros, but $|f(iy)|=e^{-y}\to0$, and it is not constant.</p>
<p><b>Common mistakes.</b> Extending by $\overline{f(\bar z)}$, the formula for real boundary values. Forgetting that a zero of $f$ at $a$ becomes a pole at $\bar a$. Bounding $G$ only on $\mathbb H$: the bound on $L$ needs a lower bound for $|g|$. In (c), applying the identity theorem on $L$, where the zeros of $h-F$ lie only on the boundary.</p>
<p><b>Same skill.</b> Homework 3, Problem 6 and Practice final 3, Problem 4 (the disk version); @cor:reflection-in-a-line; Qualifying exams 2022-01 P3 and 2012-01 P3.</p>
</details>
