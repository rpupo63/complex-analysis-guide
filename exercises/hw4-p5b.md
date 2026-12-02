---
label: ex:polynomial-solutions-of-f2-plus-g2
source: Homework 4, Problem 5(b)
title: polynomial solutions of $f^2+g^2=1$
placement: p4
order: 3
---
In @ex:cosine-and-sine-parametrize-the-circle, show that if $f$ and $g$ are polynomials, then both are constant.
<details class="sol"><summary>Hint</summary>
$f+ig$ is a polynomial with no zeros.
</details>
<details class="sol"><summary>Solution</summary>
$f+ig$ is a polynomial, and it has no zeros since $(f+ig)(f-ig)=1$. By the fundamental theorem of algebra (@cor:fundamental-theorem-of-algebra) it is constant, say $c\ne0$. Then $f-ig=1/c$ is constant too, and so are $f=\frac{(f+ig)+(f-ig)}2$ and $g=\frac{(f+ig)-(f-ig)}{2i}$.
<p>In the language of (a): $e^{ih}$ is a polynomial only if $h$ is constant, so the non-constant solutions $\cos h,\sin h$ are never polynomials.</p>
</details>
