# Task - hedging - turn 1 of 9 - draft - Claude Code

You are taking one turn in a sequence of turns on a book chapter. Other agents take the
turns before and after yours. Nothing from chat carries over between turns: the files
below are the whole memory of the project. Work from them, not from recollection.

## Read first, in this order

1. `AGENTS.md` - the book's rules. They bind you.
2. `editorial/hedging/brief.md` - what this piece of work must achieve.
3. The text this unit works on (current version: `hedging-v0`):
   - `chapter_hedging_wiley.tex`
   - `chapter_limits_wiley.tex`
4. The rest of the book, in reading order. Read all of it before you write anything:
   terms, notation and results in your text must agree with it. All of it is read-only.
   - `APC_2nd.tex`
   - `chapter_newmaterial.tex`
   - `chapter_intro.tex`
   - `chapter_problemstatement.tex`
   - `chapter_tour_wiley_edited.tex`
   - `chapter_factorintro_wiley.tex`
   - `chapter_factoradvanced_wiley.tex`
   - `chapter_theory_of_alpha.tex`
   - `finite_model_of_alpha.tex`
   - `chapter_idioreturns_appendix.tex`
   - `chapter_theory_of_alpha_appendix.tex`
   - `chapter_portfolioconstruction_wiley.tex`
   - `chapter_execution_wiley.tex`
   - `chapter_managingportfolio.tex`
   - `chapter_performance_wiley.tex`
   - `chapter_losses_wiley.tex`
   - `chapter_leverage_wiley.tex`
   - `appendix_thematicfactors_wiley.tex`
   Outside the repository, also read-only: `../../newcommands.tex`, `../../bibliography.bib`.
   Other `.tex` files in the repository are not part of the book: older versions, drafts,
   copies. Do not treat them as current, and do not edit them.

## Your role: draft

Write the chapter in `chapter_hedging_wiley.tex`, `chapter_limits_wiley.tex` from the brief, in the voice, notation and structure that AGENTS.md prescribes.

- The brief is the spine. Build the chapter around its thesis and its key example. Cover everything under "Must cover" and nothing under "Must not cover".
- If `chapter_hedging_wiley.tex`, `chapter_limits_wiley.tex` already holds text, that text is the author's. Keep it and write around it; do not replace it.
- Derive, do not assert. Every displayed result either follows from what precedes it on the page or cites its source.
- Invent nothing: no reference, number, dataset or empirical claim that is not in the brief or derivable on the page. Where something is missing, leave a visible TODO (the form AGENTS.md prescribes) that says exactly what is needed.
- Compile with the build command in AGENTS.md before you finish. A draft that does not compile is not finished.
- Append a section `## Turn 1 - draft` to `editorial/hedging/changelog.md`: the assumptions you made, your open questions for the author, and every TODO you left, with its location.

## Files you may write

- `chapter_hedging_wiley.tex`
- `chapter_limits_wiley.tex`
- `editorial/hedging/changelog.md`
- `editorial/hedging/turns/t01-draft-claude.done.md` (required, last - see below)

Lines in these files that end with `% keep` are the author's own words. Leave each of
them exactly as it is, character for character.

Everything else in the repository is read-only for you in this turn, and so is everything
outside it. Do not run `git add`, `git commit`, `git push`, `git stash`, `git checkout` or any
other command that changes git state; read-only git commands (`log`, `diff`, `show`, `blame`)
are fine. The author's script, `turns.py`, commits your turn after checking it. Build only
with the command in AGENTS.md.

## Ending your turn

Your final action is to write `editorial/hedging/turns/t01-draft-claude.done.md`: three to eight lines of plain Markdown saying
what you did, what the next turn needs to know, and any question for the author.
`turns.py` is waiting for that file. Write it last, and only when the work is complete.

<!-- turns: base=a3a217cf8bd1851fcad80a51a2e24d66ff025ed9 -->
<!-- turns: guard 18fd98f36332a9465328ad06493a6d626daa932c ../../newcommands.tex -->
<!-- turns: guard fcc120349080154a17508cfb408583d02ecfe138 ../../bibliography.bib -->