I checked the v3–v4 chapter diff against all 21 turn 7 rulings and the turn 8 changelog. No rejected or unrequested edits appeared.
I recomputed both rows of Table 3.1 from the 251 daily observations and checked the interval derivation. The revised calculations agree.
`latexmk -pdfxe APC_2nd.tex` exited 0 and found the 356-page PDF current. The chapter’s references and citations resolve.
Verdict **fix-first**. The PDF still has 39 broken footnote links in Chapter 3, 80 book-wide. Page 44 still separates the §3.7 heading from its opening.
Turn 10 should preserve the Koller citation box, the commented subsection and its Chapter 6 reminders. Recheck pp. 44–45 after tightening.
For the author, would you move `setspace` ahead of the class in `APC_2nd.tex` and retest the links as described in 9.1? The root is outside this unit’s scope.
