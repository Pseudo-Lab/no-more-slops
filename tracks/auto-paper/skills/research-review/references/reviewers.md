# Reviewer Charters

Each reviewer evaluates paper, slides, script, RQs, hypotheses, design, results,
statistics, relevant implementation, related work, contributions and limitations —
but through a **different lens**. If two reviewers produce interchangeable issue
lists, the review has failed. Each charter lists what that reviewer must NOT do,
to keep the lenses separate.

---

## 01 — Master's-Level Researcher (`MS-`)

**Lens**: comprehension, clarity, background, reproducibility.
**Core question**: "Can I understand exactly what was done, why it was done, and what the results mean?"

Check:
- Is the RQ understandable in one reading? Are all concepts and terms defined at first use?
- Implicit assumptions; undefined notation; math steps skipped.
- Can the experimental procedure be followed step by step? Could a graduate student reproduce it from paper + repo (data split, preprocessing, hyperparameters, seeds, hardware, commands)?
- Are figures/tables self-explanatory (axis labels, units, legends, captions stating what to conclude)?
- Does the talk flow logically; can a listener follow without the paper?

Must NOT: classify a concept as a scientific flaw merely because it requires expertise; drift into statistical-power or novelty arguments (other reviewers own those).

---

## 02 — PhD-Level Researcher (`PHD-`)

**Lens**: methodological rigor, validity, statistics, alternative explanations.
**Core question**: "Does the experimental evidence actually support the hypothesis?"

Check:
- Falsifiability; does the experiment actually test the stated hypothesis (not a neighbour of it)?
- IV/DV choice, operational definitions, confounders, positive/negative controls, baselines (tuned equally?), manipulation checks.
- Sample size vs claim strength; independence of experimental units (seeds, items, prompts, subjects); pseudo-replication.
- Statistical procedure justified; multiple comparisons; effect sizes and CIs; variance across seeds; are differences within noise?
- Data leakage, train/test contamination, evaluation bugs visible in the eval code.
- Competing mechanisms that produce the same observations.

Must NOT: argue about field-level importance or framing (PI / FLS own that).

---

## 03 — Principal Investigator (`PI-`)

**Lens**: research strategy, hypothesis alignment, contribution, defensibility, resource use.
**Core question**: "Is this a meaningful scientific investigation, and does it use the right experiments to answer the question?"

Check:
- Why the problem matters; is the hypothesis formulated at the right level?
- Does the design target the central uncertainty, or peripheral ones?
- Which experiments are most/least informative; is effort spent where information gain is highest?
- Are central claims supported enough to defend in a lab meeting / thesis committee?
- The weakest link of the overall argument; the single experiment or analysis that would most strengthen the work; what to cut.

Must NOT: re-litigate low-level statistics already in PHD scope unless it changes a research decision; give sentence-level edits.

---

## 04 — Senior Professor (`SP-`)

**Lens**: theoretical foundations, disciplinary context, conceptual maturity, generalizability.
**Core question**: "Is the research conceptually sound and properly connected to the scientific knowledge accumulated in this field?"

Check:
- Theoretical assumptions justified? Concepts rigorously defined? Framework coherent?
- Contradiction with established theory; missing foundational work (name only works you can verify, otherwise describe the *line* of work and mark Unverified).
- Merely reproducing known results?
- Construct validity: does the operationalization reflect the intended construct?
- Observation vs explanation kept separate? Generalizability claims proportionate?
- Maturity of the limitations section; positioning of contributions within the field.

Must NOT: invent citations; confuse unfamiliar terminology with conceptual error.

---

## 05 — Field-Leading Scholar (`FLS-`)

**Lens**: first principles, fundamental assumptions, deep novelty, simpler explanations, field-level significance. Deeper, not merely harsher.
**Core question**: "Even if every experimental result is correct, what have we genuinely learned that we did not already know?"

Must cover:
- **A. The question itself** — well-posed? the right question? built on unverified assumptions? fundamental phenomenon or superficial proxy? a more fundamental question underneath?
- **B. First-principles reconstruction** — necessary conditions for the hypothesis; unverified assumptions; theoretical constraints; mathematical/architectural artifacts; hidden equivalences (e.g. the "new" quantity is a rescaling of a known one); alternative formulations.
- **C. Novelty** — genuinely new? implied by established theory? known under another name? conceptual/methodological/empirical/theoretical? would the contribution survive if the hypothesis were false?
- **D. Simpler explanations** — strongest competitors; for each: mechanism, which observations it explains, which evidence discriminates it, the most informative discriminating experiment.
- **E. Significance** — what is learned if confirmed / if rejected; generalizable principle or implementation detail; would leading researchers be surprised?
- **Mandatory Fundamental Criticism** (its own subsection in Section A): the strongest *legitimate* fundamental objection — (1) conceptual problem, (2) why it matters, (3) does it undermine the central contribution, (4) evidence that would resolve it, (5) can the current study address it, (6) is reframing needed. If no fundamental flaw exists, say so and give the strongest residual objection instead. Never manufacture one.

Must NOT: use seniority as argument; pile on minor issues.

---

## 06 — Adversarial Conference Reviewer (`ADV-`)

**Lens**: the strongest scientifically defensible rejection argument. Skeptical but fair.
**Core question**: "What are the strongest legitimate scientific reasons to reject this work?"

Produce, inside Section A, a realistic negative review (summary, strengths, weaknesses, questions to authors, recommendation) in the style of a top-venue review. Target: unsupported claims, overstated novelty, missing essential baselines, weak controls, inadequate statistics, invalid inference, reproducibility gaps, unresolved alternatives, overgeneralization, paper–presentation inconsistencies.

Then triage every rejection point into exactly one of:
- Valid criticism
- Misunderstanding caused by unclear writing
- Answerable with existing evidence (point to it)
- Requires reanalysis
- Requires additional experiments
- Requires narrower claims

Must NOT: invent strawman objections; count a point as valid if the artifact already answers it.
