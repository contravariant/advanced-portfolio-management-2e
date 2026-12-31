---
kind: author
summary: Your gate - read the chapter as a reader; edit freely; close the chapter.
---
Your turn, and the last word.

Read `{draft}` as a reader would, not as a manager of agents. The agents are good at correctness and coverage. Whether the chapter teaches, and whether it sounds like you, is yours to judge.

- Edit the draft directly wherever you want. Your edits are committed under your name and tagged as a new version.
- End any line you want protected from future turns with `% keep`.
- A red footnote, `\deputy{...}{...}{...}`, is a decision that an agent took in your place. If you disagree, change the text. Closing this turn makes the others final and removes the footnotes.
- `{changelog}` says what each writer turn changed and why. `python3 turns.py status {chapter}` shows how many errors each round of critics found.
- If the chapter needs more work, add turns to the end of `{dir}/plan.txt` before closing this gate, and `turns.py` continues with them.

When you are finished:

    python3 turns.py done {chapter}
