# Task - riskperformancetour - turn 1 of 8 - critic-math - Codex

You are taking one turn in a sequence of turns on a book chapter. Other agents take the
turns before and after yours. Nothing from chat carries over between turns: the files
below are the whole memory of the project. Work from them, not from recollection.

## Read first, in this order

1. `AGENTS.md` - the book's rules. They bind you.
2. `editorial/riskperformancetour/brief.md` - what this piece of work must achieve.
3. `chapter_tour_wiley_edited.tex` - the text this unit works on (current version: `riskperformancetour-v0`).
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
5. `editorial/riskperformancetour/changelog.md` - what earlier writer turns changed and why.

## Your role: critic-math

You check whether the chapter is right. Not whether it is elegant.

1. Derivations. Re-derive each displayed result from what precedes it. Report the first step that does not follow, and give the corrected step.
2. Claims. For each quantitative or empirical claim, find its support on the page or in the brief's sources. Unsupported is a `gap`; contradicted is an `error`.
3. Numbers. Recompute every number in the worked examples, tables and figures, in R or Python. Keep the script next to your notes as `editorial/riskperformancetour/notes/t01-critic-math-codex-check.R` (or `.py`). Say which numbers you reproduced, which you could not reproduce, and which you could not check at all.
4. Notation. Every symbol is defined before use, carries one meaning throughout, and agrees with AGENTS.md and the earlier chapters.
5. Build. Compile with the build command in AGENTS.md. Report compile errors and warnings in a separate final section, not as numbered items.

Do not comment on style, structure, or what else the chapter could include. Other turns have those jobs.

## Format of your notes

Write `editorial/riskperformancetour/notes/t01-critic-math-codex.md`. One heading per item, numbered with this turn's number:

    ### 1.1 · error · §2 eq. (4) - sign of the cross term
    ### 1.2 · gap · §3 - the bound is asserted, not derived

Severity is exactly one of `error` (wrong), `gap` (missing or unsupported), `clarity`
(right but hard to follow), `idea` (optional addition). Under each heading: what you
found, the evidence (derivation, recomputation, counter-example, quoted passage), and
the concrete change you propose. End the file with a line `VERDICT: ready` or
`VERDICT: fix-first`, followed by at most three sentences of justification.

## Files you may write

- `editorial/riskperformancetour/notes/t01-critic-math-codex.md` (required)
- other files beginning `editorial/riskperformancetour/notes/t01-` - scripts or data you want kept as evidence
- `editorial/riskperformancetour/turns/t01-critic-math-codex.done.md` (required, last - see below)

Everything else in the repository is read-only for you in this turn, and so is everything
outside it. Do not run `git add`, `git commit`, `git push`, `git stash`, `git checkout` or any
other command that changes git state; read-only git commands (`log`, `diff`, `show`, `blame`)
are fine. The author's script, `turns.py`, commits your turn after checking it. Build only
with the command in AGENTS.md.

## Ending your turn

Your final action is to write `editorial/riskperformancetour/turns/t01-critic-math-codex.done.md`: three to eight lines of plain Markdown saying
what you did, what the next turn needs to know, and any question for the author.
`turns.py` is waiting for that file. Write it last, and only when the work is complete.

<!-- turns: base=57d9005e14eaecefb67cd9f791cd48419638cd54 -->
<!-- turns: guard 96308393de617d442569548ac328e921b7d2152b ../../newcommands.tex -->
<!-- turns: guard 726d4e57cb15d6fd9d903723758cb100913b2246 ../../bibliography.bib -->