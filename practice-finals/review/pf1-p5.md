pf1-p5: FIXED
- Solved cold from the PDF statement (Schwarz lemma; g=f/z with removable singularity; max of |g| on compact {|z|<=r} is attained so c<1; invariance of {|w|<=r} and induction give |f_k(z)|<=c^k|z|). Same answers as the guide.
- Numerics (scratch chk14-pf1-p5/check.py): 3 test maps, including the Blaschke product z(z+0.6)/(1+0.6z) where sup over D of |f(z)/z| tends to 1; |f(z)|<=c|z| holds on |z|<=r for r=0.5, 0.9, 0.99 at 5000 random points; 3000 iterates from |z0|=0.995 tend to 0. Fits the "Common mistakes" remark.
- Statement in .md matches the PDF in meaning ("Deduce" written as "Show"; D written as D(0,1)).
- Labels: thm:schwarz-lemma (12.14.1, equality cases cover both z0!=0 and |f'(0)|=1, as used), lem:removable-singularities (9.1.1), ex:pf3-schwarz-pick-at-a-point exist in build/items.json; apx:C5 is compact sets. Placement n14 = Schwarz lemma section, which supplies the last tool used. Label unique; HTML, no `**`; \lt/\gt used in math.
- Fix: (c) "choose $r$ with $|z|\le r\lt1$" -> "choose $r$ with $0\lt r\lt1$ and $|z|\le r$". Why: (b) needs r>0, and z=0 would otherwise allow r=0.
- Teacher's statement: no problem found.
