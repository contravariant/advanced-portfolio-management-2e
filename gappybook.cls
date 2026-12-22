\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{gappybook}[2026/12/22 v1.2 Personal book class with selectable fonts]

% =====================================================================
%  gappybook.cls -- personal book class for long-form research projects.
%
%  Usage:
%      \documentclass{gappybook}          % defaults to 11pt, Lucida Bright
%      \documentclass[12pt,twoside,font=palatino]{gappybook}
%      \documentclass[font=libertinepress]{gappybook}
%      \documentclass[linespacing=1.5]{gappybook}   % wider line spacing
%
%  Fonts: lucidabright (default), palatino, libertine, times,
%  computermodern, libertinepress. Bare names such as [palatino] also work.
%  Other options are forwarded to the standard book class.
%  Palatino and Times use TeX Gyre Pagella and Termes; Computer Modern
%  uses Latin Modern. Linux Libertine is paired with Libertinus Math.
%  Each choice sets the main, sans, monospace, and math fonts.
%
%  Line spacing: linespacing=<x> sets the lines of the running text <x>
%  times as far apart as the default, e.g. linespacing=1.5. The default
%  is 1 and changes nothing. Footnotes, floats (figures, tables and
%  their captions) and the text inside tcolorbox boxes keep the default
%  spacing. The option is not called "spacing" because microtype reads
%  a class option of that name as its own.
%
%  Font directory: by default the Lucida OpenType faces are looked up
%  in "../lucidaot/" relative to the main file.  To point elsewhere,
%  define \fontpath BEFORE \documentclass, e.g.
%      \def\fontpath{/abs/path/to/lucidaot/}
%      \documentclass{gappybook}
%
%  Libertine Press uses the laptop's /Users/gappy/Library/Fonts/ files.
%  Override that directory (including its trailing slash) with
%      \def\libertinepresspath{/abs/path/to/LibertinePress/}
%      \documentclass[font=libertinepress]{gappybook}
%  Required faces: LibertinePress-{Regular,Italic,Bold,BoldItalic,Mono,Math}.ttf.
%  Its sans face is Linux Biolinum, as for the libertine option.
% =====================================================================

% =====================================================================
%  PORTING TO ANOTHER MACHINE
%
%  Copy this class and any locally licensed fonts used by your selection
%  (Lucida or Libertine Press). The other choices use TeX Live fonts.
%  The texmf symlink and the shell TEXINPUTS that
%  make this class discoverable are local to each machine and do NOT sync
%  (e.g. via Google Drive), so redo the setup once on the new machine:
%
%  1. Copy the shared files into your projects root -- the folder that is
%     the PARENT of each document's folder:
%         <projects-root>/gappybook.cls
%         <projects-root>/lucidaot/         (the licensed *.otf files)
%     The class looks for fonts in "../lucidaot/" relative to each
%     document, so every project must sit exactly one level below
%     <projects-root>.  Lucida is a commercial font: copy your own
%     licensed OTFs -- TeX will not install or download them for you.
%     (To keep fonts elsewhere, set \def\fontpath{...} before
%     \documentclass instead.)
%
%  2. Make the class discoverable in EVERY tool -- terminal and GUI
%     editors such as Texpad/Texifier, which do not read your shell
%     profile.  Install it into your personal TeX tree; locate it with
%         kpsewhich -var-value TEXMFHOME
%     (macOS/MacTeX: ~/Library/texmf ; Linux/TeX Live: ~/texmf), then
%         mkdir -p "<TEXMFHOME>/tex/latex/local"
%         ln -s "<projects-root>/gappybook.cls" \
%               "<TEXMFHOME>/tex/latex/local/gappybook.cls"
%     A plain copy works too; a symlink keeps a single source of truth.
%     No mktexlsr/texhash is needed for files under TEXMFHOME.
%
%  3. Optional, terminal only: to also find shared .sty/.bib files kept
%     in the projects root, add to your shell profile (e.g. ~/.zshrc):
%         export TEXINPUTS=".:<projects-root>:$TEXINPUTS"
%
%  4. Compile with xelatex or lualatex for all six font choices;
%     two passes resolve \cite/\ref. Under pdflatex, palatino, times,
%     libertine and computermodern use their Type 1 counterparts.
%     Lucida retains the historical newpx fallback, with a warning.
%     Libertine Press requires xelatex or lualatex.
% =====================================================================

% ---- Class options: fonts plus the standard book options ------------
\RequirePackage{kvoptions}
\SetupKeyvalOptions{family=gappybook,prefix=gappybook@}
\DeclareStringOption[lucidabright]{font}
\DeclareVoidOption{lucidabright}{\def\gappybook@font{lucidabright}}
\DeclareVoidOption{palatino}{\def\gappybook@font{palatino}}
\DeclareVoidOption{libertine}{\def\gappybook@font{libertine}}
\DeclareVoidOption{times}{\def\gappybook@font{times}}
\DeclareVoidOption{computermodern}{\def\gappybook@font{computermodern}}
\DeclareVoidOption{libertinepress}{\def\gappybook@font{libertinepress}}
\DeclareStringOption[1]{linespacing}
\PassOptionsToClass{11pt}{book}
\DeclareDefaultOption{\PassOptionsToClass{\CurrentOption}{book}}
\ProcessKeyvalOptions*
\@for\gappybook@candidate:=lucidabright,palatino,libertine,times,computermodern,libertinepress\do{%
  \expandafter\let\csname gappybook@valid@\gappybook@candidate\endcsname\@empty
}
\@ifundefined{gappybook@valid@\gappybook@font}{%
  \ClassError{gappybook}{Unknown font `\gappybook@font'}{%
    Choose lucidabright, palatino, libertine, times, computermodern,
    or libertinepress using font=<name>.}%
  \def\gappybook@font{lucidabright}%
}{}
\LoadClass{book}

% ---- Page geometry --------------------------------------------------
\RequirePackage[margin=1in]{geometry}

% ---- Engine detection (pdfTeX vs. Xe/LuaTeX) ------------------------
\RequirePackage{iftex}

% ---- Mathematics ----------------------------------------------------
\RequirePackage{amsmath,amssymb,amsthm,mathtools}

% ---- Tables, floats, algorithms, misc -------------------------------
\RequirePackage{booktabs}
\RequirePackage{algorithm}
\RequirePackage{algpseudocode}
\floatname{algorithm}{Pseudocode}
\RequirePackage{microtype}
\RequirePackage{pgfplots}
\RequirePackage{pgfplotstable}
\RequirePackage[most]{tcolorbox}
\RequirePackage{float}
\RequirePackage{needspace}

% ---- Line spacing ---------------------------------------------------
% linespacing=<x> sets the lines of the running text <x> times as far
% apart as the default. At the default, 1, nothing is loaded and nothing
% changes. This block has to stay before hyperref: setspace loaded after
% hyperref removes the targets of the footnote links.
\ExplSyntaxOn
\exp_args:Nno \regex_match:nnTF { \A (\d+\.?\d*|\.\d+) \Z } { \gappybook@linespacing }
  { \@tempswatrue } { \@tempswafalse }
\ExplSyntaxOff
\if@tempswa\ifdim\gappybook@linespacing\p@>\z@\else\@tempswafalse\fi\fi
\if@tempswa\else
  \ClassError{gappybook}{Invalid line spacing `\gappybook@linespacing'}{%
    Give a positive number: linespacing=1.5 sets the lines 1.5 times as
    far apart as the default.}%
  \def\gappybook@linespacing{1}%
\fi
\ifdim\gappybook@linespacing\p@=\p@\else
  \RequirePackage{setspace}
  \setstretch{\gappybook@linespacing}
  % setspace keeps footnotes and ordinary floats at the default spacing.
  % Do the same for floats placed with [H] (float package) and for the
  % text inside tcolorbox boxes, so that no float or box grows taller
  % than the page it fits on at the default spacing.
  \let\gappybook@floatboxreset\@floatboxreset
  \def\@floatboxreset{%
    \def\baselinestretch{\setspace@singlespace}\gappybook@floatboxreset}
  \tcbset{every box/.append style={
    fonttitle=\setstretch{\setspace@singlespace},
    fontupper=\setstretch{\setspace@singlespace},
    fontlower=\setstretch{\setspace@singlespace}}}
\fi

\RequirePackage{hyperref}
\RequirePackage{empheq}
\RequirePackage{environ}

\pgfplotsset{compat=1.18}
\hypersetup{colorlinks=true,linkcolor=blue,citecolor=blue,urlcolor=blue}

% ---- Fonts ----------------------------------------------------------
% Override local font directories before \documentclass.
\providecommand{\fontpath}{../lucidaot/}
\providecommand{\libertinepresspath}{/Users/gappy/Library/Fonts/}
\ifPDFTeX
  \RequirePackage[T1]{fontenc}
  \def\gappybook@load@palatino{%
    \RequirePackage{newpxtext}%
    \RequirePackage{newpxmath}%
  }
  \def\gappybook@load@lucidabright{%
    \ClassWarningNoLine{gappybook}{Lucida Bright requires XeLaTeX or
      LuaLaTeX. Using the historical Palatino fallback under pdfLaTeX}%
    \gappybook@load@palatino
  }
  \def\gappybook@load@times{%
    \RequirePackage{newtxtext}%
    \RequirePackage{newtxmath}%
  }
  \def\gappybook@load@libertine{%
    \RequirePackage{libertine}%
    \RequirePackage[libertine]{newtxmath}%
  }
  \def\gappybook@load@computermodern{\RequirePackage{lmodern}}
  \def\gappybook@load@libertinepress{%
    \ClassError{gappybook}{Libertine Press requires XeLaTeX or LuaLaTeX}{%
      Compile with xelatex or lualatex to load the Libertine Press TTF files.}%
  }
\else
  \RequirePackage{fontspec}
  \RequirePackage{unicode-math}
  \defaultfontfeatures{Ligatures=TeX}
  % Guard against Lucida/unicode-math symbol clashes.
  \let\eth\relax
  \let\backepsilon\relax
  \let\digamma\relax
  \let\smallsetminus\relax
  % Lucida retains its original sizing and display-face commands.
  \def\gappybook@load@lucidabright{%
    \defaultfontfeatures{Ligatures=TeX,Scale=.92}%
    \setmainfont[
      Path=\fontpath,
      UprightFont     = LucidaBrightOT.otf,
      ItalicFont      = LucidaBrightOT-Italic.otf,
      BoldFont        = LucidaBrightOT-Demi.otf,
      BoldItalicFont  = LucidaBrightOT-DemiItalic.otf
    ]{LucidaBrightOT}
    \setsansfont[
      Path=\fontpath,
      UprightFont     = LucidaSansOT.otf,
      ItalicFont      = LucidaSansOT-Italic.otf,
      BoldFont        = LucidaSansOT-Demi.otf,
      BoldItalicFont  = LucidaSansOT-DemiItalic.otf
    ]{LucidaSansOT}
    \setmonofont[
      Path=\fontpath
    ]{LucidaSansTypewriterOT.otf}
    % ==== MATH ====
    \setmathfont[
      Path=\fontpath,
      BoldFont = LucidaBrightMathOT-Demi.otf
    ]{LucidaBrightMathOT.otf}
    % ==== EXTRA DISPLAY FACES ====
    \newfontface\LucidaBlackletter[ Path=\fontpath ]{LucidaBlackletterOT.otf}
    \newfontface\LucidaCalligraphy[ Path=\fontpath ]{LucidaCalligraphyOT.otf}
    \newfontface\LucidaHandwriting[ Path=\fontpath ]{LucidaHandwritingOT.otf}
  }
  % TeX Gyre families use the same filename suffixes for all four faces.
  \def\gappybook@gyrefont#1#2{%
    #1[Extension=.otf,UprightFont=*-regular,ItalicFont=*-italic,
       BoldFont=*-bold,BoldItalicFont=*-bolditalic]{#2}%
  }
  \def\gappybook@gyrecompanions{%
    \gappybook@gyrefont\setsansfont{texgyreheros}%
    \gappybook@gyrefont\setmonofont{texgyrecursor}%
  }
  \def\gappybook@load@palatino{%
    \gappybook@gyrefont\setmainfont{texgyrepagella}%
    \gappybook@gyrecompanions
    \setmathfont{texgyrepagella-math.otf}%
  }
  \def\gappybook@load@times{%
    \gappybook@gyrefont\setmainfont{texgyretermes}%
    \gappybook@gyrecompanions
    \setmathfont{texgyretermes-math.otf}%
  }
  \def\gappybook@biolinum{%
    \setsansfont[ItalicFont=LinBiolinum_RI.otf,
      BoldFont=LinBiolinum_RB.otf,
      BoldItalicFont=LinBiolinum_RBO.otf]{LinBiolinum_R.otf}%
  }
  \def\gappybook@load@libertine{%
    \setmainfont[ItalicFont=LinLibertine_RI.otf,
      BoldFont=LinLibertine_RB.otf,
      BoldItalicFont=LinLibertine_RBI.otf]{LinLibertine_R.otf}%
    \gappybook@biolinum
    \setmonofont[ItalicFont=LinLibertine_MO.otf,
      BoldFont=LinLibertine_MB.otf,
      BoldItalicFont=LinLibertine_MBO.otf]{LinLibertine_M.otf}%
    \setmathfont{LibertinusMath-Regular.otf}%
  }
  \def\gappybook@load@computermodern{%
    \gappybook@gyrefont\setmainfont{lmroman10}%
    \setsansfont[ItalicFont=lmsans10-oblique.otf,
      BoldFont=lmsans10-bold.otf,
      BoldItalicFont=lmsans10-boldoblique.otf]{lmsans10-regular.otf}%
    \setmonofont[ItalicFont=lmmono10-italic.otf,
      BoldFont=lmmonolt10-bold.otf,
      BoldItalicFont=lmmonolt10-boldoblique.otf]{lmmono10-regular.otf}%
    \setmathfont{latinmodern-math.otf}%
  }
  \def\gappybook@load@libertinepress{%
    \setmainfont[Path=\libertinepresspath,
      ItalicFont=LibertinePress-Italic.ttf,
      BoldFont=LibertinePress-Bold.ttf,
      BoldItalicFont=LibertinePress-BoldItalic.ttf]{LibertinePress-Regular.ttf}%
    \gappybook@biolinum
    \setmonofont[Path=\libertinepresspath]{LibertinePress-Mono.ttf}%
    \setmathfont[Path=\libertinepresspath]{LibertinePress-Math.ttf}%
  }
\fi
\csname gappybook@load@\gappybook@font\endcsname

% ---- Colored callout boxes ------------------------------------------
\newtcolorbox{redbox}[1][] {
  enhanced,
  breakable,
  colback=red!10,
  colframe=red!50!black,
  boxrule=0.6pt,
  arc=2pt,
  left=8pt,
  right=8pt,
  top=6pt,
  bottom=6pt,
  before skip=8pt,
  after skip=8pt,
  title=\textit{#1}
}

\NewEnviron{yellowboxedequation}{%
  \begin{empheq}[box=\fcolorbox{yellow!50!black}{yellow!10}]{equation}
  \BODY
  \end{empheq}%
}

% Multi-line version: works like align (& and \\, one number per line,
% \nonumber and \label on any line). The starred form has no numbers.
\NewEnviron{yellowboxedalign}{%
  \begin{empheq}[box=\fcolorbox{yellow!50!black}{yellow!10}]{align}
  \BODY
  \end{empheq}%
}
\NewEnviron{yellowboxedalign*}{%
  \begin{empheq}[box=\fcolorbox{yellow!50!black}{yellow!10}]{align*}
  \BODY
  \end{empheq}%
}

% ---- General math shortcuts -----------------------------------------
\newcommand{\dd}{\mathrm{d}}
\newcommand{\E}{\mathbb{E}}
\newcommand{\R}{\mathbb{R}}
\newcommand{\1}{\mathbf{1}}
\newcommand{\sharpe}{\text{SR}}

% ---- TikZ -----------------------------------------------------------
\RequirePackage{tikz}
\usetikzlibrary{arrows.meta}

\endinput
