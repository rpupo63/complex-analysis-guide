---
id: u5
slide: Slide 6
title: The area enclosed by a curve
---

::: lemma {#lem:area-as-a-contour-integral name="area as a contour integral"}
Let $E$ be a bounded region whose boundary is a simple closed piecewise $C^1$ curve $C$, traversed counterclockwise ([C.3](apx:C3)). Then
\[ \operatorname{area}(E)=\frac1{2i}\oint_C\bar w\,dw. \]
If $C$ is traversed clockwise, the integral changes sign.
:::
::: proof
Write $w=x+iy$. Then
\[ \bar w\,dw=(x-iy)(dx+i\,dy)=(x\,dx+y\,dy)+i\,(x\,dy-y\,dx). \]
The first part is $\frac12\,d(x^2+y^2)$, an exact differential, so its integral around the closed curve $C$ is $0$ ([A.9](apx:A9)). For the second, [Green's theorem](apx:A6) (the divergence theorem for the field $(x,y)$, whose divergence is $2$ and whose flux through $C$ is $\oint_C(x\,dy-y\,dx)$) gives
\[ \oint_C(x\,dy-y\,dx)=\iint_E2\,dx\,dy=2\operatorname{area}(E). \]
So $\oint_C\bar w\,dw=2i\operatorname{area}(E)$. Reversing the orientation changes the sign of a contour integral.
:::
