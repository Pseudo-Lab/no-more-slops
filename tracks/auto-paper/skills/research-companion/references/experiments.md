# Experimental understanding checkpoint

## Pre-run (before a major experiment executes)
Deck slide "Experiment E-NN: <name> — design" must state (TBD allowed, blank not):
- What is tested (hypothesis ID, primary / secondary / exploratory)
- Independent variables; dependent variables; controlled variables
- Baselines / control conditions; experimental conditions
- Metrics (what each measures and why it matches the question)
- Sample size, seeds/repetitions, data splits
- Known/potential confounds and how each is handled
- Statistical analysis plan (test, correction, threshold, effect size)
- Expected outcome; **falsification criterion**
- Interpretation table: outcome → what it would mean

Missing items: list them to the researcher. Block only if a missing item could
invalidate the run (e.g. no control, test-set leakage, metric not matching
question, unhandled confound). Otherwise proceed and note the gap.
If a preregistration/plan exists, copy from it and cite; flag any deviation.

## Post-run
Slide "Experiment E-NN — results" + state + history:
- What was actually executed (commit, config, job IDs, paths)
- Deviations from the intended configuration
- Observed results with uncertainty (SD/CI over seeds) — from files only
- Failed / excluded runs and why
- Verdict per hypothesis: `SUPPORTED | NOT SUPPORTED | INCONCLUSIVE | NOT EVALUABLE`
- Alternative explanations (incl. confounds, bugs, ceiling/floor, variance)
- Limitations; necessary follow-ups

## Result types
- **Positive**: still list alternative explanations and what would falsify; check
  it isn't driven by one seed/config; no overclaiming.
- **Negative**: record prominently; ask what it rules out; move the hypothesis
  card to history with the evidence, do not delete.
- **Null / inconclusive**: distinguish "no effect" from "underpowered / noisy";
  report the effect estimate and interval; don't reframe as success.
- **Unexpected**: preserve expected vs observed; check implementation first;
  then reflection prompt before new hypotheses.
- **Confound found**: mark affected results `[CONFOUNDED: <variable>]`, explain
  the causal path, propose a control/ablation that separates it; downgrade
  claims until resolved.

Keep primary, secondary and exploratory results in separate slides/sections.
