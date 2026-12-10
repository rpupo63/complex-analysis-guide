---
label: ex:pf7-square-integrable-singularities-and-square-roots
source: Practice final 7, Problem 5
title: square-integrable singularities and square roots
placement: p4
order: 57
---
Let $D^*=\{0\lt|z|\lt1\}$ and $f$ holomorphic on $D^*$, with [Laurent expansion](apx:E5) $f(z)=\sum_{m\in\mathbb Z}c_mz^m$, uniformly convergent on each circle $|z|=r$, $0\lt r\lt1$. (a) Show that $|c_m|^2r^{2m}\le\frac1{2\pi}\int_0^{2\pi}|f(re^{i\theta})|^2\,d\theta$ for every integer $m$ and $0\lt r\lt1$. (b) Show that if $\iint_{D^*}|f(x+iy)|^2\,dx\,dy\lt\infty$, then $0$ is a removable singularity of $f$. (c) (i) Show that there is no holomorphic $g$ on $\mathbb C\setminus\{0\}$ with $g(z)^2=z$. (ii) Let $\Omega=\mathbb C\setminus[-1,1]$. Show that there is a holomorphic $G$ on $\Omega$ with $G(z)^2=z^2-1$.
<details class="sol"><summary>Hint</summary>
(a) $c_mr^m$ is the $m$-th Fourier coefficient of $\theta\mapsto f(re^{i\theta})$. (b) Integrate (a) against $r\,dr$; $\int_\varepsilon^{1/2}dr/r=\log\frac1{2\varepsilon}$. (c)(i) $|g|^2=|z|$ is bounded near $0$. (ii) For $z\in\Omega$, $\frac{z-1}{z+1}\notin(-\infty,0]$, and $z^2-1=(z+1)^2\frac{z-1}{z+1}$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> An integral bound near an isolated singularity, not a pointwise one. Laurent coefficients are circle averages, and an area integral is a stack of circle averages. For square roots, ask where the obstruction lives: at a zero of odd order, or around a hole.</p>
<p><b>(a)</b> On $|z|=r$, $f(re^{i\theta})e^{-im\theta}=\sum_nc_nr^ne^{i(n-m)\theta}$ converges uniformly in $\theta$, so it can be integrated term by term ([A.17](apx:A17)). Since $\int_0^{2\pi}e^{i(n-m)\theta}d\theta=2\pi$ if $n=m$ and $0$ otherwise, $c_mr^m=\frac1{2\pi}\int_0^{2\pi}f(re^{i\theta})e^{-im\theta}\,d\theta$. The [Cauchy–Schwarz inequality](apx:A12) gives $|c_m|^2r^{2m}\le\frac1{2\pi}\int_0^{2\pi}|f(re^{i\theta})|^2d\theta$.</p>
<p><b>(b)</b> Let $I$ be the integral, $m\le-1$, $0\lt\varepsilon\lt\frac12$. In [polar coordinates](apx:A8), and by (a),
\[ I\ge\int_\varepsilon^{1/2}\Bigl(\int_0^{2\pi}|f(re^{i\theta})|^2d\theta\Bigr)r\,dr\ge2\pi|c_m|^2\int_\varepsilon^{1/2}r^{2m+1}dr\ge2\pi|c_m|^2\log\frac1{2\varepsilon}, \]
since $r^{2m+1}\ge r^{-1}$ for $r\lt1$. Letting $\varepsilon\to0$ forces $c_m=0$. So $f=\sum_{m\ge0}c_mz^m$ on $D^*$. This [power series](apx:A19) converges on $D^*$, so its radius is $\ge1$ and its sum is holomorphic on $D(0,1)$; it is bounded near $0$, and @lem:removable-singularities applies.</p>
<p><b>(c)(i)</b> If $g^2=z$, then $|g|=|z|^{1/2}\le1$ on $D^*$, so $g$ extends holomorphically to $D(0,1)$ (@lem:removable-singularities), with $g(0)^2=0$. By @thm:power-series, $g(z)=z\,k(z)$ with $k$ holomorphic on $D(0,1)$. Then $z=z^2k(z)^2$, so $1=z\,k(z)^2\to0$ as $z\to0$: a contradiction.</p>
<p><b>(c)(ii)</b> Let $\phi(z)=\frac{z-1}{z+1}$, holomorphic on $\Omega$. If $\phi(z)=-t$ with $t\ge0$, then $z=\frac{1-t}{1+t}\in(-1,1]$; so $\phi(\Omega)\subseteq\Omega_0:=\mathbb C\setminus(-\infty,0]$. $\Omega_0$ is simply connected (@def:simply-connected), and $w\ne0$ on it, so @cor:logarithms-and-square-roots gives $s$ holomorphic on $\Omega_0$ with $s(w)^2=w$ (the [principal root](apx:C8)). Put $G(z)=(z+1)\,s(\phi(z))$. Then $G^2=(z+1)^2\frac{z-1}{z+1}=z^2-1$.</p>
<p><b>Common mistakes.</b> Integrating the Laurent series term by term without uniform convergence. Concluding (c)(i) from the discontinuity of the principal root only: that rules out one root, not all. Applying @cor:logarithms-and-square-roots on $\Omega$ itself, which is not simply connected. Forgetting to check that $\phi$ avoids the cut.</p>
<p><b>Same skill.</b> @ex:square-root-of-cosine; @ex:cosine-and-sine-parametrize-the-circle; @lem:a-map-into-the-disk (a square root of $z-a$); Qual 2018-09, Problem 3; Qual 2020-09, Problem 3.</p>
</details>
