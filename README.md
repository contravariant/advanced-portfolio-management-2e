# Advanced Portfolio Management, 2nd edition

Source files for the second edition of *Advanced Portfolio Management* by Giuseppe A. Paleologo.

This is a private working repository. All rights are reserved; no license to reproduce or distribute the manuscript is granted.

## Main document

The current book entry point is `APC_2nd.tex`. Chapter source files are in the repository root. The book reads the shared bibliography at `../../bibliography.bib` (in `latex_old`); the project-local `bibliography.bib` links to that same file. Figures and their supporting data/scripts are under `figures/`.

## Build

A TeX Live installation with XeLaTeX and `latexmk` is recommended. From the repository root:

```sh
latexmk -pdfxe APC_2nd.tex
```

To remove generated build files:

```sh
latexmk -C APC_2nd.tex
```

The custom `gappybook.cls` class and both command-definition files used by the main document are included in the repository. Building from another checkout also requires the shared bibliography at the relative path above.

## Version-control routine

After editing, inspect and save a checkpoint with:

```sh
git status
git diff
git add -A
git commit -m "Describe the book changes"
git push
```

The large `figures/ShortInterest_HF/short_hist.csv` dataset is managed by Git LFS. Install Git LFS before cloning on a new computer.

