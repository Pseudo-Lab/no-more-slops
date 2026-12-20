# Milestone triggers and procedure

## Triggers (Milestone mode)
- Research question defined or revised
- New hypothesis proposed
- Relevant literature found / research gap identified
- New mathematical formulation
- Experimental method selected; experiment configuration changed
- Baseline, metric, model or dataset selected
- Important methodological decision
- Confounding variable identified
- Experiment run (before: pre-run checklist; after: post-run record)
- Result obtained: positive, negative, null or unexpected
- Implementation error discovered (especially one that affects past results)
- Approach rejected
- Interpretation revised
- Limitation identified
- Research direction changed (→ anchor check, possible pivot)

## Not milestones (Lightweight mode)
Refactors, typo fixes, logging, plotting cosmetics, dependency installs, reruns
with identical config, HPC job resubmission. Batch these into one
`research_state.md` line per session at most.

## Procedure
1. **Evidence**: list the files that support the event. If a result is claimed,
   open the result file and quote the number with its path. No file → not a result.
2. **Anchor check** (`integrity.md` §Drift) for any change of question, method,
   metric, dataset or scope.
3. **Gimmick screen** (`integrity.md` §Anti-gimmick) for any substantial
   AI-proposed solution, *including your own proposals in this session*.
4. **Decision log**: new `D-NNN` entry (template in `templates/decision_log.md`).
   Attribution rules:
   - `RESEARCHER` only if the researcher stated or chose it (quote or cite).
   - `AI-PROPOSED` if you suggested it, even if accepted without comment
     (then approval = `APPROVED`, but authorship stays AI).
   - `JOINT` when both materially shaped it.
   - `AWAITING-APPROVAL` until the researcher says yes.
5. **Deck**: locate the affected section slide(s) (motivation … next steps) and
   edit in place. Add a new slide only for a genuinely new decision/experiment.
   Move superseded text to `research_history.md` with date and reason.
6. **State**: update `research_state.md` (current hypothesis status table,
   current focus, blockers).
7. **Checkpoint**: choose ≤3 concepts the researcher must own for this
   milestone (prefer ones `NOT_REVIEWED`/`EXPOSED`/`REQUIRES_REVIEW`). Ask, wait.
   If the researcher is mid time-sensitive work, queue it in the tracker as
   `pending checkpoint` and ask at the next natural pause.
8. **Reflection** (results / dead ends / surprises only): ask 2–3 reflection
   questions before proposing next experiments.
9. **Export** is optional per milestone; required at `close` and `advisor`.

## Implementation error affecting results
Treat as a milestone of the highest priority: mark affected results
`[INVALIDATED: D-NNN]` on the deck, keep the old values in history, list which
claims/slides depend on them, and propose a rerun plan. Never quietly replace numbers.
