---
kind: critic
summary: Re-check the latest revision - changed passages only; sign off or list what remains.
---
Check the latest revision, changed passages only. The reading list gives the diff command.

1. Each item the changelog marks `done`: is it in fact done, and done correctly?
2. Did anything the author rejected, or left blank, get implemented anyway? Did any change appear that no item asked for? Compare the diff with the changelog line by line.
3. Do the new or changed numbers recompute? Do the changed derivations follow?
4. Does the chapter compile clean with the build command in AGENTS.md?
5. Some rulings begin with an agent's name in brackets: they were made in the author's place. Is each `\deputy` footnote at the passage it is about, and does it say truthfully what was decided and what was changed? The footnotes themselves are not a defect.

Report only what is still wrong, as numbered items. If nothing is wrong, write no items. Either way, end with the `VERDICT` line.
