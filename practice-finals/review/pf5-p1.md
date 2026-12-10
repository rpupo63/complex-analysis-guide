pf5-p1: FIXED
- Solved cold (scratch chk-pf5-p1/num.py): Res_{-1} = -a e^{i pi a} (checked against numeric derivative of the hint's branch at a=0.37); I(a) = pi a/sin(pi a) matches mpmath.quad at a in {-0.9,-0.5,-0.2,0.3,0.5,0.8,0.95} (endpoint cases via substitution); (c) formula matches at b in {-0.7,0,0.5,1.5,2,2.8}; sqrt-t integral = pi*sqrt2/8 = 0.5553603673.
- Statement: claims true; hypotheses sufficient; hint branch formula, derivative a z^a/z and edge values verified; points 4+12+4 = 20; standard keyhole, doable in ~24 min.
- Solution .tex: all steps and ML bounds correct; Lecture 6 citations for pole order / residue theorem match items.json (content/L06); skill/closest comment line present. Compiles alone with pdflatex, no errors, no overfull hbox.
- Guide .md: statement matches; label unique; source correct; placement h16 exists (L08 exercises); no `**`; \lt/\gt used; @labels and apx:A22/A25/C8 exist.
- Fix: exercises/pf5-p1.md hint `$(-z)^a=e^{a\log(-z)}$` -> `$(-z)^a=e^{a\operatorname{Log}(-z)}$` (principal log, matching the .tex \Log and other guide exercises; lowercase log reads as multivalued).
