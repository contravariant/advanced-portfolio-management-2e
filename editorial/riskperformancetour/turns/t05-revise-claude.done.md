Finished the revision of `chapter_tour_wiley_edited.tex` that an earlier session had started. The 41 accepted or modified items are implemented; the 12 rejected items and 2.4, which has no ruling, are not. `changelog.md` has a line for each of the 54 items, the numbers I recomputed, and the build report. `latexmk -pdfxe APC_2nd.tex` ends with no errors and no undefined references.

For the verifier: §3.9 now exists twice. The revised original comes first, and my rewrite of the whole section follows under `\paragraph{suggested rewrite}`, as ruling 1.3 asks, with its own Table 3.11. The new appendix is §3.12. Its subsection on loss quantiles is a word-for-word copy of the one in `appendix_thematicfactors_wiley.tex`, with `tour-` labels, because I may not edit that file; a `%TODO` says what to do when the original is removed.

One item is implemented in a different place than proposed. Insight 3.1 cannot break across pages and already filled its page in v1, so the notes of 2.11 on the Laplace distribution and on the rescaled Student's t are in the paragraph before the box. Any line added to that box will push it off the page again.

`\citep{sbbi2019}` is undefined until the BibTeX entry in the changelog goes into the bibliography. I could not check that entry against a copy of the Yearbook: please do.

Questions for the author. Which version of §3.9 stays? With both, the chapter is 44 pages against the 25 to 40 of the brief; with one it is about 40, of which 7 are appendix. And Insight 3.2 still says that two stocks in the same industry "will almost always have strongly positive residual correlation", while the footnote that 1.13 asked for gives a median of 0.14: do you want the sentence itself changed?

`git status` also shows `chapter_intro.tex` and `chapter_hedging_wiley.tex` as modified. They changed tonight while I was working (22:10 and 22:07). I did not write them.
