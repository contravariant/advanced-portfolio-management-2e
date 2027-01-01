---
kind: author
summary: Your gate - rule on each item: accept, reject, or modify.
---
Your turn. This is the step that keeps the book yours.

Open `{decisions}`. Under `## Turn {turn} - your decisions` `turns.py` has listed every numbered item from this round's critics. The notes themselves, with the evidence, are in `{notes}/`.

After each `=>` write one of:

    accept
    reject
    modify: <what to do instead>

- Items you leave blank are not implemented, unless the next turn of the plan is a `deputy`: then an agent rules on them in your place, and each of its rulings becomes a red footnote in the text.
- Decisions that a deputy has already taken are listed at the end, under "Decided in your place". Write there only where you disagree. The rest stands, and its footnotes go when you close this turn.
- `modify: shorten, but keep my first sentence verbatim` is a legitimate ruling. So is rejecting something correct because it dilutes the chapter.
- To protect a sentence from every later turn, end its line in the draft with `% keep`. `turns.py` refuses any writer turn that alters such a line.
- You may edit anything else while the gate is open: the draft, the brief, the remaining lines of `plan.txt`.

When you are finished:

    python3 turns.py done {chapter}
