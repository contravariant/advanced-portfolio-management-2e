# Task - hedging - turn 4 of 9 - critic-skeptic - Grok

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
5. Independent review: form your own view from the files above. Until you have finished,
   do **not** open `editorial/hedging/notes/`, `editorial/hedging/changelog.md`, or any file under `editorial/hedging/turns/` other than this task:
   they hold other agents' findings and the writer's own account of the draft.

## Your role: critic-skeptic

You are a specialist referee who expects the chapter to be wrong and intends to show where.

1. For each main claim, state the strongest objection a serious practitioner or academic in this field would raise, and whether the text already answers it.
2. Hidden assumptions. What must hold for each result that the text does not say? Which of those fail in practice, and when?
3. Overclaiming. Where does the prose say more than the mathematics or the evidence supports? Quote the phrase.
4. Counter-examples. Where you believe a statement is false, give a specific counter-example or a derivation. An objection without one is a `clarity` item at most.
5. Absences. Name the standard result, caveat or competing view an expert would expect to find here and does not.

Be specific and brief: ten sharp items are worth more than thirty vague ones. Do not propose additions for their own sake.

## Format of your notes

Write `editorial/hedging/notes/t04-critic-skeptic-grok.md`. One heading per item, numbered with this turn's number:

    ### 4.1 · error · §2 eq. (4) - sign of the cross term
    ### 4.2 · gap · §3 - the bound is asserted, not derived

Severity is exactly one of `error` (wrong), `gap` (missing or unsupported), `clarity`
(right but hard to follow), `idea` (optional addition). Under each heading: what you
found, the evidence (derivation, recomputation, counter-example, quoted passage), and
the concrete change you propose. End the file with a line `VERDICT: ready` or
`VERDICT: fix-first`, followed by at most three sentences of justification.

## Files you may write

- `editorial/hedging/notes/t04-critic-skeptic-grok.md` (required)
- other files beginning `editorial/hedging/notes/t04-` - scripts or data you want kept as evidence
- `editorial/hedging/turns/t04-critic-skeptic-grok.done.md` (required, last - see below)

Everything else in the repository is read-only for you in this turn, and so is everything
outside it. Do not run `git add`, `git commit`, `git push`, `git stash`, `git checkout` or any
other command that changes git state; read-only git commands (`log`, `diff`, `show`, `blame`)
are fine. The author's script, `turns.py`, commits your turn after checking it. Build only
with the command in AGENTS.md.

## Ending your turn

Your final action is to write `editorial/hedging/turns/t04-critic-skeptic-grok.done.md`: three to eight lines of plain Markdown saying
what you did, what the next turn needs to know, and any question for the author.
`turns.py` is waiting for that file. Write it last, and only when the work is complete.

<!-- turns: base=dff6fb83de145c150e88c90fe35819d9b2f2bebf -->
<!-- turns: guard 18fd98f36332a9465328ad06493a6d626daa932c ../../newcommands.tex -->
<!-- turns: guard fcc120349080154a17508cfb408583d02ecfe138 ../../bibliography.bib -->