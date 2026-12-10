#!/usr/bin/env python3
"""Write practice-final-K.tex and practice-final-K-solutions.tex (K = 5, 6, 7) from parts/pfK-pN[-sol].tex."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent

HEAD = r"""\documentclass[11pt]{article}
\input{preamble}
\begin{document}
\begin{center}
{\Large Complex Analysis: Practice Exam %(k)s%(sub)s}\\[4pt]
%(line)s
\end{center}
"""
RULES = (r"This is a closed-book exam. Justify your answers and provide all necessary details. "
         r"Answer all five problems; each problem is worth 20 points." "\n"
         r"Notation: $\D=\{z\in\C:|z|<1\}$ is the open unit disk, $\HH=\{z\in\C:\Im z>0\}$ is the upper "
         r"half-plane and $D(a,r)=\{z:|z-a|<r\}$. Circles are oriented counterclockwise." "\n")
HOWTO = (r"\textbf{How to use this.} Do the exam first, timed (2 hours), from \texttt{practice-final-%s.pdf}. "
         r"Then read each solution in this order: \emph{How to recognise it} (the cue in the problem that tells you "
         r"which tool to use), \emph{Plan}, the \emph{exam write-up} (what a full-marks answer looks like), "
         r"\emph{Why these steps}, and \emph{Common mistakes}. Each theorem is cited by name and by the lecture "
         r"where the guide proves it. ``Qual'' refers to past NYU Complex Variables written exams." "\n")


def tex_text(s):
    """The skill comments are plain text: escape TeX specials so z^a or & print literally."""
    for a, b in (("&", r"\&"), ("_", r"\_"), ("#", r"\#"), ("^", r"\textasciicircum{}")):
        s = s.replace(a, b)
    return s


def main(KS=(5, 6, 7)):
    for k in KS:
        exam = [HEAD % dict(k=k, sub="", line="Time: 2 hours"), RULES]
        sols = [HEAD % dict(k=k, sub=" --- Solutions", line="with the reasoning behind each step"), HOWTO % k,
                "\n\\begin{center}\n\\small\\begin{tabular}{lp{0.42\\linewidth}p{0.36\\linewidth}}\n"
                "Problem & Skill & Closest earlier problems\\\\\\hline\n"]
        body = []
        for n in range(1, 6):
            exam.append("\n\\input{parts/pf%d-p%d}\n" % (k, n))
            sol = (HERE / f"parts/pf{k}-p{n}-sol.tex").read_text()
            m = re.search(r"^%\s*skill:\s*(.*?)\s*\|\s*closest:\s*(.*)$", sol, re.M)
            skill, closest = (tex_text(m[1]), tex_text(m[2].strip())) if m else ("", "")
            sols.append("%d & %s & %s\\\\\n" % (n, skill, closest))
            body.append("\n%%==================================================================\n"
                        "\\input{parts/pf%d-p%d-sol}\n" % (k, n))
        sols.append("\\end{tabular}\n\\end{center}\n")
        exam.append("\n\\end{document}\n")
        sols += body + ["\n\\end{document}\n"]
        (HERE / f"practice-final-{k}.tex").write_text("".join(exam))
        (HERE / f"practice-final-{k}-solutions.tex").write_text("".join(sols))
        print(f"wrote practice-final-{k}.tex and practice-final-{k}-solutions.tex")


if __name__ == "__main__":
    main()
