---
label: ex:cosine-and-sine-parametrize-the-circle
source: Homework 4, Problem 5(a)
title: $f^2+g^2=1$ means $f=\cos h$, $g=\sin h$
placement: k6
order: 1
---
Let $f$ and $g$ be entire functions with $f(z)^2+g(z)^2=1$ for all $z\in\mathbb C$. Show that there is an entire function $h$ with $f=\cos h$ and $g=\sin h$.
<details class="sol"><summary>Hint</summary>
Factor $1=f^2+g^2=(f+ig)(f-ig)$. Then $f+ig$ is entire with no zeros, so @lem:no-zeros writes it as an exponential.
</details>
<details class="sol"><summary>Solution</summary>
<ol>
<li><em>Factor.</em> $(f+ig)(f-ig)=f^2+g^2=1$, so $F:=f+ig$ is entire and has no zeros.</li>
<li><em>An exponential.</em> By @lem:no-zeros, $F=e^G$ with $G$ entire. Let $h:=-iG$, which is entire. Then $f+ig=e^{ih}$, and $f-ig=\frac1{f+ig}=e^{-ih}$.</li>
<li><em>Solve.</em> Adding and subtracting the two equations,
\[ f=\frac{e^{ih}+e^{-ih}}2=\cos h,\qquad g=\frac{e^{ih}-e^{-ih}}{2i}=\sin h, \]
with $\cos$ and $\sin$ defined on $\mathbb C$ as in @eg:for-all-here-and-are.</li>
</ol>
<p>The same factorization, applied to $F$ and $F-1$, gives the shape $F=\cosh^2H$ in the proof of Picard's theorem (@lem:picard-cosh-squared, Lecture 18).</p>
</details>
