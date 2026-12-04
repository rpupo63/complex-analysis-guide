---
label: ex:two-zeros-at-plus-minus-one-half
source: Homework 4, Problem 9
title: two zeros at $\pm\frac12$
placement: n14
order: 4
---
Let $f:D\to D$ be holomorphic with $f(1/2)=f(-1/2)=0$. Show that $|f(0)|\le1/4$, and find all such $f$ for which equality holds.
<details class="sol"><summary>Hint</summary>
Move each zero to the origin with $\varphi_{\pm1/2}$ (@lem:is-an-automorphism-of-with) and apply the Schwarz lemma (@thm:schwarz-lemma). The first application gives $|f|\le|\varphi_{1/2}|$, so $f/\varphi_{1/2}$ is again a self-map of the disk, and it vanishes at $-\frac12$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>Answer.</b> $|f(0)|\le\frac14$, with equality exactly for $f=c\,\varphi_{1/2}\varphi_{-1/2}$, that is $f(z)=c\,\dfrac{4z^2-1}{4-z^2}$, $|c|=1$.</p>
<p>Write $\varphi_a(z)=\frac{a-z}{1-\bar az}$ (@def:automorphism-varphi-a). By @lem:is-an-automorphism-of-with, $\varphi_a$ maps $D$ onto $D$, $\varphi_a(0)=a$, $\varphi_a(a)=0$, and $\varphi_a\circ\varphi_a=\mathrm{id}$.</p>
<ol>
<li><em>Schwarz at $\frac12$.</em> Let $F:=f\circ\varphi_{1/2}$. It is holomorphic on $D$, $|F|\lt1$, and $F(0)=f(\frac12)=0$. By @thm:schwarz-lemma, $|F(w)|\le|w|$. Put $w=\varphi_{1/2}(z)$; since $\varphi_{1/2}\circ\varphi_{1/2}=\mathrm{id}$, this reads
\[ |f(z)|\le|\varphi_{1/2}(z)|\qquad(z\in D). \]</li>
<li><em>Divide out the first zero.</em> $\varphi_{1/2}$ vanishes on $D$ only at $\frac12$, so $f_1:=f/\varphi_{1/2}$ is holomorphic on $D\setminus\{\frac12\}$ with $|f_1|\le1$ there, by step 1. Being bounded near $\frac12$, it extends holomorphically to $D$ (@lem:removable-singularities), still with $|f_1|\le1$.</li>
<li><em>$f_1$ maps into $D$ and vanishes at $-\frac12$.</em> $\varphi_{1/2}(-\frac12)=\frac{1}{1+1/4}=\frac45\ne0$, so $f_1(-\frac12)=f(-\frac12)/\frac45=0$. Hence $f_1$ is not a constant of modulus $1$, so $|f_1|$ never reaches its supremum $1$ inside $D$ (@rem:maximum-modulus-again): $|f_1|\lt1$ on $D$.</li>
<li><em>Schwarz at $-\frac12$.</em> Let $G:=f_1\circ\varphi_{-1/2}$. It is holomorphic on $D$, $|G|\lt1$, and $G(0)=f_1(-\frac12)=0$. By @thm:schwarz-lemma, $|G(w)|\le|w|$. At $w=-\frac12$, where $\varphi_{-1/2}(-\frac12)=0$:
\[ |f_1(0)|=|G(-\tfrac12)|\le\tfrac12. \]</li>
<li><em>The bound.</em> $f=\varphi_{1/2}f_1$ and $\varphi_{1/2}(0)=\frac12$, so $|f(0)|=\frac12|f_1(0)|\le\frac14$.</li>
<li><em>Equality.</em> If $|f(0)|=\frac14$, then $|G(-\frac12)|=\frac12=|-\frac12|$ at the point $-\frac12\ne0$. The equality case of @thm:schwarz-lemma gives $G(w)=cw$ with $|c|=1$. Put $w=\varphi_{-1/2}(z)$: $f_1=c\,\varphi_{-1/2}$, so $f=c\,\varphi_{1/2}\varphi_{-1/2}$. Explicitly,
\[ \varphi_{1/2}(z)\,\varphi_{-1/2}(z)=\frac{(\frac12-z)(-\frac12-z)}{(1-\frac z2)(1+\frac z2)}=\frac{z^2-\frac14}{1-\frac{z^2}4}=\frac{4z^2-1}{4-z^2}. \]
Conversely, $f=c\,\varphi_{1/2}\varphi_{-1/2}$ maps $D$ into $D$ (each factor has modulus $\lt1$ there, by @lem:is-an-automorphism-of-with), vanishes at $\pm\frac12$, and $|f(0)|=\frac12\cdot\frac12=\frac14$.</li>
</ol>
</details>
