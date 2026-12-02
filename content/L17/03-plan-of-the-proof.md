---
id: y3
slide: Slide 4
title: Plan of the proof
---

<p><b>Three tools.</b></p>
<ol>
<li><em>The Mellin transform</em> $F_h(z):=\int_0^1t^zh(t)\,dt$ (@def:mellin-transform). For real $\lambda$, $h\perp t^\lambda$ if and only if $F_h(\lambda)=0$.</li>
<li><em>The Blaschke condition</em> (@cor:blaschke-half-plane). If $\sum_n1/\lambda_n=\infty$, a bounded holomorphic function on a half-plane that vanishes at every $\lambda_n$ is $0$.</li>
<li><em>Mellin inversion</em> (@thm:mellin-inversion): a function is recovered from its Mellin transform.</li>
</ol>
<p><b>Proof of "if"</b> (when $\sum_n1/\lambda_n=\infty$). By tools 1 and 2, only $h=0$ is orthogonal to every $t^{\lambda_n}$. This gives density in $L^2[0,1]$; integrating gives uniform density.</p>
<p><b>Proof of "only if"</b> (when $\sum_n1/\lambda_n\lt\infty$). An explicit bounded function $B\not\equiv0$ vanishes at $0$ and at every $\lambda_n$. By tool 3 it is the Mellin transform of a function $g$, which is then orthogonal to $M$, and this keeps $M$ away from some $x^m$.</p>
