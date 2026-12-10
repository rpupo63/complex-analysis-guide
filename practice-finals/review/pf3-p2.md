pf3-p2: OK
- Solved cold: Rouché with z^5 on |z|=2 (31<32) and 15z on |z|=3/2 (275/32<45/2), giving 5-1=4 in the annulus; IVT on [-1/15,0] plus the count from (a) for (b); p'(x)=5x^4+15>0 for (c). Same as the written solutions.
- Numerics: numpy.roots gives moduli 1.980, 1.980, 1.956, 1.956, 0.0667 (real zero -0.0666666); 4 in annulus. max|p-F|/|F| on circles: 0.969 (|z|=2), 0.382 (|z|=3/2). Argument-principle integrals: 1 (r=3/2), 5 (r=2). p(-1/15) = -15^-5 confirmed.
- Statement: all claims true, points 8+6+6=20, short enough for 24 min. The .md statement matches the .tex in meaning.
- .md: label unique; placement m10 = section of @thm:rouche (L11, 11.10.1); @def:zero-of-order-m and @ex:counting-solutions-with-rouche exist; apx:A24 (intermediate value theorem) exists; HTML only, \lt/\gt used.
- -solutions.tex: "Rouché's theorem (Lecture 11)" matches items.json (content/L11).
- Standalone compile of the \prob{2} block and the Problem 2 section: pdflatex OK, no errors, no overfull hbox.
- No fixes.
