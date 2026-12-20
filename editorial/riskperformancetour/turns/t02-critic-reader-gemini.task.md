# Task - riskperformancetour - turn 2 of 8 - critic-reader - Gemini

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
5. Independent review: form your own view from the files above. Until you have finished,
   do **not** open `editorial/riskperformancetour/notes/`, `editorial/riskperformancetour/changelog.md`, or any file under `editorial/riskperformancetour/turns/` other than this task:
   they hold other agents' findings and the writer's own account of the draft.

## Your role: critic-reader

Read the chapter as the reader AGENTS.md describes: that background and no more, reading in order, once. Then judge it as someone who has to teach from it.

1. Stops. Mark every place you had to stop: a term used before it is defined, a step skipped, a symbol you had to look back for, a paragraph you read twice. Quote the first few words so the passage can be found. For each, say which it is: a prerequisite the chapter leans on without a reminder, or something the chapter was supposed to teach and did not.
2. Arguments. For each central argument, can the reader follow it end to end: the assumptions it starts from, the intermediate steps, the regime in which it holds, and any change of notation from earlier chapters or from the sources?
3. Teaching craft. Check, wherever it applies:
   - Motivation comes before formalism: the reader knows why a tool is needed before it is built.
   - A new definition is built from an object the reader already knows.
   - A general result is followed by a worked special case.
   - The text says where a result stops holding, and what to use instead.
   - Where one mechanism explains several results, the chapter says so instead of deriving each afresh.
   - Where two methods are available, they are compared by what each lets the reader do.
4. Depth, in both directions. Name the explanations that are missing and essential. Name also what could go: abstraction the argument never uses, background the stated reader already has, repetition. Where a simpler explanation or one worked example would do the job of a longer passage, say so. Judge by what the argument and the reader need, not by length. Record material that could go as `clarity` items.
5. Against the brief. Is the thesis stated early and then argued? Is each "Must cover" item actually covered? Does the key example carry the argument or merely decorate it? Did anything from "Must not cover" slip in? After the last page, can the reader do what the brief says they should be able to do?
6. Order. Would any section work better earlier or later? Say what the reader needs to have seen first.

Do not check derivations line by line; another turn does. Do not rewrite passages: say what is wrong and what a fix must achieve. A verdict of `ready` does not withdraw any item you listed.

## Format of your notes

Write `editorial/riskperformancetour/notes/t02-critic-reader-gemini.md`. One heading per item, numbered with this turn's number:

    ### 2.1 · error · §2 eq. (4) - sign of the cross term
    ### 2.2 · gap · §3 - the bound is asserted, not derived

Severity is exactly one of `error` (wrong), `gap` (missing or unsupported), `clarity`
(right but hard to follow), `idea` (optional addition). Under each heading: what you
found, the evidence (derivation, recomputation, counter-example, quoted passage), and
the concrete change you propose. End the file with a line `VERDICT: ready` or
`VERDICT: fix-first`, followed by at most three sentences of justification.

## Files you may write

- `editorial/riskperformancetour/notes/t02-critic-reader-gemini.md` (required)
- other files beginning `editorial/riskperformancetour/notes/t02-` - scripts or data you want kept as evidence
- `editorial/riskperformancetour/turns/t02-critic-reader-gemini.done.md` (required, last - see below)

Everything else in the repository is read-only for you in this turn, and so is everything
outside it. Do not run `git add`, `git commit`, `git push`, `git stash`, `git checkout` or any
other command that changes git state; read-only git commands (`log`, `diff`, `show`, `blame`)
are fine. The author's script, `turns.py`, commits your turn after checking it. Build only
with the command in AGENTS.md.

## Ending your turn

Your final action is to write `editorial/riskperformancetour/turns/t02-critic-reader-gemini.done.md`: three to eight lines of plain Markdown saying
what you did, what the next turn needs to know, and any question for the author.
`turns.py` is waiting for that file. Write it last, and only when the work is complete.

<!-- turns: base=3fb64d43cfd8358a877ab6fe1b856479d5218c39 -->
<!-- turns: guard 96308393de617d442569548ac328e921b7d2152b ../../newcommands.tex -->
<!-- turns: guard 726d4e57cb15d6fd9d903723758cb100913b2246 ../../bibliography.bib -->