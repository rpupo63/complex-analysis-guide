---
label: ex:entire-functions-below-sine
source: Homework 4, Problem 3
title: entire functions with $|f|\le|\sin z|$
placement: n16
order: 5
---
Find all entire functions $f$ such that $|f(z)|\le|\sin z|$ for all $z\in\mathbb C$.
<details class="sol"><summary>Hint</summary>
Show that $f/\sin$ extends to a bounded entire function, then apply Liouville's theorem (@thm:liouville).
</details>
<details class="sol"><summary>Solution</summary>
<p><b>Answer.</b> $f=c\sin z$ with $c\in\mathbb C$, $|c|\le1$. These satisfy the inequality, since $|c\sin z|=|c|\,|\sin z|\le|\sin z|$.</p>
<ol>
<li><em>The zeros of $\sin$.</em> Euler's product (@thm:euler, applied at $z/\pi$) gives $\sin z=z\prod_{n\ge1}\big(1-\frac{z^2}{n^2\pi^2}\big)$, so $\sin z=0$ exactly for $z\in\pi\mathbb Z$. Each zero $k\pi$ has a punctured disk $0\lt|z-k\pi|\lt\pi$ free of other zeros.</li>
<li><em>The quotient.</em> On $\mathbb C\setminus\pi\mathbb Z$, $g:=f/\sin$ is holomorphic, and $|g|\le1$ by the hypothesis.</li>
<li><em>Removable singularities.</em> Near each $k\pi$, $g$ is holomorphic on the punctured disk $0\lt|z-k\pi|\lt\pi$ and bounded by $1$, so it extends holomorphically across $k\pi$ (@lem:removable-singularities). Doing this at every $k$ gives an entire function, still called $g$. It satisfies $|g|\le1$ everywhere, because $g$ is continuous and $|g|\le1$ on the dense set $\mathbb C\setminus\pi\mathbb Z$.</li>
<li><em>Liouville.</em> $g$ is a bounded entire function, so by @thm:liouville it is a constant $c$, and $|c|\le1$. Hence $f=c\sin z$ on $\mathbb C\setminus\pi\mathbb Z$. At $k\pi$ both sides are $0$, because the hypothesis gives $|f(k\pi)|\le|\sin k\pi|=0$. So $f=c\sin z$ on all of $\mathbb C$.</li>
</ol>
</details>
