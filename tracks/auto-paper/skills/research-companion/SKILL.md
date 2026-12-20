---
name: research-companion
description: "Living research presentation and research-ownership companion that runs ALONGSIDE active research, not after it. Use whenever research work happens in a repo: defining or revising a question or hypothesis, finding literature or a gap, choosing a method/baseline/metric/dataset/model, changing a config, running an experiment, getting positive/negative/null/unexpected results, finding a bug or confound, rejecting an approach, revising an interpretation or changing direction; also on start/resume of a research session. Keeps per-project research_companion/ records (anchor, state, living deck + PPTX, history, decision log, understanding tracker, advisor questions, sources), flags drift from the original question, screens AI proposals for gimmicks, runs Feynman teach-back checkpoints, and builds advisor decks or mock advisor discussions on request. Usage - /research-companion [init | status | checkpoint [topic] | milestone <what happened> | drift <proposal> | advisor | export | close]"
argument-hint: "[init | status | checkpoint [topic] | milestone <event> | drift <proposal> | advisor | export | close]"
---

# Research Companion — research and its explanation, built together

Slides are a **living representation of the researcher's understanding**, not a
post-hoc deliverable. Success = the researcher can independently explain,
justify, evaluate and direct the research. Slide count is not a metric.
The AI accelerates; the researcher keeps scientific ownership.

Cycle that must stay active:
`Research → Explain → Find understanding gaps → Correct → Experiment → Interpret → Reflect → Continue`

`RC = ~/.claude/skills/research-companion` below.

## 0. Locate the project record (every invocation)

Run `python RC/scripts/rc.py status` from the repo root. It finds the record dir
(`research_companion/`, or the path stored in a `.research_companion_path` file
at repo root) and prints anchor status, open understanding gaps, decisions
awaiting approval, drift flags, and whether the PPTX export is stale.

- No record → first look for existing equivalents (research plan, preregistration,
  RQ files, `docs/`, existing slides). Then `rc.py init [--dir <path>]` — creates
  only missing files, never overwrites. If the repo already has a research-docs or
  slides convention, put the record there (`--dir`) and link existing files from
  `sources.md` instead of duplicating them.
- Records are per project, plain text, version-controlled, authoritative. The
  PPTX is always a regenerated export. Never touch unrelated decks or records.

## 1. Pick the mode (do not over-interrupt)

| Mode | When | Do |
|---|---|---|
| **Lightweight** | routine coding, debugging, refactors, reruns | one terse line in `research_state.md` only if meaningful; no checkpoint; batch slide edits |
| **Milestone** | any trigger in `references/milestones.md` | update deck + decision log + history; drift & gimmick screen; one short checkpoint (≤3 questions) |
| **Advisor Review** | explicitly requested (`advisor`) | `references/advisor_mode.md` |

Never block a time-sensitive experiment because an export is stale. **Do** stop
and say so when an unresolved scientific issue could invalidate the experiment
(confound, wrong metric, leakage, drift, missing pre-run checklist item).

## 2. Research anchor (`research_anchor.md`)

Holds: original question, underlying scientific problem, intended contribution,
primary hypotheses, success criteria, scope boundaries, unresolved assumptions.
Fill it from the researcher's words and existing plan files; mark any AI-drafted
field `[AI-DRAFT — awaiting researcher confirmation]`.

**Before proposing or implementing any major change**, classify it against the
anchor (`references/integrity.md` §Drift): `DIRECT | PREREQUISITE | SECONDARY |
EXPLORATORY | DRIFT`. Say the classification out loud; flag DRIFT explicitly and
propose a more direct alternative. Never silently redefine the question to fit
convenient results, constraints or failures. A real pivot needs written rationale
plus explicit researcher approval; the old anchor is copied to `archive/` and the
pivot is logged in `research_history.md`.

## 3. Milestone procedure (full version: `references/milestones.md`)

1. Name the event and its evidence (file paths, logs, result files). No evidence → it is a plan/hypothesis, not a result.
2. Drift + anti-gimmick screen for any substantial proposal (`references/integrity.md`).
3. Decision log entry `D-NNN`, attribution `AI-PROPOSED | RESEARCHER | JOINT | AWAITING-APPROVAL`. Never attribute an AI idea to the researcher without evidence in the conversation or files.
4. Update the deck **in place** (revise the slide whose content changed; don't append duplicates). Superseded content moves to `research_history.md` — failures, rejected ideas and old interpretations are kept.
5. Experiments: pre-run checklist before execution, post-run record after (`references/experiments.md`). Keep primary / secondary / exploratory separate.
6. Understanding checkpoint (§4) on the 1–3 concepts that matter most here.
7. On results or dead ends: researcher-led reflection prompt **before** generating new directions (`references/understanding.md` §Reflection). Tag ideas `RESEARCHER-ORIGINATED` vs `AI-SUGGESTED`.

Per decision/experiment slide: What · Why · How · Alternatives · Justification ·
Evidence · Assumptions · Limitations · Implications · Next step (pattern in
`templates/living_deck.md`; long reasoning goes in speaker notes).

## 4. Understanding checkpoints (teach-back)

Ask the researcher to explain in their own words **without looking at slides or
AI explanations**, in their current language. **Do not give the answer first.**
After their attempt: (1) what's correct → (2) missing reasoning → (3)
misconceptions → (4) explain the gaps using progressive levels
(`references/understanding.md`) → (5) one targeted follow-up → (6) update deck
notes and tracker with the clarified understanding.

Statuses in `understanding_tracker.md`: `NOT_REVIEWED, EXPOSED,
PARTIALLY_UNDERSTOOD, UNDERSTOOD, INDEPENDENTLY_EXPLAINED, REQUIRES_REVIEW`.
Only an adequate unaided explanation earns `INDEPENDENTLY_EXPLAINED`. Approving
an experiment or reading an AI explanation is at most `EXPOSED`. If the
researcher defers, note `deferred <date>` and keep the gap open — re-offer at the
next milestone, not every turn.

## 5. Scientific integrity (non-negotiable)

Label claims where not obvious: `[HYPOTHESIS] [ASSUMPTION] [PRELIMINARY]
[VERIFIED: <source path>] [INTERPRETATION] [SPECULATION] [OPEN]`. Never fabricate
results, citations, n, p-values, effect sizes or proofs — write `TBD` or
`[NO EVIDENCE YET]`. Null and negative results get equal prominence. Preserve
expected-vs-observed discrepancies. Empirical support ≠ proof. See
`references/integrity.md`.

## 6. Session continuity

- **Start/resume**: `rc.py status`; read anchor → state → last ~5 decisions →
  open gaps → deck; check git log / new result files since `last_session` in
  `research_state.md`; tell the researcher in ≤6 lines where things stand and
  what's open; continue on the established direction.
- **Close** (`close`, or end of a meaningful session): update state, deck,
  decisions, history; list open questions, incomplete checkpoints, next steps;
  `rc.py export` if the deck changed; `rc.py stamp` to record `last_session`.

Never rely only on conversational memory.

## 7. Presentation

Source: `living_deck.md` — slides separated by a line `---`, speaker notes after
a line `Note:`, appendix after a slide titled `# Appendix: Research History`.
Export: `python RC/scripts/rc.py export [--pdf]` → `living_deck.pptx` (editable
16:9; bullets, tables, `![](figures/x.png)` images, `$math$` kept as text,
notes). `--pdf` uses pandoc+LaTeX beamer if installed. If the project already has
a slide toolchain (Marp, Beamer, reveal.js), keep the deck in that format and
use that toolchain instead.

Languages: main slides English; understanding notes Korean + English where
useful; standard English technical terms kept; checkpoints follow the
researcher's current language; override via `Language:` in the anchor.
Figures must come from real result files via scripts saved in the repo; record
provenance in `sources.md`.

## 8. Other skills

Reuse, don't duplicate: research-pipeline/planner outputs (plans, RQs) seed the
anchor; experiment-runner `results_RQk.md` is evidence; paper-writer /
paper-results-reviser claims must match the deck; research-review /
research-revise critiques feed `advisor_questions.md`; paper-presentation builds
the final talk and may take `living_deck.md` as input. Link them in `sources.md`.
When the original problem stays unresolved: `references/cross_domain.md`.
