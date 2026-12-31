# Task - hedging - turn 7 of 12 - revise - Claude Code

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
5. `editorial/hedging/decisions.md`, section `## Turn 5 - your decisions` - the author's rulings. They govern this turn.
   A ruling that begins with an agent's name in brackets was made in his place. It governs too,
   and it needs its `\deputy` footnote in the text: see your role below.
6. The critics' notes on this version:
   - `editorial/hedging/notes/t02-critic-math-codex.md` (critic-math, turn 2)
   - `editorial/hedging/notes/t03-critic-reader-gemini.md` (critic-reader, turn 3)
   - `editorial/hedging/notes/t04-critic-skeptic-grok.md` (critic-skeptic, turn 4)
7. `editorial/hedging/changelog.md` - what earlier writer turns changed and why.
8. `editorial/hedging/turns/t06-deputy-gemini.done.md` - the handoff from the previous agent turn.

## Your role: revise

Revise `chapter_hedging_wiley.tex`, `chapter_limits_wiley.tex` in response to the critics' notes listed above.

Whose judgment applies:

- If the reading list names a decisions section, the author has ruled and the ruling governs. Implement every item marked `accept`. Implement `modify` items exactly as modified. Do not implement `reject` items, or items the author left blank, however good they look to you.
- If there is no decisions section for this round, the judgment is yours, and it is narrow. Fix every `error` you can verify. Take a `gap`, `clarity` or `idea` item only if it serves the brief. Where two critics contradict each other, do not split the difference: leave the text as it is and put the disagreement in your handoff for the author.

Rulings made in the author's place:

- A ruling that begins with an agent's name in brackets, such as `=> [grok] accept - ...`, was made by that agent in the author's place, provisionally. It binds you like one of his own, and he must be able to see it on the printed page. For each one, put a footnote in the text with `\deputy{items}{ruling}{what was decided and why}`:

      A lower Sharpe ratio means a lower PnL for the same risk.\deputy{2.11, 4.9}{accept}{The text also said that leverage falls. I deleted it: leverage depends on the loss limit too.}

- Every such ruling gets a footnote, also when it is `reject`: then the footnote says what the critic asked for and why the text stays as it is. Copy the ruling as it stands, with its question mark if it has one. Items that make the same point share one footnote: list their numbers.
- Write it for the author, in one or two short sentences. Where you changed the text, say what it said before.
- Put it right after the full stop of the sentence it is about, on the same line. If the passage is gone, put it where the passage was. LaTeX prints no footnote inside a table, a figure, a caption, a heading or a displayed formula: for those, use the sentence of the text that introduces them.
- `turns.py` sends the turn back to you if a footnote is missing.
- The author's own rulings get no such footnote.
- In a later round the section lists these decisions again, under "Decided in your place". A line left blank there stands: do nothing. Where the author has written a ruling, it replaces the deputy's: change the text to match it, and delete that `\deputy` footnote.

How to revise:

- Change what the items require and nothing else. Do not restyle a sentence that no item touches; the author's phrasing is not yours to improve.
- Invent nothing. A new number is recomputed or sourced; a new reference is one the brief or an accepted item supplies.
- Compile with the build command in AGENTS.md.
- Append a section `## Turn 7 - revise` to `editorial/hedging/changelog.md` with one line for every item in the notes: `- 2.1 done - what changed, where`, or `- 2.3 not done - why`. No item goes unanswered.

## Files you may write

- `chapter_hedging_wiley.tex`
- `chapter_limits_wiley.tex`
- `editorial/hedging/changelog.md`
- `editorial/hedging/turns/t07-revise-claude.done.md` (required, last - see below)

Lines in these files that end with `% keep` are the author's own words. Leave each of
them exactly as it is, character for character.

Everything else in the repository is read-only for you in this turn, and so is everything
outside it. Do not run `git add`, `git commit`, `git push`, `git stash`, `git checkout` or any
other command that changes git state; read-only git commands (`log`, `diff`, `show`, `blame`)
are fine. The author's script, `turns.py`, commits your turn after checking it. Build only
with the command in AGENTS.md.

## Ending your turn

Your final action is to write `editorial/hedging/turns/t07-revise-claude.done.md`: three to eight lines of plain Markdown saying
what you did, what the next turn needs to know, and any question for the author.
`turns.py` is waiting for that file. Write it last, and only when the work is complete.

<!-- turns: base=9f33ecad52a0ce919f99e761dc060a2c6fef8c30 -->
<!-- turns: guard 18fd98f36332a9465328ad06493a6d626daa932c ../../newcommands.tex -->
<!-- turns: guard fcc120349080154a17508cfb408583d02ecfe138 ../../bibliography.bib -->