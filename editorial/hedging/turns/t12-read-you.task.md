# Task - hedging - turn 12 of 12 - read - you

Your turn, and the last word.

Read `chapter_hedging_wiley.tex`, `chapter_limits_wiley.tex` as a reader would, not as a manager of agents. The agents are good at correctness and coverage. Whether the chapter teaches, and whether it sounds like you, is yours to judge.

- Edit the draft directly wherever you want. Your edits are committed under your name and tagged as a new version.
- End any line you want protected from future turns with `% keep`.
- A red footnote, `\deputy{...}{...}{...}`, is a decision that an agent took in your place. If you disagree, change the text. Closing this turn makes the others final and removes the footnotes.
- `editorial/hedging/changelog.md` says what each writer turn changed and why. `python3 editorial/turns.py status hedging` shows how many errors each round of critics found.
- If the chapter needs more work, add turns to the end of `editorial/hedging/plan.txt` before closing this gate, and `turns.py` continues with them.

When you are finished:

    python3 editorial/turns.py done hedging

## What the agents changed

Every change since hedging-v0 (your text):

    git diff --word-diff hedging-v0 -- chapter_hedging_wiley.tex chapter_limits_wiley.tex

The last writer turn alone:

    git diff --word-diff hedging-v4 hedging-v5 -- chapter_hedging_wiley.tex chapter_limits_wiley.tex

Take changes back one at a time (y takes that one back):

    git restore -p --source=hedging-v0 -- chapter_hedging_wiley.tex chapter_limits_wiley.tex

