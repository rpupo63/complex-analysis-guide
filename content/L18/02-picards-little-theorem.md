---
id: z2
slide: Slide 3
title: Picard's little theorem
---

::: motivation
<p>@prop:omitting-a-disk-or-a-ray shows that omitting a disk or a ray forces an entire function to be constant. The exponential omits one point and is not constant. The question left open is whether omitting two points is already enough.</p>
:::

::: theorem {#thm:picard-little name="Picard's little theorem; Picard 1879"}
A non-constant entire function takes every complex value, with at most one exception.
:::

<p><b>Equivalent form.</b> An entire function that omits $0$ and $1$ is constant. Indeed, if a non-constant entire $f$ omits $\alpha\ne\beta$, then $\frac{f-\alpha}{\beta-\alpha}$ is non-constant and omits $0$ and $1$. The proof is in @sec:z5, after Bloch's theorem.</p>

::: plain
<p>An entire function that is not constant misses at most one value. Missing two values forces it to be constant. The exponential function shows that one value can be missed.</p>
:::

::: example {#eg:picard-examples name="examples"}
<ul>
<li>$e^z$ omits only $0$: every $w\ne0$ is $e^{\log w}$. One exception can occur.</li>
<li>A polynomial $p$ of degree $d\ge1$ takes every value $w$, as $p-w$ has a root (@cor:fundamental-theorem-of-algebra).</li>
<li>$\sin z$ takes every value $w$. With $s:=e^{iz}$, the equation $\sin z=\frac{s-s^{-1}}{2i}=w$ becomes $s^2-2iws-1=0$. Its roots are non-zero (their product is $-1$), so $e^{iz}=s$ can be solved with a logarithm. For $\cos z=w$, use $s^2-2ws+1=0$ (product $1$).</li>
</ul>
:::
