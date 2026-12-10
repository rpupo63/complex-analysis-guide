pf1-p2: FIXED
- Cold solution (scratch chk14-pf1-p2/sol.md): on |z|=R, |p-z^n| <= sum|a_k|R^k <= R^{n-1}(R-1) < R^n; Rouché with z^n gives n zeros. Matches the guide solution step by step.
- Numerics (check.py): 20000 random monic polynomials, degree 1-11, coefficient scale 1e-3..1e3: numpy.roots gives max |root|/R = 0.9992 < 1; |p-z^n| < |z^n| at 400 points on |z|=R in every case; argument-principle count on |z|=R equals n in 300 cases.
- Statement in the .md matches the PDF (D(0,R) = {|z|<R}; hint quoted faithfully). Teacher's statement is correct; no doubt.
- Labels: thm:rouche (11.10.1, section m10), def:zero-of-order-m (7.1.1), ex:pf3-rouche-on-an-annulus (11.10.10) exist. Front matter: label unique, placement m10 = Rouché section (the tool used), order 40. No Markdown bold; \lt used in math.
- Fix: "A polynomial of degree $n$ has $n$ zeros in all, so ..." → "... in all (@cor:fundamental-theorem-of-algebra, Lecture 12), so ...". Why: uncited non-trivial step; FTA is item 12.16.2, a forward reference, so marked "(Lecture 12)" as in hw4-p5b.md. (The sentence is a bonus remark; Rouché alone proves the claim.)
- Not changed (minor): "Homework 3, Problem 3" in Same skill is plain text; it could link @ex:zeros-lie-in-one-plus-m.
