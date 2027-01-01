---
kind: writer
summary: Revise the draft against the critics' notes and the author's decisions.
---
Revise `{draft}` in response to the critics' notes listed above.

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
- Append a section `## Turn {turn} - revise` to `{changelog}` with one line for every item in the notes: `- 2.1 done - what changed, where`, or `- 2.3 not done - why`. No item goes unanswered.
