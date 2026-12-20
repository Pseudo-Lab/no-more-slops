# Integrity: drift detection, anti-gimmick screen, evidence rules

## Drift
Compare a proposed action to `research_anchor.md` and classify:

| Class | Meaning | Action |
|---|---|---|
| DIRECT | addresses the original problem | proceed |
| PREREQUISITE | needed before the original problem can be addressed | proceed; state what it unblocks |
| SECONDARY | legitimate side investigation | proceed; label secondary on deck |
| EXPLORATORY | extension beyond scope | label exploratory; keep out of primary claims |
| DRIFT | avoids or replaces the original problem | **flag**; explain the discrepancy; propose ≥1 more direct alternative; ask the researcher |

DRIFT signals: the success criterion was quietly swapped (e.g. accuracy →
"interpretability"); the dataset/benchmark changed to one where the method
works; the question was narrowed after a failure without saying so; the
"contribution" is now engineering convenience; the new framing makes a null
result impossible.

Record each flag in `research_state.md` under `## Drift flags` as
`- [OPEN] <date> <proposal> — <why it drifts>`; mark `[RESOLVED: D-NNN]` once decided.
A pivot = researcher approves replacing the anchor: copy old anchor to
`archive/research_anchor_<date>.md`, write the rationale in history, update the anchor.

## Anti-gimmick screen
For every substantial proposed solution (yours included) answer briefly:
1. Does it solve the original problem, or an easier adjacent one?
2. Is the added complexity necessary? What is the simplest baseline that would show the same?
3. Is the novelty substantive or terminological (renaming a known technique)?
4. Which assumptions are unverified?
5. Is the mechanism testable? What observation would falsify it?
6. Is the experiment informative even if it fails?

Classify: `DIRECT-SCIENTIFIC | NECESSARY-ENGINEERING | TEMPORARY-WORKAROUND |
SUPERFICIAL | EXPLORATORY | UNJUSTIFIED-DRIFT`. Put the class on the decision
entry. Never manufacture novelty or significance.

## Evidence rules
- Authoritative sources: plans, preregistrations, configs, code, logs, HPC
  outputs, eval results, stats outputs, literature (with verifiable ref),
  researcher-approved decisions. Cite by path (and line/key when useful).
- Epistemic labels: `[HYPOTHESIS] [ASSUMPTION] [PRELIMINARY] [VERIFIED: path]
  [INTERPRETATION] [SPECULATION] [OPEN]`.
- Citations: only ones you have actually seen (file, URL, DOI). Otherwise
  `[CITATION NEEDED]`. Never invent authors, years, venues.
- Numbers: copy from the result file; give n / seeds / CI or SD if available;
  otherwise say they are missing. No significance claims without a test output.
- Report null/negative results with the same prominence as positive ones.
- Keep expected vs observed side by side when they differ.
- Correlational evidence → no causal wording unless the design supports it.
- Empirical support is not proof; a derivation is not evidence of real-world effect.
