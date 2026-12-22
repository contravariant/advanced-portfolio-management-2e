# Task - riskperformancetour - turn 7 of 11 - decide - you

Your turn. This is the step that keeps the book yours.

Open `editorial/riskperformancetour/decisions.md`. Under `## Turn 7 - your decisions` `turns.py` has listed every numbered item from this round's critics. The notes themselves, with the evidence, are in `editorial/riskperformancetour/notes/`.

After each `=>` write one of:

    accept
    reject
    modify: <what to do instead>

- Items you leave blank are not implemented.
- `modify: shorten, but keep my first sentence verbatim` is a legitimate ruling. So is rejecting something correct because it dilutes the chapter.
- To protect a sentence from every later turn, end its line in the draft with `% keep`. `turns.py` refuses any writer turn that alters such a line.
- You may edit anything else while the gate is open: the draft, the brief, the remaining lines of `plan.txt`.

When you are finished:

    python3 editorial/turns.py done riskperformancetour
