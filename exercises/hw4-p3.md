---
label: ex:entire-functions-below-sine
source: Homework 4, Problem 3
title: entire functions with $|f|\le|\sin z|$
placement: n16
order: 5
---
Find all entire functions $f$ such that $|f(z)|\le|\sin z|$ for all $z\in\mathbb C$.
<details class="sol"><summary>Hint</summary>
Show that $f/\sin$ extends to a bounded entire function.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>Answer.</b> $f=c\sin z$ with $c\in\mathbb C$, $|c|\le1$. These satisfy the inequality.</p>
<ol>
<li><em>The quotient.</em> $\sin z=0$ exactly for $z\in\pi\mathbb Z$. On $\mathbb C\setminus\pi\mathbb Z$, $g:=f/\sin$ is holomorphic and $|g|\le1$.</li>
<li><em>Removable singularities.</em> Near each $k\pi$, $g$ is holomorphic on a punctured disk and bounded by $1$, so it extends holomorphically across $k\pi$ (@lem:removable-singularities). The extension is entire, and $|g|\le1$ everywhere by continuity.</li>
<li><em>Liouville.</em> By @thm:liouville, $g$ is a constant $c$, with $|c|\le1$. So $f=c\sin z$ on $\mathbb C\setminus\pi\mathbb Z$, and at $k\pi$ both sides are $0$ ($|f(k\pi)|\le|\sin k\pi|=0$).</li>
</ol>
</details>
