Turn 5 (revise) is done. I revised `chapter_factorintro_wiley.tex` on the rulings of turn 4 and appended `## Turn 5 - revise` to the changelog, with one line for each of the 67 items (47 done, 20 not done: 17 rejected, 3 left blank). The book builds with no errors; the only new warnings are three undefined citations (`daniel1997`, `rohe2023`, `merton1980`), whose BibTeX entries are in the changelog.

The chapter now has a ten-stock, three-factor example in six episodes, new sections on loadings/exposures and on rotations, the Machinery section unstarred and ahead of the FAQ, and a double-starred appendix. All previous labels and index entries are kept. It is 40 pages, over the 25-35 target; the changelog names the cut I would make.

For the next turn (codex, verify): every number of the example follows from the four input tables in episodes 1-4; the empirical numbers in the appendix come from files outside the repository (`../../factordata/`), recipe in the changelog. I did not read every other chapter line by line; I checked each cross-reference I added against its target.

Questions for the author:
1. Is `../../factordata/` the data you meant? The brief names `factordata.csv` inside `EQI Wiley`, which does not exist.
2. Ruling 2.8 ("this will be written in later sections"): I took it to mean later sections of this chapter, and wrote §4.4. If you meant a later chapter, §4.4 and appendix 4.7.5-4.7.6 should come out.
3. Appendix §1.1-1.4 of `appendix_thematicfactors_wiley.tex` are now duplicated in the chapter, because that file is not in this unit. Who removes them and moves `ssc:factorestimation`?
4. Rejected items 1.26 and 3.3 overlap with accepted 1.27 and 2.18 on the benchmark answer. I implemented only the Herfindahl bound and the typo fixes.
