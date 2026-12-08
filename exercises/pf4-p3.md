---
label: ex:pf4-growth-and-double-periodicity
source: Practice final 4, Problem 3
title: growth and double periodicity
placement: n16
order: 51
---
(a) Let $f$ be entire with $|f(z)|\le A+B|z|^{3/2}$ for all $z$. Show that $f(z)=a+bz$. (b) Let $f$ be entire with $f(z+1)=f(z+i)=f(z)$ for all $z$. Show that $f$ is constant. (c) Show that there is no entire $f$ with $f(z+1)=f(z)$ and $f(z+i)=f(z)+1$.
<details class="sol"><summary>Hint</summary>
(a) Cauchy's estimate. (b) A period square is compact. (c) Look at $f'$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> Growth bound for an entire function: Cauchy's estimate on $|z|=r$, then $r\to\infty$. Two independent periods: bounded on one compact cell, so bounded, so Liouville. A relation like $f(z+i)=f(z)+1$: differentiate.</p>
<p><b>(a)</b> $f=\sum a_nz^n$ on $\mathbb C$ (@thm:power-series). By @cor:cauchys-estimate, $|a_n|\le(A+Br^{3/2})r^{-n}$ for every $r\gt0$. For $n\ge2$ the right side is $Ar^{-n}+Br^{3/2-n}\to0$. So $a_n=0$ for $n\ge2$.</p>
<p><b>(b)</b> $f$ is bounded, say by $M$, on the [compact](apx:C5) square $Q=[0,1]\times[0,1]$. Each $z$ is $q+m+ni$ with $q\in Q$, $m,n\in\mathbb Z$, and the periodicities give $f(z)=f(q)$. So $|f|\le M$ on $\mathbb C$, and $f$ is constant by @thm:liouville.</p>
<p><b>(c)</b> If $f$ existed, $f'$ would be entire with periods $1$ and $i$, hence constant $c$ by (b). Then $f=cz+d$; $f(z+1)=f(z)$ gives $c=0$, and then $f(z+i)=f(z)+1$ reads $d=d+1$.</p>
<p><b>Common mistakes.</b> Concluding degree at most $2$ in (a) by rounding $3/2$ up; all you need is $3/2-n\lt0$. Saying "periodic, so bounded" without the compact cell. In (c), trying to bound $f$ itself.</p>
<p><b>Same skill.</b> @ex:entire-functions-of-square-root-growth; @ex:periodic-entire-functions-of-bounded-type; Practice final 2, Problem 2.</p>
</details>
