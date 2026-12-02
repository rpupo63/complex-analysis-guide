---
id: z6
slide: Slide 7
title: 'Step 2: the shape $F=\cosh^2H$'
toc: 'Step 2: the shape F = cosh² H'
---

::: lemma {#lem:picard-cosh-squared name="$F=\cosh^2H$"}
Let $F$ be entire and omit $0$ and $1$. Then $F=\cosh^2H$ for an entire function $H$.
:::

<p><b>Idea.</b> If $P=\cosh H$, then $Q:=\sinh H$ satisfies $Q^2=P^2-1$, and $e^H=P+Q$, $e^{-H}=P-Q$. So given $P$ with $P^2=F$, look for $Q$ with $Q^2=F-1$ and take a logarithm of $P-Q$.</p>

::: proof
$F$ and $F-1$ have no zeros, so they have entire square roots (@cor:logarithms-and-square-roots): $P^2=F$ and $Q^2=F-1$. Then
\[ (P-Q)(P+Q)=P^2-Q^2=1, \]
so $P-Q$ has no zeros, and $P-Q=e^H$ with $H$ entire (@cor:logarithms-and-square-roots). Then $P+Q=e^{-H}$, and adding, $P=\frac{e^H+e^{-H}}2=\cosh H$. So $F=P^2=\cosh^2H$.
:::
