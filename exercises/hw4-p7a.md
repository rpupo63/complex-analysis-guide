---
label: ex:periodic-entire-functions-factor-through-exp
source: Homework 4, Problem 7(a)
title: periodic entire functions factor through $e^{2\pi iz}$
placement: p4
order: 4
---
Let $f$ be an entire function with $f(z+1)=f(z)$ for all $z\in\mathbb C$. Show that there is a holomorphic function $g$ on $\mathbb C\setminus\{0\}$ such that $f(z)=g(e^{2\pi iz})$ for all $z\in\mathbb C$.
<details class="sol"><summary>Hint</summary>
Put $g(w):=f(z)$ for any $z$ with $e^{2\pi iz}=w$. Check that this does not depend on the choice of $z$, and use a local logarithm for holomorphy.
</details>
<details class="sol"><summary>Solution</summary>
<ol>
<li><em>Well defined.</em> Every $w\ne0$ is $e^{2\pi iz}$ for some $z$ (take a logarithm of $w$, [E.3](apx:E3)). If $e^{2\pi iz}=e^{2\pi iz'}$, then $e^{2\pi i(z-z')}=1$, so $z-z'=k\in\mathbb Z$. By induction on $|k|$ (using $f(z+1)=f(z)$, and $f(z-1)=f(z)$ by the same identity at $z-1$), $f(z)=f(z')$. So $g(w):=f(z)$ is well defined on $\mathbb C\setminus\{0\}$, and $f(z)=g(e^{2\pi iz})$.</li>
<li><em>Holomorphic.</em> Let $w_0\ne0$. The disk $U:=D(w_0,|w_0|)$ does not contain $0$ and is simply connected, so by @cor:logarithms-and-square-roots there is $L$ holomorphic on $U$ with $e^{L(w)}=w$. Then $e^{2\pi i\cdot L(w)/(2\pi i)}=w$, so $g(w)=f\big(L(w)/(2\pi i)\big)$ on $U$, a composition of holomorphic functions.</li>
</ol>
</details>
