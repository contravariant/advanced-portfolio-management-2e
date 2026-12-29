# Task - understandfactors - turn 13 of 13 - read - you

Your turn, and the last word.

Read `chapter_factoradvanced_wiley.tex` as a reader would, not as a manager of agents. The agents are good at correctness and coverage. Whether the chapter teaches, and whether it sounds like you, is yours to judge.

- Edit the draft directly wherever you want. Your edits are committed under your name and tagged as a new version.
- End any line you want protected from future turns with `% keep`.
- `editorial/understandfactors/changelog.md` says what each writer turn changed and why. `python3 editorial/turns.py status understandfactors` shows how many errors each round of critics found.
- If the chapter needs more work, add turns to the end of `editorial/understandfactors/plan.txt` before closing this gate, and `turns.py` continues with them.

When you are finished:

    python3 editorial/turns.py done understandfactors

## What the agents changed

Every change since understandfactors-v0 (your text):

    git diff --word-diff understandfactors-v0 -- chapter_factoradvanced_wiley.tex

The last writer turn alone:

    git diff --word-diff understandfactors-v4 understandfactors-v5 -- chapter_factoradvanced_wiley.tex

Take changes back one at a time (y takes that one back):

    git restore -p --source=understandfactors-v0 -- chapter_factoradvanced_wiley.tex

