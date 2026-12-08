---
label: ex:pf3-schwarz-pick-at-a-point
source: Practice final 3, Problem 5
title: Schwarz–Pick at a point
placement: n14
order: 50
---
With $\varphi_a(z)=\frac{a-z}{1-\bar az}$ as in @def:automorphism-varphi-a: (a) Let $f:D(0,1)\to D(0,1)$ be holomorphic and $a=f(0)$. Show that $|f'(0)|\le1-|a|^2$. (b) Find all holomorphic $f:D(0,1)\to D(0,1)$ with $f(0)=\frac12$ and $f'(0)=\frac34$. (c) Let $f:D(0,1)\to D(0,1)$ be holomorphic with $f(\frac12)=0$. Show that $|f'(\frac12)|\le\frac43$ and find all $f$ with equality.
<details class="sol"><summary>Hint</summary>
(a) Apply the Schwarz lemma to $\varphi_a\circ f$. (c) Apply it to $f\circ\varphi_{1/2}$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> A map of the disk with a condition at a point other than $0$. Move that point to $0$ with $\varphi_a$, apply the Schwarz lemma, move back. A condition on the value $f(0)=a$: compose on the left, $\varphi_a\circ f$. A zero $f(a)=0$: compose on the right, $f\circ\varphi_a$. Check: the composite must send $0$ to $0$.</p>
<p><b>Derivative.</b> $\varphi_a'(z)=\dfrac{-(1-\bar az)+\bar a(a-z)}{(1-\bar az)^2}=\dfrac{|a|^2-1}{(1-\bar az)^2}$, so $\varphi_a'(0)=|a|^2-1$ and $\varphi_a'(a)=-\dfrac1{1-|a|^2}$.</p>
<p><b>(a)</b> $g=\varphi_a\circ f$ maps the disk into itself and $g(0)=\varphi_a(a)=0$ (@lem:is-an-automorphism-of-with). By @thm:schwarz-lemma, $|g'(0)|\le1$. By the chain rule, $g'(0)=\varphi_a'(a)f'(0)=-f'(0)/(1-|a|^2)$. So $|f'(0)|\le1-|a|^2$.</p>
<p><b>(b)</b> With $a=\frac12$, $1-|a|^2=\frac34$, so this is the equality case: $|g'(0)|=1$, and by @thm:schwarz-lemma $g(z)=cz$ with $|c|=1$. Since $\varphi_{1/2}\circ\varphi_{1/2}=\mathrm{id}$, $f(z)=\varphi_{1/2}(cz)$. Also $c=g'(0)=-f'(0)/\frac34=-1$. So the only such map is
\[ f(z)=\varphi_{1/2}(-z)=\frac{1+2z}{2+z}. \]
Check: $f'(z)=3/(2+z)^2$, so $f'(0)=\frac34$.</p>
<p><b>(c)</b> $g=f\circ\varphi_{1/2}$ maps the disk into itself with $g(0)=f(\frac12)=0$. By the chain rule $g'(0)=f'(\frac12)\varphi_{1/2}'(0)=-\frac34f'(\frac12)$. By @thm:schwarz-lemma, $\frac34|f'(\frac12)|\le1$. Equality holds exactly when $g(z)=cz$ with $|c|=1$, so when $f=g\circ\varphi_{1/2}=c\,\varphi_{1/2}$:
\[ f(z)=c\,\frac{1-2z}{2-z},\qquad|c|=1. \]</p>
<p><b>Common mistakes.</b> Composing on the wrong side. Mixing the convention $(z-a)/(1-\bar az)$ with this course's $(a-z)/(1-\bar az)$. Evaluating $\varphi_a'$ at the wrong point ($\varphi_a'(a)$ in (a), $\varphi_a'(0)$ in (c)). Not checking that the extremal $f$ maps the disk into itself.</p>
<p><b>Same skill.</b> @ex:moving-the-zero-to-the-centre; Practice final 1, Problem 5; Homework 4, Problems 9 and 10.</p>
</details>
