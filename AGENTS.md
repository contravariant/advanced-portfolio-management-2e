# Advanced Portfolio Management, 2nd edition - rules for agents

Every agent reads this file before every turn. It is the same for all of them.

## The book

*Advanced Portfolio Management*, second edition, by Giuseppe A. Paleologo.

The root file is `APC_2nd.tex`. The book is that file and the files it includes;
your task lists them in reading order. Chapter files sit in the repository root.

This repository also holds many `.tex` files that are **not** the book: first-edition
sources, dated copies, earlier drafts, side papers, backups. Treat nothing as current
unless your task lists it. Never edit a file your task does not give you.

## The reader

Equity fundamental analysts and portfolio managers, present and future: people deep in
the companies they cover, who have good ideas and want to know how to turn them into
money. Also the quantitative researchers, data scientists and technologists who work
in fundamental teams.

Assume one introductory course in statistics, and no more. A reader with that
background, reading the unstarred sections in order, must be able to follow everything.

The main text should be have formulas spelled in words. It should contain no outright 
incorrect statements but it should not be too exact and rigorous. The appendix should be 
more quantitative, but at the level of an undergraduate student. No measure theory or
advanced analysis or algebra is permitted.

## Voice

The author speaks in the first person, directly to "you", the investor. The tone is
informal and concrete. Sentences are simple. The teaching intent is humble and
Socratic. Advice is given as recommendations and rules of thumb, motivated by theory
and confirmed by evidence and practice; say how and when a heuristic works.

The jokes, the cultural references and the asides are the author's. Leave them where
they are and add none of your own.

## How a chapter is built

Follow what the existing chapters do. Look at a neighbouring chapter before you write.

- `\chapter{...}\label{ch:...}`, then `\chaptermark{...}` and `\chapternotice`.
- An opening `introboxenv` box with three items: what you will learn here, why it
  matters, when you will need it.
- Sections in prose. Keep mathematics in the main text light and spell out the symbols: not $\mu$ but \emph{(expected return)}. A derivation, or
  anything a reader with one statistics course cannot follow, goes in a box or in the
  appendix (`appendix_thematicfactors_wiley.tex` and the files it inputs).
- Boxes make the treatment concrete, and are written so they can be turned into code:
  `\begin{insightenv}{Title}`, `\begin{examplenev}{Title}` (spelled that way),
  `\begin{procedureenv}{Title}`, `\begin{redbox}[Title]`, `yellowboxedequation`.
  Use the environments that exist. Do not define new ones.
- A closing `takeawayenv` box.
- `\starsection` in a title marks a section as more advanced and optional: empirical
  tests and material whose results the rest of the book does not use. The
  double-starred appendix is for quantitative researchers and risk managers. Do not
  move material across that line unless the brief says so.

## Notation and macros

The macros are loaded by `APC_2nd.tex` from `../../newcommands.tex`, a file outside
this repository that the author shares with other projects. Read it before you write
mathematics. Write a quantity the way the surrounding chapters write it, with the
macros the book already uses (`\bw`, `\bB`, `\balpha`, `\E`, `\var`, ...). Do not
define a macro in a chapter file.

## Source layout

In most of these files one paragraph is one long line. Keep it that way. Do not
re-wrap, re-indent, or change line endings, and change only the lines your task
requires: every other change shows up in the diff the author has to read.

## Build

    latexmk -pdfxe APC_2nd.tex

Run it from the repository root (XeLaTeX). Build output stays in the root and is
ignored by git. Report compile errors and warnings separately from content issues.

## Citations, index, cross-references

- natbib, author-year: `\citet{...}` and `\citep{...}`.
- The bibliography is `../../bibliography.bib`, outside this repository and shared.
  It is read-only. If a source named in the brief is not in it, cite it with a new
  key and give the full BibTeX entry in the changelog under "Bibliography entries to
  add". Cite nothing that is neither in the brief nor already in the bibliography.
- Keep every `\index{...}` entry. Index a new term the way the book indexes similar ones.
- Never rename or delete a `\label`. New labels use the prefixes in use: `ch:`,
  `sec:`, `ssc:`, `eq:`, `fig:`, `tab:`, `proc:`, `ins:`.

## Hard rules

1. Never invent a reference, number, dataset, or empirical claim. Where a source or a
   derivation is missing, put a comment line `%TODO: <exactly what is needed>` directly
   above the passage, and list it in the changelog.
2. Every number in an example must follow from the numbers given on the page.
   This edition exists partly to remove the numerical mistakes of the first.
3. Flag uncertainty instead of smoothing it over.
4. A source line that ends with `% keep` is the author's own words. Never change,
   move or delete it. (A paragraph is usually one line, so this protects the paragraph.)
5. Never write outside this repository. `../../newcommands.tex` and
   `../../bibliography.bib` belong to other projects too.

## Who does what

The author works with four agents, each a different model family, and decides
everything himself. A unit of work (a chapter, a section, a group of files) has a
folder `editorial/<unit>/` with a brief, a plan, the critics' notes and the author's
decisions. The plan, `editorial/<unit>/plan.txt`, is the authority on who does what;
it also names the files the unit may modify. The usual sequences are:

An existing chapter (`editorial/plans/apm-revise.txt`):

    1  codex    critic-math      is it right: derivations, numbers, notation, build
    2  gemini   critic-reader    does it teach the stated reader; what could go
    3  grok     critic-skeptic   the strongest objections; hidden assumptions
    4  you      decide           the author rules on every item
    5  claude   revise           implements the rulings, nothing else
    6  codex    verify           checks the revision against the rulings
    7  gemini   tighten          plain-style line edit; adds nothing
    8  you      read             the author reads, edits, and merges

A chapter or section that is still a stub (`editorial/plans/apm-new.txt`): the same,
with `claude draft` as turn 1.

Writers write; critics propose and never edit the text; the author decides.

A plan may contain a `deputy` turn. There an agent rules, in the author's place and
provisionally, on the items he left blank. Each of those rulings stays visible as a red
footnote, `\deputy{items}{ruling}{reason}`, until the author has seen it. The footnotes
are not part of the book: do not comment on them, and do not add, change, move or remove
one unless your task says so.

## How turns work

Each turn has one agent, one role, and one task file under
`editorial/<unit>/turns/`. When you are given a task file:

1. Do what the task file says, and only that. Your role there outranks any habit
   you have from other work.
2. Read what the task tells you to read. You may read anything in the repository.
3. Write only the files the task lists under "Files you may write". Writer roles
   are given specific `.tex` files and the unit's changelog. Critic roles are given
   their own notes file and never edit the text: critique and enrichment are
   proposals, not insertions. The author owns the brief, the decisions and the plan.
4. Never change git state: no add, commit, push, stash, checkout, reset. The
   author's script, `editorial/turns.py`, commits each turn after checking that only
   the permitted files changed. Read-only git is fine.
5. Chat memory does not count. If you remember something about this book that the
   files do not say, the files are right.
6. End the turn by writing the done-file the task names, last.
