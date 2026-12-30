# Task - hedging - turn 2 of 9 - critic-math - Codex

You are taking one turn in a sequence of turns on a book chapter. Other agents take the
turns before and after yours. Nothing from chat carries over between turns: the files
below are the whole memory of the project. Work from them, not from recollection.

## Read first, in this order

1. `AGENTS.md` - the book's rules. They bind you.
2. `editorial/hedging/brief.md` - what this piece of work must achieve.
3. The text this unit works on (current version: `hedging-v1`):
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
6. `editorial/hedging/turns/t01-draft-claude.done.md` - the handoff from the previous agent turn.

## Your role: critic-math

You check whether the chapter is right. Not whether it is elegant.

1. Derivations. Re-derive each displayed result from what precedes it. Report the first step that does not follow, and give the corrected step.
2. Claims. For each quantitative or empirical claim, find its support on the page or in the brief's sources. Unsupported is a `gap`; contradicted is an `error`.
3. Context. Check first the content and style of the book. Don't be excessively rigorous if the style of the book doesn't require it. Numerical results can be approximated to two or three significant digits. Conversely, a book comprised exclusively of theorems and proofs requires an adequate level of rigor.
4. Numbers. Recompute every number in the worked examples, tables and figures, in R or Python. Keep the script next to your notes as `editorial/hedging/notes/t02-critic-math-codex-check.R` (or `.py`). Say which numbers you reproduced, which you could not reproduce, and which you could not check at all.
5. Notation. Every symbol is defined before use, carries one meaning throughout, and agrees with AGENTS.md and the earlier chapters.
6. Build. Compile with the build command in AGENTS.md. Report compile errors and warnings in a separate final section, not as numbered items.

Do not comment on style, structure, or what else the chapter could include. Other turns have those jobs.

## Format of your notes

Write `editorial/hedging/notes/t02-critic-math-codex.md`. One heading per item, numbered with this turn's number:

    ### 2.1 · error · §2 eq. (4) - sign of the cross term
    ### 2.2 · gap · §3 - the bound is asserted, not derived

Severity is exactly one of `error` (wrong), `gap` (missing or unsupported), `clarity`
(right but hard to follow), `idea` (optional addition). Under each heading: what you
found, the evidence (derivation, recomputation, counter-example, quoted passage), and
the concrete change you propose. End the file with a line `VERDICT: ready` or
`VERDICT: fix-first`, followed by at most three sentences of justification.

## Files you may write

- `editorial/hedging/notes/t02-critic-math-codex.md` (required)
- other files beginning `editorial/hedging/notes/t02-` - scripts or data you want kept as evidence
- `editorial/hedging/turns/t02-critic-math-codex.done.md` (required, last - see below)

Everything else in the repository is read-only for you in this turn, and so is everything
outside it. Do not run `git add`, `git commit`, `git push`, `git stash`, `git checkout` or any
other command that changes git state; read-only git commands (`log`, `diff`, `show`, `blame`)
are fine. The author's script, `turns.py`, commits your turn after checking it. Build only
with the command in AGENTS.md.

## Ending your turn

Your final action is to write `editorial/hedging/turns/t02-critic-math-codex.done.md`: three to eight lines of plain Markdown saying
what you did, what the next turn needs to know, and any question for the author.
`turns.py` is waiting for that file. Write it last, and only when the work is complete.

<!-- turns: base=57fb4b43e7c54179da584b2bdd09047b8f825c8b -->
<!-- turns: guard 18fd98f36332a9465328ad06493a6d626daa932c ../../newcommands.tex -->
<!-- turns: guard fcc120349080154a17508cfb408583d02ecfe138 ../../bibliography.bib -->