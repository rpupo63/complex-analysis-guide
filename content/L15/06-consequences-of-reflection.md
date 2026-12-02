---
id: q17
slide: Slide 8
title: Consequences of reflection
---

::: corollary {#cor:consequences-of-reflection name="consequences of reflection"}
Let $I=(\alpha,\beta)$, and let $f$ be holomorphic on $\mathbb H$, continuous on $\mathbb H\cup I$, and real on $I$.
<ol>
<li>Near each point of $I$, $f$ is the sum of a convergent power series with real coefficients.</li>
<li>If $f=0$ on $I$, then $f=0$ on $\mathbb H$.</li>
</ol>
:::
::: proof
Let $\Omega$ be the cut plane and $F$ the extension of $f$ (@cor:reflection-from-the-half-plane).
<ol>
<li>$F$ is holomorphic near $x\in I$, so it is the sum of its Taylor series at $x$ on a disk about $x$ (@thm:power-series, @thm:cauchys-formula-for-derivatives). Its coefficients $F^{(n)}(x)/n!$ are real. Indeed, a complex derivative can be computed along any direction, in particular along $I$, as a limit of real difference quotients of the real function $F|_I$. So $F'$ is real on $I$, and by induction so is every $F^{(n)}$.</li>
<li>$F=0$ on $I$, a set with accumulation points in $\Omega$. $\Omega$ is connected (@prop:the-cut-plane), so $F=0$ on $\Omega$ by the identity theorem (@thm:identity-theorem-l10). This is where connectedness of $\Omega$ is used.</li>
</ol>
:::

::: example {#eg:no-holomorphic-function-is-t-near-0 name="$|t|$ is not a boundary value"}
If $0\in I$, no $f$ as in @cor:consequences-of-reflection satisfies $f(t)=|t|$ for real $t$ near $0$. By part 1, $|t|$ would be the sum of a power series near $0$, hence differentiable at $0$; it is not.
:::

::: remark {#rem:zero-on-a-segment name="zero on a segment"}
Part 2 holds without assuming $f$ real on $I$ beyond $f=0$ there: $f=0$ on $I$ already makes $f$ real on $I$. So a function holomorphic on $\mathbb H$, continuous up to a real segment and $0$ on it, is $0$. Compare the identity theorem, which needs the zeros to accumulate inside the domain; here they lie on the boundary.
:::
