# Task - understandfactors - turn 6 of 11 - verify - Codex

You are taking one turn in a sequence of turns on a book chapter. Other agents take the
turns before and after yours. Nothing from chat carries over between turns: the files
below are the whole memory of the project. Work from them, not from recollection.

## Read first, in this order

1. `AGENTS.md` - the book's rules. They bind you.
2. `editorial/understandfactors/brief.md` - what this piece of work must achieve.
3. `chapter_factoradvanced_wiley.tex` - the text this unit works on (current version: `understandfactors-v2`).
4. The rest of the book, in reading order. Read all of it before you write anything:
   terms, notation and results in your text must agree with it. All of it is read-only.
   - `APC_2nd.tex`
   - `chapter_newmaterial.tex`
   - `chapter_intro.tex`
   - `chapter_problemstatement.tex`
   - `chapter_tour_wiley_edited.tex`
   - `chapter_factorintro_wiley.tex`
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
5. `editorial/understandfactors/changelog.md` - what earlier writer turns changed and why.
6. `editorial/understandfactors/turns/t05-revise-claude.done.md` - the handoff from the previous agent turn.
7. What the revision in turn 5 was asked to do:
   - `editorial/understandfactors/decisions.md`, section `## Turn 4 - your decisions` (the author's rulings)
   - `editorial/understandfactors/notes/t01-critic-math-codex.md` (critic-math, turn 1)
   - `editorial/understandfactors/notes/t02-critic-reader-gemini.md` (critic-reader, turn 2)
   - `editorial/understandfactors/notes/t03-critic-skeptic-grok.md` (critic-skeptic, turn 3)

What the last revision changed:

    git diff understandfactors-v1 understandfactors-v2 -- chapter_factoradvanced_wiley.tex

## Your role: verify

Check the latest revision, changed passages only. The reading list gives the diff command.

1. Each item the changelog marks `done`: is it in fact done, and done correctly?
2. Did anything the author rejected, or left blank, get implemented anyway? Did any change appear that no item asked for? Compare the diff with the changelog line by line.
3. Do the new or changed numbers recompute? Do the changed derivations follow?
4. Does the chapter compile clean with the build command in AGENTS.md?

Report only what is still wrong, as numbered items. If nothing is wrong, write no items. Either way, end with the `VERDICT` line.

## Format of your notes

Write `editorial/understandfactors/notes/t06-verify-codex.md`. One heading per item, numbered with this turn's number:

    ### 6.1 · error · §2 eq. (4) - sign of the cross term
    ### 6.2 · gap · §3 - the bound is asserted, not derived

Severity is exactly one of `error` (wrong), `gap` (missing or unsupported), `clarity`
(right but hard to follow), `idea` (optional addition). Under each heading: what you
found, the evidence (derivation, recomputation, counter-example, quoted passage), and
the concrete change you propose. End the file with a line `VERDICT: ready` or
`VERDICT: fix-first`, followed by at most three sentences of justification.

## Files you may write

- `editorial/understandfactors/notes/t06-verify-codex.md` (required)
- other files beginning `editorial/understandfactors/notes/t06-` - scripts or data you want kept as evidence
- `editorial/understandfactors/turns/t06-verify-codex.done.md` (required, last - see below)

Everything else in the repository is read-only for you in this turn, and so is everything
outside it. Do not run `git add`, `git commit`, `git push`, `git stash`, `git checkout` or any
other command that changes git state; read-only git commands (`log`, `diff`, `show`, `blame`)
are fine. The author's script, `turns.py`, commits your turn after checking it. Build only
with the command in AGENTS.md.

## Ending your turn

Your final action is to write `editorial/understandfactors/turns/t06-verify-codex.done.md`: three to eight lines of plain Markdown saying
what you did, what the next turn needs to know, and any question for the author.
`turns.py` is waiting for that file. Write it last, and only when the work is complete.

<!-- turns: base=24d463661dc9b8068e761be610e60ab1f9501692 -->
<!-- turns: guard 18fd98f36332a9465328ad06493a6d626daa932c ../../newcommands.tex -->
<!-- turns: guard f58250475d9f3bcfc4226b06b0c88caf132531b3 ../../bibliography.bib -->