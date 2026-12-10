---
label: ex:pf3-modulus-one-on-the-circle
source: Practice final 3, Problem 4
title: modulus one on the circle
placement: n7
order: 50
---
Let $f$ be holomorphic on an open set containing $\{|z|\le1\}$, not constant, with $|f(z)|=1$ whenever $|z|=1$. (a) Show that $f$ has at least one zero in $D(0,1)$. (b) Show that $f(D(0,1))=D(0,1)$.
<details class="sol"><summary>Hint</summary>
(a) If not, apply maximum modulus to $f$ and to $1/f$. (b) For $|w|\lt1$, compare $f$ and $f-w$ on the unit circle.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> "$|f|=1$ on the circle" invites maximum modulus for $f$ <em>and</em> for $1/f$. "$f$ takes every value $w$" is a zero count for $f-w$: Rouché.</p>
<p><b>(a)</b> Suppose $f$ has no zero in $D(0,1)$. With $|f|=1$ on the circle, $f$ has no zero on the closed disk. The zero set $Z$ of $f$ is closed, so if $U$ is the open set where $f$ is holomorphic, $U\setminus Z$ is open, contains the closed disk, and $1/f$ is holomorphic there. By @lem:maximum-modulus applied to $f$ and to $1/f$, for $|z|\le1$ we get $|f(z)|\le1$ and $1/|f(z)|\le1$. So $|f|\equiv1$ on $D(0,1)$. By @thm:open-mapping, $f(D(0,1))$ is open, but it lies in the unit circle, which contains no open disk. Contradiction.</p>
<p><b>(b)</b> <em>Inclusion $\subseteq$.</em> By @lem:maximum-modulus, $|f|\le1$ on $D(0,1)$. By @thm:open-mapping, $f(D(0,1))$ is open, and an open subset of the closed disk lies in the open disk.<br>
<em>Inclusion $\supseteq$.</em> Fix $|w|\lt1$. On $|z|=1$, $|f-(f-w)|=|w|\lt1=|f|$. By @thm:rouche, $f-w$ has as many zeros in $D(0,1)$ as $f$, and $f$ has at least one by (a). So $f(z)=w$ for some $z\in D(0,1)$.</p>
<p><b>Why.</b> (a) is the minimum modulus principle: a nonvanishing holomorphic function has its minimum modulus on the boundary, since $\min|f|=1/\max|1/f|$. These $f$ are the finite Blaschke products (@ex:modulus-one-on-the-circle), so (b) says each non-constant one maps the disk onto itself.</p>
<p><b>Common mistakes.</b> Using $1/f$ before showing $f\ne0$ on a neighbourhood of the closed disk. Stopping at $|f|\equiv1$ without the step "constant modulus implies constant".</p>
<p><b>Same skill.</b> Practice final 1, Problem 4; Homework 3, Problem 6; Homework 4, Problem 4.</p>
</details>
