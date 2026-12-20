---
name: research-revise
description: "Manually invoked. Revises the research project in the current working directory (paper, slides, speaker script) using a previous /research-review report (reviews/research-review-YYYYMMDD-HHMM/). Reads ALL reviewer reports, audits, synthesis and roadmap; verifies every criticism against the actual artifacts and evidence; classifies each fix (writing / evidence integration / reanalysis / experiment needed / claim reduction / reframing / limitation); builds a P0-P3 plan; edits authoritative sources directly with backups; aligns paper-slides-script; re-audits P0/P1 issues; writes Korean reports to reviews/research-revise-YYYYMMDD-HHMM/. Never fabricates results, statistics or references, never runs experiments or untrusted code, never edits raw data/logs/preregistration, never commits. Usage - /research-revise [--review-dir <dir>] [--priority P0,P1] [--reviewer <level>] [--issues ID,ID] [--dry-run] [--paper-only | --presentation-only] [--duration N] [free-text instructions]"
argument-hint: "[--review-dir <dir>] [--priority P0,P1] [--reviewer <level>] [--issues IDs] [--dry-run] [--paper-only|--presentation-only] [--duration N]"
---

# Research Revise — Evidence-Bound Revision from Adversarial Review

Turn an existing `/research-review` report into **actual, verified edits** of the
paper, slides and speaker script — making the work more accurate, rigorous, clear
and defensible, **not more persuasive**.

> Central principle: a criticism is NOT resolved because a passage was rewritten.
> CRITICISM → VERIFY → UNDERLYING SCIENTIFIC ISSUE → AVAILABLE EVIDENCE →
> DEFENSIBLE CORRECTION → EDIT ARTIFACT → VALIDATE → REASSESS → REPORT.

Supporting files (read each when its phase starts):

- `references/review_format.md` — how `/research-review` outputs are structured, issue-ID grammar, severity→priority mapping, how to parse them.
- `references/correction_rules.md` — correction categories A–G, per-reviewer-level handling, conflict resolution, integrity rules.
- `references/report_templates.md` — exact Korean templates for output files `00`–`06`.
- `references/validation.md` — paper / presentation / evidence validation procedures with the tools that exist.

---

## Phase 0 — Parse arguments (`$ARGUMENTS`)

Accept flags and natural language (Korean or English).

| Option | Forms | Default |
|---|---|---|
| Review dir | `--review-dir <dir>`, "use review 20261123-1800" | latest complete review (Phase 1) |
| Priority filter | `--priority P0,P1`, "critical and major only", "P0만" | all P0–P3 |
| Reviewer filter | `--reviewer "Field-Leading Scholar"`, "PhD 리뷰어만" | all six (+ audit/synthesis issues) |
| Issue filter | `--issues PHD-03,ADV-S02` or `R3-P2,R5-P1` | all |
| Dry run | `--dry-run`, "plan only", "수정하지 말고 계획만" | off |
| Scope | `--paper-only` (paper + its figures/tables/bib), `--presentation-only` (slides + script) | paper + slides + script |
| Duration | `--duration 10`, "10분 발표" | user > review's stated length > 8 min (marked assumption) |
| Reframing consent | "accept reframing of X", "--allow-reframe ID" | off: substantive reframings are proposed, not applied |
| Output dir | `out: <dir>` | `./reviews/research-revise-YYYYMMDD-HHMM/` |

Reviewer aliases: `R1`/masters/석사 → `MS`; `R2`/phd/박사 → `PHD`; `R3`/PI/책임연구자 → `PI`;
`R4`/senior professor/원로 교수 → `SP`; `R5`/field-leading/석학 → `FLS`; `R6`/adversarial/conference → `ADV`.
An ID like `R3-P2` means "reviewer 3 (PI), issue 2" → `PI-02` (if both `PI-02` and `PI-S02`
exist, include both and say so). Unknown IDs are reported, never guessed.

Filters restrict **what is edited**, not what is read: always read all review files
so dependencies and conflicts are visible. Out-of-filter issues are listed as DEFERRED
(reason: "필터 범위 밖").

Echo the parsed configuration in one short block before starting.

---

## Phase 1 — Select and validate the review

1. If `--review-dir` given, use it (error clearly if missing). Otherwise Glob
   `**/reviews/research-review-*/` under the cwd (skip `.git`, `node_modules`, venvs),
   sort by the timestamp in the name, pick the newest **complete** one: it must contain
   `00_artifact_inventory.md`, `09_revision_roadmap.md`, and at least one reviewer
   file `01`–`06`. Note incomplete newer reviews and why they were skipped.
2. No valid review → STOP. Tell the user (Korean) what was searched, what is missing,
   and to run `/research-review` first. Never invent reviewer feedback.
3. Read `references/review_format.md`, then read **every** file `00`–`11` that
   exists (reviewer subsets are legal; record which reviewers are absent).
4. **Correspondence check**: the artifacts in `00_artifact_inventory.md` (paths,
   authoritative versions) must exist now. If a reviewed file is gone or a newer
   version exists, decide which is authoritative now and record the mapping.
5. **Staleness check**: compare each reviewed file's mtime against the review
   directory timestamp; if git exists, `git log --since=<review time> -- <file>` and
   `git diff`. For every issue whose quoted "Original statement" no longer appears
   verbatim at the location, re-locate it (Grep a distinctive phrase); if the passage
   was already changed, mark the issue `STALE-CHECK` and re-verify it in Phase 2 rather
   than applying the old fix.
6. Previous `reviews/research-revise-*` directories: read the latest `02_issue_resolution_matrix.md`
   if it refers to the same review, so already-resolved issues are re-verified, not re-edited.

---

## Phase 2 — Revision Evidence Map (no edits yet)

Inspect, with the tools that actually exist (see `references/validation.md`):
the paper source, slides (+notes), speaker script, results files (JSON/CSV/logs —
read selectively), configs, analysis/eval code (read only), `.bib`/references,
preregistration, README/HANDOFF/STATUS docs.

**Authoritative sources**: `.tex` > generated PDF; `.md` when Markdown is the
source; `.docx` when Word is the source; `.pptx` (or the generator script/markdown
that builds it, if the project builds slides from code — then edit the generator
source and note that the build must be re-run). Never edit a generated artifact
when its source exists.

Extract every issue from files `01`–`07` (+ consensus items in `08`, rows in `09`).
For each issue build an evidence-map entry (template in `references/report_templates.md`, §00):
Issue ID(s) · reviewer · severity · roadmap priority · original criticism · target file ·
exact location (re-verified) · current text · relevant evidence (file + key/line) ·
verdict on the criticism · category (A–G) · proposed correction · scientific risk ·
dependencies.

**Verify each criticism** before accepting it:
- `VALID` — the problem exists as stated.
- `VALID-UNCLEAR-WRITING` — the reviewer misread, but the misreading is reasonable → writing fix.
- `INVALID` — contradicted by artifacts (cite the evidence) → NOT APPLICABLE.
- `ALREADY-FIXED` — current artifacts already address it → re-verify, then RESOLVED/NOT APPLICABLE.
- `UNVERIFIABLE` — needed information is not locatable → BLOCKED — MISSING INFORMATION.
Seniority is not evidence: an FLS or ADV claim is accepted only if grounded.

---

## Phase 3 — Classify and plan

Read `references/correction_rules.md`. Assign each issue one primary category:
**A** direct writing · **B** evidence-based content integration · **C** reanalysis of
existing data · **D** additional experiment required · **E** claim reduction ·
**F** conceptual reframing · **G** acknowledged limitation. D issues usually also get
E and/or G as the *safe partial action*.

Priority: start from the roadmap's P0–P3; adjust only with a stated reason (threat to
central conclusion, evidence strength, dependency, feasibility). Map severity when the
roadmap lacks the item: Critical→P0, Major→P1, Moderate→P2, Minor→P3.

Deduplicate overlapping criticisms into one **correction unit** that keeps all issue IDs.
Resolve conflicting recommendations per `correction_rules.md` §Conflicts and record them.

Order by dependency: fix result interpretation / claim scope first, then methods text,
then discussion/limitations, then abstract/intro/conclusion, then slides, then script,
then backup slides, then polish.

Write `00_revision_plan.md` now (create the output dir first: `date +%Y%m%d-%H%M`,
append `-2`, `-3` if taken; never overwrite).

**If `--dry-run`**: also write `02_issue_resolution_matrix.md` (planned status) and
`03_unresolved_issues.md`, skip Phases 4–6 edits, and report. Modify no research artifact.

---

## Phase 4 — Safety setup, then revise the paper

**Before the first edit**
1. `git status --porcelain` (if a repo). Files with uncommitted changes that you plan
   to edit: do not discard them — build on their current content, and note them in
   `01_changes_applied.md`. Never `git checkout`/`reset`/`stash`.
2. Back up every file you will modify to `<output_dir>/backup/<relative path>`
   (byte copy via `cp`, preserving the tree). This is mandatory even inside git.
3. Record the list of files selected for modification in `00_revision_plan.md`.

**Never touch**: raw data, results files, experiment logs, preregistration documents,
configs used by completed runs, previous review/revise reports, code (unless the paper
is generated by it and the user asked), unrelated files.

**Editing rules** (full list in `correction_rules.md`)
- Use Edit with minimal, local replacements. Do not rewrite unaffected sections.
- Every inserted number must come from a verified source file (record file + key).
  Never invent results, significance, CIs, conditions, datasets, baselines, references, proofs.
- New citations only if verified (existing `.bib` entry, or retrieved via an available
  literature tool with a working link/DOI). Otherwise insert a visible
  `% TODO(research-revise): citation needed — <what>` comment (LaTeX) or
  `<!-- TODO(research-revise): ... -->` (Markdown) and list it as BLOCKED.
- Keep preregistered vs confirmatory vs exploratory vs post-hoc labels intact; when
  adding analyses, label them exploratory/post-hoc. Never rewrite a preregistered hypothesis;
  disclose deviations instead.
- Substantive reframing (F) that changes the RQ/hypothesis/measured construct: do NOT
  apply unless the user consented in arguments; write the proposed alternative into
  `03_unresolved_issues.md` (and optionally a clearly separated `revision_proposals.md`
  in the output dir), and apply only the safe clarifications.
- Reanalysis (C): only with trusted, simple, self-written read-only scripts (e.g.
  Python reading the results CSV/JSON to compute mean/SD/CI/effect size) saved in
  `<output_dir>/analysis/` and run with `python -I`. Never run project scripts, training,
  evaluation, GPU jobs or downloads. Record script, inputs, outputs. If not feasible → BLOCKED with the exact analysis needed.
- English manuscript → English revisions; Korean manuscript → Korean.
- Keep LaTeX labels, `\ref`, `\cite`, equations, figure/table environments valid.

---

## Phase 5 — Revise slides and script

(Skip under `--paper-only`.) For PPTX use the `pptx` skill if available; otherwise
`python-pptx` if already installed (do not install without asking). Edit text frames
and notes in place; preserve layout, theme, fonts, images. If the deck is generated from
source (markdown/HTML/python), edit that source.

Per affected slide: criticism → correction → slide edit → matching notes/script edit →
consistency with revised paper → layout check. Prefer restructuring (split, move detail
to a backup slide) over adding text to crowded slides.

Script: clear RQ, justified method choices, accurate findings, stated limitations,
observation vs interpretation, no unsupported causal language, transitions, anticipation
of the predicted Q&A (`10_predicted_qa.md`). Estimate duration at ~130 words/min (English)
or ~300–350 syllables(음절)/min (Korean); if over, cut secondary material, never essential qualifications.

Backup slides: add only when supporting evidence exists (controls, method detail,
statistics, baselines, alternative explanations, limitations). Never speculative results.

---

## Phase 6 — Consistency alignment

Read `references/validation.md` §Consistency. Cross-check paper ↔ slides ↔ script ↔
results files for: RQs, definitions, hypotheses, conditions, N/seeds, statistics,
baselines, results, claims, limitations, conclusions. When the paper's claim was
narrowed, propagate everywhere (abstract, intro, results, discussion, conclusion,
title slide, conclusion slide, script). Verified experimental records win over the paper.
No artifact may imply an unresolved concern is resolved. Write `04_paper_presentation_consistency.md`.

---

## Phase 7 — Validate and verify every issue

Run validations from `references/validation.md` that tools permit (LaTeX compile if a
TeX engine exists; render PDF pages / slides and inspect images; check refs/cites;
number re-verification against sources; grep for leftover overclaims). Record what was
NOT validated and why — never claim a validation you did not perform.

Assign every issue a final status: **RESOLVED** · **PARTIALLY RESOLVED** ·
**BLOCKED — ADDITIONAL EXPERIMENT** · **BLOCKED — MISSING INFORMATION** ·
**NOT APPLICABLE** · **DEFERRED**. RESOLVED requires: the edit is present in the file
(re-read it), the underlying scientific concern is addressed, and the supporting evidence
is cited. Wording changes alone never make a scientific issue RESOLVED.
Write `01_changes_applied.md`, `02_issue_resolution_matrix.md`, `03_unresolved_issues.md`.

---

## Phase 8 — Adversarial post-revision audit

For every P0/P1 issue, re-open the revised passage and its evidence and ask, from the
issuing reviewer's lens (and ADV's): is the correction scientifically sufficient? Did it
introduce a contradiction, a new overclaim, a broken reference, or lost qualification?
Downgrade statuses where needed. List any NEW critical issue introduced by the revision.
Do not run a new full review and do not endlessly re-edit; fix only regressions you
introduced. Write `05_post_revision_audit.md`, then `06_revision_summary.md`.
Never state the paper is scientifically sound because revision completed.

---

## Phase 9 — Report to the user (Korean, concise)

1. 사용한 리뷰 디렉터리 (+ stale/대응 확인 결과)
2. 수정한 산출물 (경로) 및 백업 위치
3. 주요 수정 사항 (가장 중요한 과학적 수정 위주)
4. 이슈 해결 현황: RESOLVED / PARTIALLY / BLOCKED(실험·정보) / DEFERRED / NOT APPLICABLE 개수
5. 남은 과학적 약점 (가장 중요한 것부터)
6. 필요한 추가 실험 (변수·통제·필요한 증거 한 줄씩)
7. 리포트 디렉터리 경로, 검증하지 못한 항목
Never claim all criticisms are resolved when any remain. Do not commit or push; tell the
user changes are inspectable via `git diff` (or by diffing against `<output_dir>/backup/`).
