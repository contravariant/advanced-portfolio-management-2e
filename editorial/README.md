# editorial/ - writing this book in turns

A unit of work (a chapter, a section, a group of files) goes through a sequence
of turns: writer agents and critic agents from different model families, with
you ruling on every proposal and reading last. One script runs the sequence,
checks after each turn that the agent changed only what it was allowed to, and
commits and pushes each turn to GitHub.

    editorial/
    ├── turns.py        the script (Python 3.8+, nothing to install)
    ├── turns.ini       the roster, and where the book is
    ├── roles/          the instruction for each role; edit them, add your own
    ├── plans/          sequences to start from: apm-revise, apm-new, apm-polish
    ├── templates/      the brief template
    └── <unit>/         one folder per unit of work, created by `new`
        ├── brief.md        you: what the unit must achieve
        ├── plan.txt        you: which files may change, and the turns
        ├── decisions.md    you: accept / reject / modify, per item
        ├── changelog.md    writers: what changed and why
        ├── notes/          one file per critic turn
        └── turns/          each turn's task and handoff

`AGENTS.md` in the repository root is the rulebook every agent reads.

## Read the whole book, change only some files

That is what a unit's `plan.txt` says, in its first lines:

    edit: chapter_hedging_wiley.tex, chapter_limits_wiley.tex
    read: book

- `edit:` names the files writers may modify. Everything else in the repository
  is read-only for every agent, and the script refuses a turn that changed
  anything else. Critics can never change a `.tex` file at all.
- `read:` says what agents are told to read first. `book` is every file that
  `APC_2nd.tex` includes, in order (about 100,000 words; the appendix is a third
  of it). Leave the line out and the whole book is the default. To narrow it:

      read: book, !appendix_thematicfactors_wiley.tex, !chapter_*_appendix.tex
      read: chapter_factorintro_wiley.tex, chapter_factoradvanced_wiley.tex

  Agents can still open any other file if they need to check something.

The two files the book loads from outside the repository, `../../newcommands.tex`
and `../../bibliography.bib`, are fingerprinted before each turn; a turn that
changed either is refused.

## A unit from start to finish

    python3 editorial/turns.py doctor
    python3 editorial/turns.py new hedging --edit chapter_hedging_wiley.tex
    #   write editorial/hedging/brief.md; adjust editorial/hedging/plan.txt
    python3 editorial/turns.py run hedging        # takes turns until one of yours
    #   rule on the items in editorial/hedging/decisions.md
    python3 editorial/turns.py done hedging
    python3 editorial/turns.py run hedging
    #   read; edit the text yourself if you like
    python3 editorial/turns.py done hedging
    gh pr ready turns/hedging && gh pr merge turns/hedging --merge
    git switch main && git pull

`new` uses the `apm-revise` plan unless you pass `--plan apm-new` (a stub that
needs drafting) or `--plan apm-polish` (style only). Other commands: `status
<unit>`, `next <unit>` (one turn), `task <unit> [N]` (print a task without
running it), `undo <unit>` (revert the last turn, history kept).

## Your two turns

**decide** - before any text changes. The script lists every critic proposal in
`editorial/<unit>/decisions.md`, one line each, ending in `=>`. After each, write
`accept`, `reject`, or `modify: <what to do instead>`. A line left blank is not
implemented. The evidence for each item is in `editorial/<unit>/notes/`. The
reviser carries out your rulings and nothing else; `verify` checks that it did.

**read** - after the text changed. There is no prompt per edit: you review the
diff, and merging the pull request is the approval. `main` is untouched until
then. The script prints these with the right names filled in:

    git diff --word-diff hedging-v0 -- chapter_hedging_wiley.tex
    git restore -p --source=hedging-v0 -- chapter_hedging_wiley.tex

The first shows every change since your text, word by word (a paragraph is one
line here, so a plain diff is hard to read). The second walks through the
changes; `y` takes that one back. You can also just edit the file. A `tighten`
or `draft` turn has no rulings behind it, so this diff is the only check on it.

## A deputy for your decisions

Put a `deputy` after your turn, and it rules on what you left blank:

    you      decide
    grok     deputy
    claude   revise

It learns how you rule from your past `decisions.md` files. Its rulings are written in
the same list, as `=> [grok] accept - reason`, with a `?` where it was not sure of you.
The reviser carries them out and marks each one in the text with a red footnote, rejected
items included. The script sends a turn back when a ruling or a footnote is missing, or
when a footnote is somewhere LaTeX would not print it.

At your next `decide` turn the same decisions are listed under "Decided in your place".
Write only where you disagree. When you close that turn, or a `read` turn, the others
become final and their footnotes disappear; `undo` brings them back. Without a `you
decide` before it, the deputy rules on every item. Use an agent that did not write the
text. To print the book without the footnotes, see `\deputy` in `APC_2nd.tex`.

## Before the first run

The script needs a clean working tree, so that it can tell an agent's changes
from yours. Save a checkpoint of your own work first:

    git add -A && git commit -m "checkpoint before turns" && git push

and put anything that should never be committed in `.gitignore`. While an agent
is taking a turn, do not edit files in this folder tree: your edit would look
like the agent's. Edit during your own gates, or between turns and commit.

`% keep` at the end of a source line protects that line from every writer turn.
A paragraph here is usually one line, so that protects the paragraph; to protect
one sentence, put it on a line of its own first.

The full guide, with the Herdr setup and the other transports, is
`N-Agent_Book_Chapter_Guide.html` in `_STABLEPROJECTS/n_agent_book_guide/`.
