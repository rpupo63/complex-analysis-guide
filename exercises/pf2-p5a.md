---
label: ex:u-and-u-squared-harmonic-implies-constant
source: Practice final 2, Problem 5(a)
title: $u$ and $u^2$ harmonic implies constant
placement: w8
order: 2
---
Recall that a twice continuously differentiable function $u:D\to\mathbb R$ is harmonic if $u_{xx}+u_{yy}=0$ on $D=D(0,1)$. Let $u:D\to\mathbb R$ be harmonic, and suppose that $u^2$ is also harmonic. Show that $u$ is constant.
<details class="sol"><summary>Hint</summary>
Compute $(u^2)_{xx}+(u^2)_{yy}$.
</details>
<details class="sol"><summary>Solution</summary>
$(u^2)_x=2uu_x$ and $(u^2)_{xx}=2u_x^2+2uu_{xx}$; likewise for $y$. So
\[ \Delta(u^2)=2(u_x^2+u_y^2)+2u\Delta u. \]
If $u$ and $u^2$ are harmonic, $\Delta u=\Delta(u^2)=0$, hence $u_x^2+u_y^2=0$, so $u_x=u_y=0$ on the connected set $D$. Thus $u$ is constant.
</details>
