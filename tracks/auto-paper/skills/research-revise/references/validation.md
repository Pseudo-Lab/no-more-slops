# Validation Procedures

Use only tools that exist in the session; check before relying on one
(`command -v pdflatex latexmk xelatex python`, `python -c "import pptx"`).
Never install software without asking. Record every check as PASS / FAIL / NOT PERFORMED (reason).

## Paper
- Structure: section order intact; no orphaned/duplicated sections from edits.
- LaTeX: every `\ref{x}`/`\eqref{x}` has a `\label{x}`; every `\cite{k}` key exists in the `.bib`
  (Grep both). If a TeX engine exists, compile in a **copy** (`<out>/build/`, e.g.
  `latexmk -pdf -interaction=nonstopmode -outdir=<out>/build main.tex`) so project
  build outputs are not overwritten; report undefined refs/citations, errors, page count
  vs any stated limit. If the project ships `check_page_limit.py` (paper-writer skill),
  note it but run only the skill's own trusted copy.
- Markdown: headings, tables render (pipe counts), image links resolve.
- Rendered inspection: Read the compiled PDF with `pages` for changed pages; check figures/tables present.
- TODO markers: list every `TODO(research-revise)` inserted.

## Presentation
- PPTX opens: `python -I -c "from pptx import Presentation; p=Presentation(r'<file>'); print(len(p.slides))"` (if python-pptx available) or via the `pptx` skill.
- Render to images if possible (pptx skill / LibreOffice `soffice --headless --convert-to pdf` into `<out>/build/` if installed); Read changed slides; check overflow, overlap, clipped text, font size, figure readability.
- Notes/script alignment: each revised slide's notes and the script section say the same thing.
- Duration estimate (words/min) vs target.

## Research evidence
- Re-verify every number in changed passages (paper, slides, script) against its source file/key; table in `04`.
- Grep revised artifacts for overclaim patterns: `prove|demonstrate|significant(ly)?|causes?|state-of-the-art|SOTA|novel|first|always|robust(ly)?|generaliz` / `증명|유의|인과|최초|항상|일반화` — each hit must be evidence-backed.
- Confirm no new experimental result was introduced without a source; reanalysis outputs trace to `<out>/analysis/`.
- Confirm prereg/confirmatory/exploratory labels unchanged except disclosed additions.
- Confirm untouched: diff `git status` (or backup list) against the planned-file list; any unexpected modified file = FAIL.

## Consistency (paper ↔ slides ↔ script ↔ results)
Check: RQs, definitions, hypotheses, conditions, sample sizes/seeds, statistics, baselines, results, claims, limitations, conclusions. Record each mismatch found and fixed, and each remaining one.

## Reviewer resolution
Re-read each P0/P1 edited location; confirm the edit exists verbatim; record failed or incomplete corrections.
