# aihlpr.sty: the AI-HL-PR label for LaTeX

Draws the label in TikZ (no image files), prints a disclosure statement, and writes the disclosure into the PDF's document information when `hyperref` is loaded. Works with pdfLaTeX, LuaLaTeX and XeLaTeX.

## Install

Put `aihlpr.sty` next to your `.tex` file, or in your local `texmf` tree (`~/Library/texmf/tex/latex/aihlpr/` on macOS). On Overleaf, upload it to the project.

## Use

```latex
\usepackage{aihlpr}
\usepackage{hyperref}          % optional: adds the PDF metadata
\aihlprsetup{
  kind        = article,       % what to call the work in the statement
  involvement = assisted,      % assisted | modified | generated
  tools       = {Claude Opus 5.5 and GitHub Copilot},
  tasks       = {drafting text and editing},
  parts       = {sections 2 and 3},
  reviewer    = {Jamie Cross},
  review      = verified,      % verified | checked | none
}
```

In the document:

| Command | Output |
|---|---|
| `\aihlprbanner` | Cube and black bar with the phrase. `\aihlprbanner[reversed]` for the reversed version |
| `\aihlprlabel` | Cube and phrase in running text |
| `\aihlpricon[2em]` | The cube alone; `\aihlpriconreversed` for white on black |
| `\aihlprstatement` | The disclosure statement as a paragraph |
| `\aihlprstatementtext` | The statement text alone, for captions or footnotes |

Other keys: `labour = {...}` and `resources = {...}` change what is acknowledged; `statement = {...}` replaces the whole statement with your own wording; `metadata = false` stops the PDF metadata.

With `hyperref`, the PDF gets four extra document information entries, readable with `pdfinfo -custom` or any PDF library:

```
AIHLPR             AI uses Human Labour and Planetary Resources
AIHLPRInvolvement  assisted
AIHLPRSpec         https://github.com/AI-HL-PR/label
AIHLPRStatement    This article was produced with the assistance of AI ...
```

Call `\aihlprsetup` in the preamble: the metadata is fixed at `\begin{document}`.

See `example/example.tex` and `example/example.pdf`.

## Adding it to a document class

To offer the label as a class option, for example in `anthropos.cls`:

```latex
\newif\if@anthropos@aihlpr
\DeclareOption{aihlpr}{\@anthropos@aihlprtrue}
% ... after \ProcessOptions:
\if@anthropos@aihlpr
  \RequirePackage{aihlpr}
  % print the banner and statement at the end of the document
  \AtEndDocument{\par\vspace{2\baselineskip}\aihlprbanner\smallskip\aihlprstatement}
\fi
```

An author then writes `\documentclass[aihlpr]{anthropos}` and sets the details with `\aihlprsetup{...}`.
