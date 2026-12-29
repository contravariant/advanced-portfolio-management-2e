Turn 5 (revise) is done: `chapter_factoradvanced_wiley.tex` is revised and `changelog.md` has a `## Turn 5 - revise` section with one line for each of the 80 items (70 done, 10 not done: nine rejected, 1.16 left blank).

The book builds with `latexmk -pdfxe APC_2nd.tex`: exit 0, 410 pages, no errors, no undefined reference or overfull box in the chapter. Fourteen new citation keys are undefined until their entries (in the changelog) are added to the shared bibliography.

For the verifier: the chapter is reorganized in six sections (2.19), so the diff is large; no `\label` or `\index` was removed, and the commented notes at the end are unchanged. Nine `%TODO` lines are listed in the changelog. Numbers were recomputed with scratch scripts outside the repository, from the factor-return files, the AXUS4 daily files and `figures/CIG_revised.csv`; paper facts come from the Summaries of the brief. The other chapters were read partly through digests made earlier in the session.

Overlap to check: 1.16 is blank, but the second bullet of §5.2.4 and the profitability footnote changed under 3.7 and 2.6.

Questions for the author: (1) The chapter is 59 pages against the 30-40 of the brief; every addition answers an accepted item, so which blocks should go? (2) The text calls the short interest and holdings series "proxies" and infers the sign of the first from its behaviour: who is the provider, and how were they built? (3) Should the two MSCI Barra attributions be restored, with a model name?
