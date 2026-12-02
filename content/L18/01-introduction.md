---
id: z1
slide: Slide 2
title: Introduction
---

<p>For $c\in\mathbb C$ and $r\gt0$ let $D(c,r):=\{z:|z-c|\lt r\}$, and $D:=D(0,1)$. By Liouville (@thm:liouville), a bounded entire function is constant. So an entire $f$ is constant if it omits a large enough set.</p>

::: proposition {#prop:omitting-a-disk-or-a-ray name="omitting a disk or a ray"}
Let $f$ be entire.
<ol>
<li>If $f$ omits a disk $D(c,r)$, then $f$ is constant.</li>
<li>If $f$ omits the half-line $(-\infty,0]$, then $f$ is constant.</li>
</ol>
:::
::: proof
<ol>
<li>$\frac1{f-c}$ is entire and bounded by $\frac1r$, so it is constant by @thm:liouville, and so is $f$. (This is @ex:image-of-an-entire-function-is-dense.)</li>
<li>$f$ has no zeros, so $f=q^2$ with $q$ entire (@cor:logarithms-and-square-roots; $\mathbb C$ is simply connected). If $\operatorname{Re}q(z)=0$, then $q(z)=iy$ with $y$ real and $f(z)=-y^2\le0$, which is excluded. So the continuous function $\operatorname{Re}q$ has no zeros on the connected set $\mathbb C$, hence has constant sign ([intermediate value theorem](apx:A24) along segments); replacing $q$ by $-q$, $\operatorname{Re}q\gt0$. Then $q\ne-1$ and $\big|\frac{q-1}{q+1}\big|\lt1$ ($q$ is closer to $1$ than to $-1$). So $\frac{q-1}{q+1}$ is constant by @thm:liouville; as $w\mapsto\frac{w-1}{w+1}$ is injective, $q$ is constant, and so is $f$.</li>
</ol>
:::

<p>If $f$ omits only two points, no elementary change of variables reduces this to Liouville. This lecture proves that $f$ is still constant.</p>
