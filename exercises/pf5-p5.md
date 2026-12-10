---
label: ex:pf5-schwarz-on-the-half-plane-with-a-moved-point
source: Practice final 5, Problem 5
title: Schwarz on the half-plane with a moved point
placement: n14
order: 55
---
Let $\mathbb H=\{\operatorname{Im}z\gt0\}$ and $C(z)=\frac{z-i}{z+i}$, the Cayley map of @prop:cayley-map. (a) Let $a,b,c,d$ be real with $ad-bc\gt0$ and $\psi(z)=\frac{az+b}{cz+d}$. Show that $\operatorname{Im}\psi(z)=\frac{(ad-bc)\operatorname{Im}z}{|cz+d|^2}$ and that $\psi$ maps $\mathbb H$ bijectively onto $\mathbb H$. Deduce that $\rho_\theta(z)=\frac{z\cos\theta+\sin\theta}{-z\sin\theta+\cos\theta}$ ($\theta$ real) maps $\mathbb H$ bijectively onto $\mathbb H$, with $\rho_\theta(i)=i$ and $\rho_\theta'(i)=e^{2i\theta}$. (b) Let $f:\mathbb H\to\mathbb H$ be holomorphic with $f(i)=1+2i$. Show that $|f'(i)|\le2$, with equality if and only if $f=1+2\rho_\theta$ for some real $\theta$. (c) Let $f:\mathbb H\to\mathbb H$ be holomorphic with $f(i)=i$. Show that $|f(2i)-\frac54i|\le\frac34$, so $\frac12\le\operatorname{Im}f(2i)\le2$, and that both bounds are attained.
<details class="sol"><summary>Hint</summary>
(b) $g=(f-1)/2$ maps $\mathbb H$ into $\mathbb H$ and fixes $i$; apply the Schwarz lemma to $C\circ g\circ C^{-1}$. (c) Schwarz gives $|C(f(2i))|\le|C(2i)|$.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> A map $\mathbb H\to\mathbb H$ with a condition at one point. Move the point and its image to $i$ with real affine maps, then conjugate by $C$, which sends $i$ to $0$, and use @thm:schwarz-lemma.</p>
<p><b>A chain-rule fact.</b> $C'(z)=\frac{2i}{(z+i)^2}$ gives $C'(i)=\frac1{2i}$, and $(C^{-1})'(w)=\frac{2i}{(1-w)^2}$ gives $(C^{-1})'(0)=2i$. So if $\phi:\mathbb H\to\mathbb H$ is holomorphic with $\phi(i)=i$, then $h=C\circ\phi\circ C^{-1}$ maps $D(0,1)$ into $D(0,1)$ (@prop:cayley-map), $h(0)=0$, and by the chain rule
\[ h'(0)=C'(i)\,\phi'(i)\,(C^{-1})'(0)=\phi'(i). \qquad(*) \]</p>
<p><b>(a)</b> For real coefficients, $\psi(z)=\frac{(az+b)(c\bar z+d)}{|cz+d|^2}=\frac{ac|z|^2+bd+adz+bc\bar z}{|cz+d|^2}$, and $\operatorname{Im}(adz+bc\bar z)=(ad-bc)\operatorname{Im}z$. ($cz+d\ne0$ on $\mathbb H$: else $c=d=0$.) So $\psi(\mathbb H)\subseteq\mathbb H$. The inverse $\chi(w)=\frac{dw-b}{-cw+a}$ has the same form with the same determinant, so $\chi(\mathbb H)\subseteq\mathbb H$ and $\psi$ is a bijection of $\mathbb H$. For $\rho_\theta$ the determinant is $\cos^2\theta+\sin^2\theta=1$; $\rho_\theta(i)=\frac{i(\cos\theta-i\sin\theta)}{\cos\theta-i\sin\theta}=i$; and $\psi'(z)=\frac{ad-bc}{(cz+d)^2}$ gives $\rho_\theta'(i)=(\cos\theta-i\sin\theta)^{-2}=e^{2i\theta}$.</p>
<p><b>(b)</b> $g=(f-1)/2$ is holomorphic, $\operatorname{Im}g=\frac12\operatorname{Im}f\gt0$, and $g(i)=i$. With $h=C\circ g\circ C^{-1}$, $(*)$ gives $h'(0)=g'(i)=\frac12f'(i)$, and @thm:schwarz-lemma gives $|h'(0)|\le1$, so $|f'(i)|\le2$. If $f=1+2\rho_\theta$, then $f$ maps $\mathbb H$ into $\mathbb H$ by (a), $f(i)=1+2i$ and $|f'(i)|=2$. Conversely, if $|f'(i)|=2$, the equality case of @thm:schwarz-lemma gives $h(w)=e^{2i\theta}w$ for some real $\theta$. The map $h_\theta=C\circ\rho_\theta\circ C^{-1}$ also sends $D(0,1)$ into itself, fixes $0$, and has $h_\theta'(0)=e^{2i\theta}$ by $(*)$, so the same equality case gives $h_\theta(w)=e^{2i\theta}w=h(w)$. Hence $g=C^{-1}\circ h\circ C=\rho_\theta$ and $f=1+2\rho_\theta$.</p>
<p><b>(c)</b> $h=C\circ f\circ C^{-1}$ maps $D(0,1)$ into itself with $h(0)=0$, so $|h(w)|\le|w|$ (@thm:schwarz-lemma). With $C(2i)=\frac13$ this says $|C(f(2i))|\le\frac13$. For $f(2i)=u+iv$:
\[ 9\bigl(u^2+(v-1)^2\bigr)\le u^2+(v+1)^2\iff u^2+\bigl(v-\tfrac54\bigr)^2\le\tfrac9{16}. \]
So $|f(2i)-\frac54i|\le\frac34$ and $\frac12\le v\le2$. $f(z)=z$ gives $2i$; $f(z)=-1/z=\rho_{\pi/2}(z)$ fixes $i$ and gives $\frac i2$.</p>
<p><b>Checks.</b> (b) is the case $z_0=i$ of the half-plane bound $|f'(z_0)|\le\operatorname{Im}f(z_0)/\operatorname{Im}z_0$. In (c) the disk lies in $\mathbb H$ and contains $i$, the value of the constant map $f\equiv i$.</p>
<p><b>Common mistakes.</b> Applying Schwarz to $C\circ f\circ C^{-1}$ in (b), which does not fix $0$. Losing the factor $\frac12$. Proving only $\psi(\mathbb H)\subseteq\mathbb H$ in (a). In (c), taking the disk to be centred at $2i$ or at $i$.</p>
<p><b>Same skill.</b> Practice midterm 2, Problem 4(b) (@ex:schwarz-on-the-half-plane); Practice final 3, Problem 5 (@ex:pf3-schwarz-pick-at-a-point); @thm:automorphisms-of-the-disk.</p>
</details>
