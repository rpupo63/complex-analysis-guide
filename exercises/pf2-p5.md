---
label: ex:pf2-products-and-squares-of-harmonic-functions
source: Practice final 2, Problem 5
title: squares and products of harmonic functions
placement: n2
order: 40
---
(a) Let $u:D(0,1)\to\mathbb R$ be harmonic and suppose $u^2$ is also harmonic. Show that $u$ is constant. (b) Let $f=u+iv$ be holomorphic on $D(0,1)$ with $u,v$ real. Show that $uv$ is harmonic.
<details class="sol"><summary>Hint</summary>
(Official hints.) (a) Compute $(u^2)_{xx}+(u^2)_{yy}$. (b) Look at $f^2$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> (a) A product rule for the Laplacian. (b) A product $uv$ of the parts of $f$ is, up to a factor, a part of $f^2$.</p>
<p><b>(a)</b> $(u^2)_x=2uu_x$ and $(u^2)_{xx}=2u_x^2+2uu_{xx}$; likewise in $y$. So
\[ \Delta(u^2)=2(u_x^2+u_y^2)+2u\,\Delta u=2(u_x^2+u_y^2). \]
If $u^2$ is harmonic, then $u_x=u_y=0$ on $D(0,1)$. The disk is [connected](apx:C4), so $u$ is constant (by the [mean value theorem](apx:A3) along segments).</p>
<p><b>(b)</b> $f^2=(u^2-v^2)+2iuv$ is holomorphic. The real and imaginary parts of a holomorphic function are $C^2$ (@thm:power-series) and harmonic: by @thm:cauchy-riemann they satisfy $U_x=V_y$, $U_y=-V_x$, so $U_{xx}+U_{yy}=V_{yx}-V_{xy}=0$ by [equality of mixed partials](apx:A2), and similarly for $V$. So $\operatorname{Im}f^2=2uv$ is harmonic, and so is $uv$.</p>
<p><b>Common mistakes.</b> In (a), stopping at $\nabla u=0$ without connectedness. In (b), trying to compute $\Delta(uv)$ by brute force without using the Cauchy–Riemann equations.</p>
<p><b>Same skill.</b> @ex:pf4-three-facts-about-harmonic-functions; @lem:harmonic-conjugate-on-a-disk.</p>
</details>
