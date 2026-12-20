# Correction Rules

## Categories

| Cat | When | Action | Typical final status |
|---|---|---|---|
| **A Direct writing** | Evidence sufficient; problem is wording, definition, transition, structure, caption | Edit text directly | RESOLVED |
| **B Evidence integration** | Information exists in project (config, log, results, README) but missing from paper/slides | Verify source (file + key/line), integrate accurately, cite source in `01_changes_applied.md` | RESOLVED |
| **C Reanalysis** | Existing data could answer (CI, seed variance, effect size, robustness summary) | Self-written read-only script in `<out>/analysis/`, `python -I`, on trusted result files only; label result as post-hoc/exploratory in the paper unless preregistered | RESOLVED / PARTIALLY; BLOCKED if infeasible |
| **D Experiment required** | Existing data cannot resolve (missing control, unmeasured confounder, no discriminating test, no generalization test) | Do not fabricate, do not launch. Specify: experiment, why, IV/DV, controls, needed evidence, cost estimate if obvious. Apply E/G as safe partial action | BLOCKED — ADDITIONAL EXPERIMENT (or PARTIALLY if claim narrowed sufficiently for the current conclusion) |
| **E Claim reduction** | Evidence supports a narrower claim | Rewrite claim; propagate to abstract, intro, hypotheses discussion, results, discussion, conclusion, slides, script. Never alter a preregistered hypothesis — narrow the *conclusion* drawn from it | RESOLVED if scope now matches evidence |
| **F Conceptual reframing** | Criticism targets framework/assumptions/construct | Verify validity; identify affected assumptions; apply defensible clarifications; if it would change RQ/hypothesis/construct → keep original, write proposal separately unless user consented | PARTIALLY / DEFERRED (needs user decision) |
| **G Acknowledged limitation** | Cannot currently be resolved | Accurate limitation statement + how it restricts interpretation + narrow affected claims | PARTIALLY (limitation ≠ solution) |

A G-only fix to a P0/P1 issue is at most PARTIALLY RESOLVED unless the central claim was narrowed so that the weakness no longer threatens it.

## Per-reviewer handling

- **MS (R1)** — clarity, undefined terms, missing background, incomplete method description, confusing figures, reproducibility gaps. Add definitions/brief explanations, rewrite paragraphs, fix captions. Keep precision; do not bloat — prefer appendix for long background.
- **PHD (R2)** — validity, confounds, controls, baselines, statistics, operational definitions, causal claims, alternatives. Clarify conditions from configs; correct statistical interpretation (e.g. "significant" without a test → remove or report the actual test); add existing robustness results; qualify conclusions; list needed experiments. Never pretend experiments were run.
- **PI (R3)** — RQ–experiment alignment, hypothesis formulation, contribution, motivation, justification of choices, overstated conclusions. Improve framing, connect hypotheses↔experiments, clarify contributions, narrow claims. Do not change the RQ without scientific justification; substantive changes → proposal.
- **SP (R4)** — theoretical foundations, conceptual consistency, foundational literature, generalization, observation vs explanation, limitations. Clarify assumptions/definitions; separate findings from mechanisms; add literature only if verified.
- **FLS (R5)** — fundamental weaknesses, questionable assumptions, overstated novelty, unnecessary complexity, simpler competing explanations, significance. Do not accept automatically — evaluate against evidence, theory, literature. Distinguish phenomenon from mechanism; discuss credible competitors; narrow novelty; state what is genuinely established and what is open. Never replace one unsupported theory with another.
- **ADV (R6)** — strongest rejection arguments, unsupported claims, missing evidence, weak baselines, inconsistencies, statistical overstatement, reproducibility, limitations. Remove unjustified claims; answer valid objections with existing evidence; improve transparency; fix inconsistencies. Goal: defensible claims, not immunity to criticism. Use ADV's triage table classification as a starting category.

## Conflicts between reviewers

Priority order: 1 scientific correctness · 2 strength of evidence · 3 preservation of the original RQ · 4 clarity · 5 reproducibility · 6 presentation constraints.
When both are valid, compromise (concise main slide + backup slide; nuanced paper text; detail to appendix). Never favor rhetorical strength over accuracy (e.g. PI "emphasize claim" vs ADV "narrow claim" → follow evidence). Record every material conflict and its resolution in `00_revision_plan.md` §Conflicts; unresolved ones go to `03_unresolved_issues.md`.

## Integrity rules (non-negotiable)

1. No invented results, statistics, significance, CIs, conditions, datasets, models, baselines, references, proofs, or document locations.
2. Never replace inconvenient results with favorable ones; negative/null results stay reported.
3. Preserve prereg / confirmatory / exploratory / post-hoc distinctions; disclose deviations; do not rewrite research history.
4. Do not edit raw data, results, logs, preregistration, completed-run configs, or prior reports.
5. No expensive experiments, no GPU, no downloads, no execution of project scripts.
6. Do not hide methodological weakness behind better wording.
7. Observation ≠ mechanism; correlation ≠ causation; missing evidence ≠ evidence against.
8. Paper is not the source of truth when it conflicts with verified experimental records.
9. Partial safe edits only when a requested change would alter scientific meaning, need new evidence, or overwrite work; record the remainder as unresolved.
10. No git commit/push; no deletion of backups.
11. Routine writing fixes need no confirmation; ask the user only for decisions that change the study's meaning (or record them as DEFERRED in non-interactive runs).
