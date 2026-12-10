---
label: ex:pf4-three-facts-about-harmonic-functions
source: Practice final 4, Problem 5
title: three facts about harmonic functions
placement: n16
order: 52
---
(a) Show that $u(x,y)=e^x\cos y+x^2-y^2$ is harmonic on $\mathbb C$, and find the entire $f$ with $\operatorname{Re}f=u$ and $f(0)=1$. (b) Let $u$ be harmonic on $\mathbb C$ and bounded above. Show that $u$ is constant. (c) Let $u$ be harmonic on $D(0,1)$ with $u(0)=0$. Show that for every $0\lt r\lt1$ there is $z$ with $|z|=r$ and $u(z)=0$.
<details class="sol"><summary>Hint</summary>
(a) Integrate the Cauchy–Riemann equations. (b) First write $u=\operatorname{Re}F$ with $F$ entire, then look at $e^F$. (c) Mean value property.
</details>
<details class="sol"><summary>Solution</summary>
<p><b>How to recognise it.</b> (a) Given $u$, find $v$: integrate @thm:cauchy-riemann. (b) Harmonic on $\mathbb C$ with a one-sided bound: the real part of an entire $F$, then exponentiate and use Liouville. (c) A value at the centre: @thm:mean-value-property.</p>
<p><b>(a)</b> $u_{xx}=e^x\cos y+2$ and $u_{yy}=-e^x\cos y-2$, so $\Delta u=0$. From $v_y=u_x=e^x\cos y+2x$, $v=e^x\sin y+2xy+\psi(x)$. Then $v_x=e^x\sin y+2y+\psi'$ must equal $-u_y=e^x\sin y+2y$, so $\psi=c$. Hence $f=e^z+z^2+ic$, and $f(0)=1$ gives $c=0$: $f(z)=e^z+z^2$.</p>
<p><b>(b)</b> By @lem:harmonic-conjugate-on-a-disk, for each $R$ there is $F_R$ holomorphic on $D(0,R)$ with $\operatorname{Re}F_R=u$, normalised by $\operatorname{Im}F_R(0)=0$. For $R\lt R'$, $F_{R'}-F_R$ has real part $0$ on $D(0,R)$, so it is constant by @thm:open-mapping (its image lies in a line, which contains no open set), and the constant is $0$. So the $F_R$ glue to an entire $F$ with $\operatorname{Re}F=u$. If $u\le M$, then $|e^F|=e^u\le e^M$, so $e^F$ is constant (@thm:liouville), $F'e^F=0$, $F$ is constant, and so is $u$.</p>
<p><b>(c)</b> By @thm:mean-value-property, $0=u(0)=\frac1{2\pi}\int_0^{2\pi}u(re^{i\theta})\,d\theta$. The integrand is continuous; if it were positive everywhere, its minimum would be positive and so would the average; likewise it is not negative everywhere. So it takes a value $\ge0$ and a value $\le0$, and by the [intermediate value theorem](apx:A24) it vanishes somewhere.</p>
<p><b>Why.</b> In (a), the only freedom is an imaginary constant, fixed by $f(0)$. A quick guess: $f'(z)=u_x-iu_y$ with $y=0$, $x=z$ gives $f'=e^z+2z$. In (b), the gluing is needed because the course proves harmonic conjugates on disks.</p>
<p><b>Common mistakes.</b> Forgetting $\psi(x)$ in (a). Applying Liouville to $u$ in (b): it is about holomorphic functions, and $u$ is bounded on one side only. In (c), saying "average $0$, so a zero" without continuity and the intermediate value theorem.</p>
<p><b>Same skill.</b> @ex:harmonic-functions-of-logarithmic-growth (Lecture 15); Practice final 2, Problem 5.</p>
</details>
