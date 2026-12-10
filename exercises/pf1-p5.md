---
label: ex:pf1-iterating-a-self-map-of-the-disk
source: Practice final 1, Problem 5
title: iterating a self-map of the disk
placement: n14
order: 40
---
Let $f:D(0,1)\to D(0,1)$ be holomorphic with $f(0)=0$, not of the form $\lambda z$ with $|\lambda|=1$. (a) Show that $|f(z)|\lt|z|$ for $z\ne0$ and $|f'(0)|\lt1$. (b) Fix $0\lt r\lt1$. Show that there is $c\lt1$ with $|f(z)|\le c|z|$ for $|z|\le r$. (c) Let $f_1=f$ and $f_{k+1}=f\circ f_k$. Show that $f_k(z)\to0$ for every $z\in D(0,1)$.
<details class="sol"><summary>Hint</summary>
(Official hint for (b).) $g(z)=f(z)/z$ for $z\ne0$, $g(0)=f'(0)$, is holomorphic on the disk, and a continuous function on $\{|z|\le r\}$ attains its maximum.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> $f(0)=0$ and $f$ maps the disk into itself: the Schwarz lemma. "Not a rotation" means the equality cases are excluded, so the inequalities are strict. Compactness then turns "strictly less than $1$" into "at most a fixed $c\lt1$".</p>
<p><b>(a)</b> By @thm:schwarz-lemma, $|f(z)|\le|z|$ and $|f'(0)|\le1$, and equality at one $z_0\ne0$, or $|f'(0)|=1$, would make $f$ a rotation. So both inequalities are strict.</p>
<p><b>(b)</b> $g$ is holomorphic on $0\lt|z|\lt1$ and bounded near $0$ (it tends to $f'(0)$), so it is holomorphic on $D(0,1)$ by @lem:removable-singularities. By (a), $|g(z)|=|f(z)|/|z|\lt1$ for $z\ne0$ and $|g(0)|=|f'(0)|\lt1$. The function $|g|$ is continuous on the [compact](apx:C5) set $\{|z|\le r\}$, so it attains a maximum $c$, and $c\lt1$. Hence $|f(z)|=|z||g(z)|\le c|z|$ there.</p>
<p><b>(c)</b> Fix $z$ and choose $r$ with $0\lt r\lt1$ and $|z|\le r$, and $c$ as in (b). If $|w|\le r$, then $|f(w)|\le c|w|\le r$, so $f$ maps $\{|w|\le r\}$ into itself. By induction, $|f_k(z)|\le c^k|z|$, which tends to $0$ because $c\lt1$.</p>
<p><b>Why.</b> (a) alone gives $|f_k(z)|$ decreasing, but not to $0$: the ratio could approach $1$. (b) gives a uniform ratio $c$ on the smaller disk, and (c) checks that the iterates stay in it.</p>
<p><b>Common mistakes.</b> Taking $c=\sup_{D(0,1)}|g|$, which may equal $1$. Not checking that the iterates stay in $\{|w|\le r\}$.</p>
<p><b>Same skill.</b> @ex:pf3-schwarz-pick-at-a-point; Practice midterm 1, Problem 4(b).</p>
</details>
