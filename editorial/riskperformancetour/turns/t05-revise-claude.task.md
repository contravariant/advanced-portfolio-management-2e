# Task - riskperformancetour - turn 5 of 8 - revise - Claude Code

You are taking one turn in a sequence of turns on a book chapter. Other agents take the
turns before and after yours. Nothing from chat carries over between turns: the files
below are the whole memory of the project. Work from them, not from recollection.

## Read first, in this order

1. `AGENTS.md` - the book's rules. They bind you.
2. `editorial/riskperformancetour/brief.md` - what this piece of work must achieve.
3. `chapter_tour_wiley_edited.tex` - the text this unit works on (current version: `riskperformancetour-v1`).
4. The rest of the book, in reading order. Read all of it before you write anything:
   terms, notation and results in your text must agree with it. All of it is read-only.
   - `APC_2nd.tex`
   - `chapter_newmaterial.tex`
   - `chapter_intro.tex`
   - `chapter_problemstatement.tex`
   - `chapter_factorintro_wiley.tex`
   - `chapter_factoradvanced_wiley.tex`
   - `chapter_theory_of_alpha.tex`
   - `finite_model_of_alpha.tex`
   - `chapter_portfolioconstruction_wiley.tex`
   - `chapter_managingportfolio.tex`
   - `chapter_hedging_wiley.tex`
   - `chapter_limits_wiley.tex`
   - `chapter_execution_wiley.tex`
   - `chapter_performance_wiley.tex`
   - `chapter_losses_wiley.tex`
   - `chapter_leverage_wiley.tex`
   - `appendix_thematicfactors_wiley.tex`
   - `chapter_idioreturns_appendix.tex`
   - `chapter_theory_of_alpha_appendix.tex`
   Outside the repository, also read-only: `../../newcommands.tex`, `../../bibliography.bib`.
   Other `.tex` files in the repository are not part of the book: older versions, drafts,
   copies. Do not treat them as current, and do not edit them.
5. `editorial/riskperformancetour/decisions.md`, section `## Turn 4 - your decisions` - the author's rulings. They govern this turn.
6. The critics' notes on this version:
   - `editorial/riskperformancetour/notes/t01-critic-math-codex.md` (critic-math, turn 1)
   - `editorial/riskperformancetour/notes/t02-critic-reader-gemini.md` (critic-reader, turn 2)
   - `editorial/riskperformancetour/notes/t03-critic-skeptic-grok.md` (critic-skeptic, turn 3)
7. `editorial/riskperformancetour/changelog.md` - what earlier writer turns changed and why.
8. `editorial/riskperformancetour/turns/t03-critic-skeptic-grok.done.md` - the handoff from the previous agent turn.

## Your role: revise

Revise `chapter_tour_wiley_edited.tex` in response to the critics' notes listed above.

Whose judgment applies:

- If the reading list names a decisions section, the author has ruled and the ruling governs. Implement every item marked `accept`. Implement `modify` items exactly as modified. Do not implement `reject` items, or items the author left blank, however good they look to you.
- If there is no decisions section for this round, the judgment is yours, and it is narrow. Fix every `error` you can verify. Take a `gap`, `clarity` or `idea` item only if it serves the brief. Where two critics contradict each other, do not split the difference: leave the text as it is and put the disagreement in your handoff for the author.

How to revise:

- Change what the items require and nothing else. Do not restyle a sentence that no item touches; the author's phrasing is not yours to improve.
- Invent nothing. A new number is recomputed or sourced; a new reference is one the brief or an accepted item supplies.
- Compile with the build command in AGENTS.md.
- Append a section `## Turn 5 - revise` to `editorial/riskperformancetour/changelog.md` with one line for every item in the notes: `- 2.1 done - what changed, where`, or `- 2.3 not done - why`. No item goes unanswered.

## Files you may write

- `chapter_tour_wiley_edited.tex`
- `editorial/riskperformancetour/changelog.md`
- `editorial/riskperformancetour/turns/t05-revise-claude.done.md` (required, last - see below)

Lines in these files that end with `% keep` are the author's own words. Leave each of
them exactly as it is, character for character.

Everything else in the repository is read-only for you in this turn, and so is everything
outside it. Do not run `git add`, `git commit`, `git push`, `git stash`, `git checkout` or any
other command that changes git state; read-only git commands (`log`, `diff`, `show`, `blame`)
are fine. The author's script, `turns.py`, commits your turn after checking it. Build only
with the command in AGENTS.md.

## Ending your turn

Your final action is to write `editorial/riskperformancetour/turns/t05-revise-claude.done.md`: three to eight lines of plain Markdown saying
what you did, what the next turn needs to know, and any question for the author.
`turns.py` is waiting for that file. Write it last, and only when the work is complete.

<!-- turns: base=57fefb40d2447c263e6b53cbe5f9a9e059da33f4 -->
<!-- turns: guard 96308393de617d442569548ac328e921b7d2152b ../../newcommands.tex -->
<!-- turns: guard 726d4e57cb15d6fd9d903723758cb100913b2246 ../../bibliography.bib -->