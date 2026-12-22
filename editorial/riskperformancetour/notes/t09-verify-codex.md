## Build and PDF

`latexmk -pdfxe APC_2nd.tex` exited 0 and found the 356-page PDF current. The log shows no compile errors. Chapter 3 has underfull vertical boxes on pp. 30, 37, 41, 44, 46 and 52 and a bold math font substitution. The preamble warns about the `microtype` footnote patch and `unicode-math` commands. The three unresolved citations (`daniel1997`, `rohe2023`, `merton1980`) are in Chapter 4.

### 9.1 · gap · §3.3, p. 25 and pp. 39, 50 (6.19) - Footnote markers still lead nowhere

The marker for the revised footnote 6 on p. 25 points to the missing destination `Hfootnote.9`. The links *inside* that footnote reach Table 3.1 on p. 26 and §3.12.1 on p. 58. The three markers flagged in 6.19 are now 21 on p. 39 and 28 and 29 on p. 50. Their destinations `Hfootnote.25`, `Hfootnote.35` and `Hfootnote.36` are missing too.

`pdftohtml -f 21 -l 63 -i -xml -stdout APC_2nd.pdf >/dev/null` reports 39 failed footnote lookups on stderr. The full book has 80. `pdfinfo -dests APC_2nd.pdf` lists no `Hfootnote` destinations.

`gappybook.cls` loads `hyperref` at line 119. At line 47 of `APC_2nd.tex`, `setspace` then replaces the footnote text commands that create the destinations. The book owner can move the `setspace` load before `\documentclass` as `\RequirePackage{setspace}`. Rebuild the full book and check that the markers reach their notes and the lookup failures fall to zero. Turn 8 tested the change only on a small document. The root is read-only for this unit.

### 9.2 · clarity · §§3.6–3.7, pp. 44–45 (6.20) - The heading is still isolated

Removing `\filbreak` brought Figure 3.4 onto the page with the last two lines of §3.6. Page 44 still has an underfull `\vbox` of badness 10000. The text bounds from `pdftotext -f 44 -l 44 -bbox-layout APC_2nd.pdf -` show gaps of 205 points above the §3.7 heading and 71 points below it. Example 3.5 cannot split across pages. It moves to p. 45, leaving the space around the heading to stretch.

After the line edit, try placing `\filbreak` immediately after Figure 3.4, between lines 535 and 537 of v4. Check that the heading, introduction and episode 3 fit together and that the last lines of §3.6 stay with the figure.

VERDICT: fix-first
The accepted footnote repair still needs a change to the book preamble. Recheck the §3.7 opening after the text reflows.
