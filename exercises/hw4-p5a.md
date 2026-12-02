---
label: ex:cosine-and-sine-parametrize-the-circle
source: Homework 4, Problem 5(a)
title: $f^2+g^2=1$ means $f=\cos h$, $g=\sin h$
placement: p4
order: 2
---
Let $f$ and $g$ be entire functions with $f(z)^2+g(z)^2=1$ for all $z\in\mathbb C$. Show that there is an entire function $h$ with $f=\cos h$ and $g=\sin h$.
<details class="sol"><summary>Hint</summary>
Factor $1=f^2+g^2=(f+ig)(f-ig)$, and take a logarithm of $f+ig$.
</details>
<details class="sol"><summary>Solution</summary>
<ol>
<li><em>Factor.</em> $(f+ig)(f-ig)=f^2+g^2=1$, so $f+ig$ is entire with no zeros.</li>
<li><em>A logarithm.</em> $\mathbb C$ is simply connected (@def:simply-connected), so by @cor:logarithms-and-square-roots $f+ig=e^G$ with $G$ entire. Let $h:=-iG$, so $f+ig=e^{ih}$, and $f-ig=\frac1{f+ig}=e^{-ih}$.</li>
<li><em>Solve.</em> Adding and subtracting,
\[ f=\frac{e^{ih}+e^{-ih}}2=\cos h,\qquad g=\frac{e^{ih}-e^{-ih}}{2i}=\sin h. \]</li>
</ol>
</details>
