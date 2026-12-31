# Task - hedging - turn 8 of 12 - verify - Codex

You are taking one turn in a sequence of turns on a book chapter. Other agents take the
turns before and after yours. Nothing from chat carries over between turns: the files
below are the whole memory of the project. Work from them, not from recollection.

## Read first, in this order

1. `AGENTS.md` - the book's rules. They bind you.
2. `editorial/hedging/brief.md` - what this piece of work must achieve.
3. The text this unit works on (current version: `hedging-v2`):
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
5. `editorial/hedging/changelog.md` - what earlier writer turns changed and why.
6. `editorial/hedging/turns/t07-revise-claude.done.md` - the handoff from the previous agent turn.
7. What the revision in turn 7 was asked to do:
   - `editorial/hedging/decisions.md`, section `## Turn 5 - your decisions` (the author's rulings)
   - `editorial/hedging/notes/t02-critic-math-codex.md` (critic-math, turn 2)
   - `editorial/hedging/notes/t03-critic-reader-gemini.md` (critic-reader, turn 3)
   - `editorial/hedging/notes/t04-critic-skeptic-grok.md` (critic-skeptic, turn 4)

What the last revision changed:

    git diff hedging-v1 hedging-v2 -- chapter_hedging_wiley.tex chapter_limits_wiley.tex

## Your role: verify

Check the latest revision, changed passages only. The reading list gives the diff command.

1. Each item the changelog marks `done`: is it in fact done, and done correctly?
2. Did anything the author rejected, or left blank, get implemented anyway? Did any change appear that no item asked for? Compare the diff with the changelog line by line.
3. Do the new or changed numbers recompute? Do the changed derivations follow?
4. Does the chapter compile clean with the build command in AGENTS.md?
5. Some rulings begin with an agent's name in brackets: they were made in the author's place. Is each `\deputy` footnote at the passage it is about, and does it say truthfully what was decided and what was changed? The footnotes themselves are not a defect.

Report only what is still wrong, as numbered items. If nothing is wrong, write no items. Either way, end with the `VERDICT` line.

## Format of your notes

Write `editorial/hedging/notes/t08-verify-codex.md`. One heading per item, numbered with this turn's number:

    ### 8.1 · error · §2 eq. (4) - sign of the cross term
    ### 8.2 · gap · §3 - the bound is asserted, not derived

Severity is exactly one of `error` (wrong), `gap` (missing or unsupported), `clarity`
(right but hard to follow), `idea` (optional addition). Under each heading: what you
found, the evidence (derivation, recomputation, counter-example, quoted passage), and
the concrete change you propose. End the file with a line `VERDICT: ready` or
`VERDICT: fix-first`, followed by at most three sentences of justification.

## Files you may write

- `editorial/hedging/notes/t08-verify-codex.md` (required)
- other files beginning `editorial/hedging/notes/t08-` - scripts or data you want kept as evidence
- `editorial/hedging/turns/t08-verify-codex.done.md` (required, last - see below)

Everything else in the repository is read-only for you in this turn, and so is everything
outside it. Do not run `git add`, `git commit`, `git push`, `git stash`, `git checkout` or any
other command that changes git state; read-only git commands (`log`, `diff`, `show`, `blame`)
are fine. The author's script, `turns.py`, commits your turn after checking it. Build only
with the command in AGENTS.md.

## Ending your turn

Your final action is to write `editorial/hedging/turns/t08-verify-codex.done.md`: three to eight lines of plain Markdown saying
what you did, what the next turn needs to know, and any question for the author.
`turns.py` is waiting for that file. Write it last, and only when the work is complete.

<!-- turns: base=b1ad8d90053c7ca3d0b3a219be01d1984505f077 -->
<!-- turns: guard 18fd98f36332a9465328ad06493a6d626daa932c ../../newcommands.tex -->
<!-- turns: guard fcc120349080154a17508cfb408583d02ecfe138 ../../bibliography.bib -->