---
label: ex:periodic-entire-functions-factor-through-exp
source: Homework 4, Problem 7(a)
title: periodic entire functions factor through $e^{2\pi iz}$
placement: n9
order: 2
---
Let $f$ be an entire function with $f(z+1)=f(z)$ for all $z\in\mathbb C$. Show that there is a holomorphic function $g$ on $\mathbb C\setminus\{0\}$ such that $f(z)=g(e^{2\pi iz})$ for all $z\in\mathbb C$.
<details class="sol"><summary>Hint</summary>
Put $g(w):=f(z)$ for any $z$ with $e^{2\pi iz}=w$, and check that this does not depend on the choice of $z$. For holomorphy, $E(z):=e^{2\pi iz}$ has $E'\ne0$, so near each point it has a holomorphic inverse (@cor:local-injectivity and @thm:inverse), and $g=f\circ E^{-1}$ there.
</details>
<details class="sol"><summary>Solution</summary>
Let $E(z):=e^{2\pi iz}$. With $z=x+iy$, $E(z)=e^{-2\pi y}e^{2\pi ix}$, so $|E(z)|=e^{-2\pi y}$.
<ol>
<li><em>$E$ maps onto $\mathbb C\setminus\{0\}$.</em> $E$ never vanishes. A point $w=re^{i\theta}$ with $r\gt0$ is $E(z)$ for $z=\frac{\theta}{2\pi}-\frac{i\log r}{2\pi}$.</li>
<li><em>Well defined.</em> $E(\zeta)=1$ exactly when $\zeta\in\mathbb Z$: $|E(\zeta)|=1$ forces $\operatorname{Im}\zeta=0$, and then $\cos2\pi\zeta=1$ forces $\zeta\in\mathbb Z$. So $E(z)=E(z')$ gives $E(z-z')=1$ and $z-z'=k\in\mathbb Z$. By induction on $|k|$ (using $f(z+1)=f(z)$, and $f(z-1)=f(z)$, which is the same identity at $z-1$), $f(z)=f(z')$. So $g(w):=f(z)$ for any $z$ with $E(z)=w$ defines $g$ on $\mathbb C\setminus\{0\}$, and $f=g\circ E$.</li>
<li><em>Holomorphic.</em> Let $w_0\ne0$ and choose $z_0$ with $E(z_0)=w_0$. $E$ is entire and not constant, and $E'(z_0)=2\pi i\,E(z_0)\ne0$. By @cor:local-injectivity, $E$ is injective on some disk $D$ about $z_0$. By @thm:inverse, $V:=E(D)$ is open, it contains $w_0$, and $L:=(E|_D)^{-1}$ is holomorphic on $V$. For $w\in V$, $E(L(w))=w$, so $g(w)=f(L(w))$ by step 2. So on $V$, $g=f\circ L$ is a composition of holomorphic functions (chain rule). As $w_0$ was arbitrary, $g$ is holomorphic on $\mathbb C\setminus\{0\}$.</li>
</ol>
<p>Here $L$ is a branch of $\frac1{2\pi i}\log w$ on $V$. On a simply connected set such branches also come from @cor:logarithms-and-square-roots (Lecture 14), but the local inverse is all that is needed.</p>
</details>
