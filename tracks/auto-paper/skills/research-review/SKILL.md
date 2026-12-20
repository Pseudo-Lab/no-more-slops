---
name: research-review
description: "Manually invoked. Adversarial multidisciplinary pre-review of the research project in the current working directory. Auto-discovers the paper, slides, speaker script, RQs/hypotheses, preregistration, results, configs, evaluation code and literature notes; builds a shared evidence inventory; then runs six genuinely independent reviewers (Master's, PhD, PI, Senior Professor, Field-Leading Scholar, Adversarial Reviewer), seven scientific audits, a synthesis, a P0-P3 revision roadmap and a predicted Q&A bank. Writes Korean reports (English technical terms kept) to reviews/research-review-YYYYMMDD-HHMM/. Read-only toward research artifacts: never edits the paper/slides/code/results, never runs experiments, never invents results, references or locations. Usage - /research-review [free-text focus, e.g. 'focus on methodology and novelty' | 'paper and slides for a 10-minute presentation' | 'only PI, senior professor, and field-leading scholar' | 'out: <dir>']"
argument-hint: "[focus / reviewer subset / presentation length / out:<dir>]"
---

# Research Review — Adversarial Academic Pre-Review Panel

Find the scientific weaknesses of an existing research project **before** graduate
researchers, PIs, senior professors, field-leading scholars or conference
reviewers do, and say exactly how to fix each one.

This is a scientific review system, not proofreading. Prefer a few decisive,
evidence-grounded criticisms over many superficial ones.

Supporting files (read them when you reach the phase that needs them):

- `references/reviewers.md` — the six reviewer charters (distinct lenses, core questions, what each must NOT do).
- `references/report_templates.md` — exact output structure for every file (Sections A–F, audits, synthesis, roadmap, Q&A, executive summary).

---

## Phase 0 — Parse arguments (`$ARGUMENTS`)

Interpret free-text arguments in Korean or English. Defaults in brackets.

| Option | How it is expressed | Default |
|---|---|---|
| Reviewer subset | "only PI, senior professor and field-leading scholar", "PhD만" | all six |
| Focus areas | "focus on methodology and novelty", "unclear explanations and missing experiments" | balanced; focus areas get deeper treatment and are ranked first, but Critical issues outside the focus are still reported |
| Scope | "paper only", "slides only", "paper and slides" | everything available |
| Presentation length | "10-minute presentation", "15분 발표" | 8 minutes, **marked as an assumption**; never applied to a paper-only review |
| Output dir | "out: <dir>", "save to <dir>" | `./reviews/research-review-YYYYMMDD-HHMM/` |
| Language | — | Korean prose, English technical terms |

Map reviewer names: masters/석사 -> 01, phd/박사 -> 02, PI/책임연구자 -> 03,
senior professor/원로 교수 -> 04, field-leading/world-class/석학 -> 05,
adversarial/conference reviewer/리뷰어 -> 06. If a subset is chosen, only those
reviewer files are written; audits, synthesis, roadmap, Q&A and summary are
still produced from the selected reviewers (state which were omitted).

Echo the parsed configuration in one short block before starting.

---

## Phase 1 — Artifact discovery and evidence inventory (done ONCE, shared)

Work from the current working directory. No hardcoded paths or project names.

1. **Map the tree** with Glob/`ls` (depth-limited). Skip: `.git`, `node_modules`,
   `.venv`/`venv`/`env`, `__pycache__`, `.cache`, `wandb`, `mlruns`, checkpoint
   and weight files (`*.pt`, `*.ckpt`, `*.safetensors`, `*.bin`, `*.h5`),
   large raw datasets, prior `reviews/` outputs (note them, don't re-review them),
   and anything resembling secrets (`.env`, `*credential*`, `*secret*`, keys,
   tokens). Never print secret contents.
2. **Classify candidates** into:
   - Research documents: `.tex`, `.md`, `.pdf`, `.docx`, proposals, RQ/hypothesis files, preregistration.
   - Presentation: `.pptx`, slide PDFs, speaker notes, scripts, figures, backup slides.
   - Experimental evidence: configs (yaml/json/toml), eval scripts, result tables, JSON/CSV results, stats analyses, logs, protocols, seeds/hyperparameters, baselines.
   - Scientific context: `.bib`, literature reviews, related-work notes, prior summaries.
   Also read any `README`, `CLAUDE.md`, `HANDOFF*`, `STATUS*`, changelog-style docs — they often say which version is authoritative.
3. **Decide authoritative versions.** Do NOT assume newest mtime = final.
   Use version suffixes (`_v3`, `_final`, `_revised`), explicit statements in
   project docs, internal dates, which file the slides/script cite, and content
   completeness. When ambiguous, pick the most defensible one, say why, and list
   the alternatives in the inventory.
4. **Inspect with the tools that actually exist in the session**:
   - Text/LaTeX/Markdown/code/CSV/JSON: Read (use offsets for large files; read results files selectively).
   - PDF: Read with `pages` (renders pages visually — use it for figures, tables, slide PDFs). Use the `pdf` skill only if text extraction is needed beyond that.
   - PPTX: use the `pptx` skill if available (text + speaker notes; render slides to images when possible). Otherwise `python -c` with `python-pptx` if already installed. Do not install software without asking.
   - DOCX: `docx` skill if available, else report as limitation.
   - Images (png/jpg/svg figures): Read them to check labels, legends, axes, units.
   Compare reported tables/figures against raw result files whenever both exist.
   If something cannot be inspected, record the limitation — never guess its content.
5. **Never execute project code, launch experiments, or use GPU.** Reading code is fine.
6. **Write `00_artifact_inventory.md`** (template in `references/report_templates.md`):
   path, artifact type, identified version + basis, relevant sections, accessibility
   (full / partial / text-only / not inspectable), relationships (e.g. "slides 7–9
   report Table 2 of paper_v3.tex, sourced from results/main.json"), plus a
   **Fact Sheet**: RQs, hypotheses (verbatim, with location), preregistered vs
   exploratory analyses, conditions, baselines, metrics, N/seeds, key numbers
   with their source file, and declared limitations.

The Fact Sheet is the **only shared input** to reviewers. It contains facts and
locations, not judgments. Reviewers re-open specific passages when needed but do
not re-read large files wholesale.

**Graceful degradation**: no paper -> skip paper sections (write "해당 산출물 없음 —
검토 불가" in Section B; never fabricate). No slides -> Section C says so, and
presentation readiness = "평가 불가". No results files -> claims about results are
"Not assessable / Unverified". Nothing research-like found -> stop and tell the
user what was searched.

---

## Phase 2 — Six independent reviews

Read `references/reviewers.md` now. Each reviewer gets its own charter and must
produce a complete report with Sections A–F exactly as in
`references/report_templates.md`.

**Independence protocol**
- Write each reviewer from its own lens only. Do not look at or reuse another
  reviewer's issue list while writing a report. Do not copy issues across
  reviewers with reworded text; if two lenses hit the same passage, each must
  state a *different* consequence/criticism or the issue belongs to only one.
- Issue IDs are reviewer-prefixed: `MS-01` (Master's), `PHD-01`, `PI-01`,
  `SP-01` (Senior Professor), `FLS-01`, `ADV-01`. Presentation issues add `-S`
  (e.g. `PHD-S03`). Questions: `MS-Q01`, etc.
- Seniority is not evidence. A Field-Leading Scholar's criticism is valid only if
  grounded.
- No arbitrary numeric scores.

**Optional delegation**: if the Agent tool is available and the project is large,
you MAY run reviewers as parallel subagents. Give each subagent: the path to
`00_artifact_inventory.md`, the path to this skill's `references/` files, its one
reviewer charter, the parsed options, the output file path, and the integrity rules
of Phase 6. Tell it not to read other reviewer files. Verify each returned file
exists and follows the template; spot-check that cited locations exist. If
subagents are unavailable or fail, write the reviews sequentially yourself — the
skill must never depend on delegation.

Output: `01_masters_review.md` … `06_adversarial_reviewer.md`.

---

## Phase 3 — Scientific audits (`07_scientific_audit.md`)

Cross-cutting, evidence-first, written after the six reviews but grounded in the
artifacts (not in reviewer opinions):

- **A. Unclear statements** — classify each as unclear writing / missing information / scientific uncertainty / unsupported claim / conceptual confusion. Never silently assume intended meaning.
- **B. Claim–evidence alignment** — every major claim -> Supported / Partially supported / Unsupported / Contradicted / Not assessable. Flag causal language explicitly.
- **C. Experimental validity** — hypotheses, operationalization, IV/DV, confounders, controls, baselines, manipulation checks, statistics, seed variance, effect sizes, generalizability, reproducibility. Name the **single weakest link** between design and central conclusion.
- **D. Alternative explanations** — per major finding: competitors, evidence for/against each, discriminating experiment, whether causal/mechanistic claims are justified.
- **E. Novelty & literature** — classify contributions (established / replication / extension / new empirical / methodological / conceptual / theoretical). If a literature tool (WebSearch, scholar MCP, etc.) is available, check closest prior work and cite only what you actually retrieved, with link. Otherwise mark novelty "Unverified". Never invent references.
- **F. Paper–presentation–script consistency** — contradictions, number mismatches, definition drift, missing conditions/limitations, overstated slide claims, unsupported figures.
- **G. Preregistration & integrity** — only if preregistration exists: confirmatory vs exploratory, deviations, post-hoc-as-confirmatory. Never recommend rewriting preregistered hypotheses to fit results; recommend disclosure instead.

---

## Phase 4 — Synthesis, roadmap, Q&A

Only after Phases 2–3 are complete:

- `08_cross_reviewer_synthesis.md` — comparison matrix (9 dimensions × reviewers, qualitative), consensus criticisms (agreement ≠ proof), level-specific concerns (especially SP/FLS fundamentals), conflicting recommendations with tradeoffs; do not force consensus.
- `09_revision_roadmap.md` — P0–P3 table with the exact columns in the template; remedy types; bucketed into Must-fix-before-presenting / Must-fix-before-submission / Recommended / Optional / Future research. Prefer writing fixes, reanalysis of existing data, or claim reduction over new experiments whenever they genuinely resolve the problem.
- `10_predicted_qa.md` — top 20 consolidated questions across all levels with oral-length answers (2–5 sentences), likelihood, importance, difficulty, evidence, missing evidence, preparation, backup slide suggestion. Unknowns are stated as unknown.
- `11_executive_summary.md` — the items in the template.

---

## Phase 5 — Write outputs and report to user

1. Create the output directory with a unique timestamp (`date +%Y%m%d-%H%M`; append `-2`, `-3` if it exists). Never overwrite a previous review.
2. Write files `00`–`11` (only selected reviewer files if a subset was requested).
3. Do not modify any original artifact. Only create review outputs unless the user explicitly authorizes edits.
4. Self-check before reporting: every cited location exists in the inventory; every Critical/Major issue has all six trace elements (WHERE/WHY/WHO/WHAT missing/HOW/UNCERTAINTY); each issue is tagged Confirmed / Plausible / Unverified; no fabricated numbers or references.
5. Reply to the user in **Korean**, concisely:
   1. 검토한 파일 (authoritative versions)
   2. 접근 불가/누락 파일
   3. 6명 리뷰어 판정 (one line each)
   4. Critical / Major 이슈 개수
   5. Top 5 수정 사항
   6. 가장 근본적인 과학적 우려
   7. 생성된 리포트 경로
   If the user asks for the full analysis in chat, provide it without dropping any reviewer.

---

## Phase 6 — Scientific integrity rules (apply everywhere)

1. Never fabricate experimental results, statistics, references, or document locations.
2. Never present assumptions as facts; tag every substantive issue **Confirmed issue / Plausible concern / Unverified**.
3. Do not claim an experiment is missing until the inventory confirms it is absent. Code existing ≠ experiment run ≠ experiment succeeded.
4. Never hide methodological weaknesses behind better wording; a writing fix is only proposed when the problem is actually a writing problem.
5. Never recommend retroactive changes to preregistered hypotheses without disclosure.
6. Never execute costly experiments, launch jobs, or modify research artifacts.
7. Never silently change scientific conclusions — proposed claim reductions are explicit recommendations.
8. Distinguish: observation vs mechanism; correlation vs causation; unclear writing vs invalidity; missing evidence vs evidence against.
9. Challenge theoretical assumptions when justified; always consider simpler explanations.
10. No generic advice ("clarify the methodology", "add more detail") — specify exactly what is missing and supply replacement text.
11. Simulated verdicts are not predictions of any real reviewer's decision; say so once in the executive summary.
12. Language: Korean prose; English technical terms (construct validity, confounding variable, statistical power, …). Replacement text for English artifacts in English (rationale in Korean); for Korean artifacts in Korean.
