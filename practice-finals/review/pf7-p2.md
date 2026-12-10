pf7-p2: OK

- Solved cold (scratch chk-pf7-p2/cold.md); same answers and same method as the written solution.
- Numerics: (a) 3000 random increasing coefficient lists, n up to 25: max |root| = 0.990 < 1. (c) identity (1-z)^2 p_n = 1-(n+2)z^{n+1}+(n+1)z^{n+2} checked at a sample point for n=1,3,7 (error ~1e-16). Bound 1-2ln n/n < |z| < 1 checked for every n = 3..399 with numpy.roots: no failure (n=3: min|z| 0.606 vs bound 0.268). (b) sup over |z|=r of |p_n - 1/(1-z)^2| tends to 0 (r=0.5, 0.9).
- (c) is a real proof, not only numerics: delta=2ln n/n <= 2/e < 1 so r=1-delta in (0,1); 1-x <= e^{-x} gives r^n <= n^{-2}; r^{n+1} < r^n strict; |(n+2)z^{n+1}-(n+1)z^{n+2}| <= (2n+3)r^{n+1} < (2n+3)/n^2 <= 1 because (n-3)(n+1) >= 0 for n >= 3 (equality at n=3, the strict step comes from r^{n+1} < r^n). Correct.
- (b) complete: series of g from term-by-term differentiation (A.19), z-independent tail bound (M-test, A.21), lower bound |g| >= (1+r)^{-2} on the closed disk, reverse triangle inequality, upper bound |z|<1 from (a). Rouché/Hurwitz remark correctly cited (L11, thm:rouche 11.10.1, ex:hurwitzs-theorem 11.10.4).
- (a) handles |z|>1 (strict) and |z|=1 (equality case forces z=1, P(1)>0). Hypotheses sufficient; hints correct and enough. Points 8+6+6=20.
- Length: three short standard parts with hints; fits about 24 minutes (longer than PF1 P2, but each part is a few lines).
- Solution .tex: skill/closest comment present; lecture references correct. Compiles alone; one overfull hbox 9.0pt (< 10pt).
- Guide .md: statement matches; label unique; source line correct; placement m10 (L11 Rouché section) exists and supplies the last tool; HTML, \lt/\gt used; all @labels exist in items.json; apx:A19, apx:A21 exist.
