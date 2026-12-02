---
id: D8
title: $L^2[0,1]$, orthogonality and the projection theorem
status:
- defined
- cited
---
<p>$L^2[0,1]$ is the space of real square-integrable functions on $[0,1]$ (the one-dimensional version of [D.2](apx:D2)), with inner product $\langle h_1,h_2\rangle=\int_0^1h_1h_2\,dt$ and norm $\|h\|=\langle h,h\rangle^{1/2}$. It is complete ([D.3](apx:D3)). $h$ is <em>orthogonal</em> to $u$, written $h\perp u$, if $\langle h,u\rangle=0$.</p>
<div class="env"><span class="hd">Projection theorem (cited).</span> If $V$ is a closed subspace of $L^2[0,1]$, every $h$ is uniquely $h=v+w$ with $v\in V$ and $w\perp V$. Consequently, a subspace $V$ is dense if and only if $0$ is the only element orthogonal to all of $V$: apply the theorem to the closure of $V$.</div>
<div class="env"><span class="hd">Density of continuous functions (cited).</span> $C[0,1]$ is dense in $L^2[0,1]$. Since $\|u\|\le\|u\|_\infty$ and the polynomials are uniformly dense in $C[0,1]$ ([A.18](apx:A18)), the polynomials are dense in $L^2[0,1]$.</div>
<p>Used in Lecture 17 (@prop:muntz-density-in-l2).</p>
<p class="ext">Further reading: <a href="https://en.wikipedia.org/wiki/Hilbert_projection_theorem" target="_blank" rel="noopener">Hilbert projection theorem</a></p>
