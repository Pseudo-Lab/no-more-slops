# /research-review Output Format (input contract)

Directory: `reviews/research-review-YYYYMMDD-HHMM[-k]/` (timestamp = review time; `-2`, `-3` suffix = same minute).

| File | Use in revision |
|---|---|
| `00_artifact_inventory.md` | Reviewed files, authoritative-version decisions, **Fact Sheet** (RQs, hypotheses verbatim + location, prereg vs exploratory, conditions, baselines, metrics, N/seeds, key numbers + source file/key, declared limitations), inaccessible artifacts. Basis for correspondence/staleness checks. |
| `01_masters_review.md` … `06_adversarial_reviewer.md` | Detailed issues. Sections: A overall, B paper issues, C presentation issues, D predicted Q&A, E must-fix list, F verdict. FLS has "Mandatory Fundamental Criticism"; ADV has "Simulated Negative Review" + rejection-point triage table. A reviewer subset may be present. |
| `07_scientific_audit.md` | Cross-cutting tables: A unclear statements (with replacement text), B claim–evidence alignment (Supported/Partially/Unsupported/Contradicted/Not assessable), C experimental validity + **weakest link**, D alternative explanations, E novelty, F paper–slide–script inconsistencies, G preregistration. Treat each table row as an issue source (ID `AUD-<section><n>`, e.g. `AUD-B3`, if it has no reviewer ID). |
| `08_cross_reviewer_synthesis.md` | Consensus criticisms (merge their IDs into one correction unit), conflicting recommendations (must be resolved explicitly). |
| `09_revision_roadmap.md` | Columns: Priority \| Issue ID \| Reviewers \| File/location \| Problem \| Exact correction \| Remedy type \| Expected benefit. Buckets, "resolvable without experiments", minimum defensible revision set. **Initial prioritization source.** |
| `10_predicted_qa.md` | Top-20 questions — inputs for script revision and backup slides. |
| `11_executive_summary.md` | Overview only; never the sole source. Presentation duration may be stated here or in `00`. |

## Issue ID grammar
`<PREFIX>-<NN>` paper issue; `<PREFIX>-S<NN>` presentation issue; `<PREFIX>-Q<NN>` question (not an issue to fix, but informs script/backup slides).
PREFIX: `MS` (Master's, R1), `PHD` (R2), `PI` (R3), `SP` (Senior Professor, R4), `FLS` (Field-Leading Scholar, R5), `ADV` (Adversarial, R6).
User alias `R<k>-P<n>` → `<PREFIX(k)>-<nn>` (zero-padded). Report unknown IDs.

## Per-issue fields (Section B)
Evidence tag `[Confirmed|Plausible|Unverified]`, Severity (Critical/Major/Moderate/Minor), Location, Original statement, Problem, Reviewer criticism, Scientific consequence, Required correction, Proposed revision, Missing evidence, Remedy (Writing / Reanalysis / Experiment / Claim reduction / Conceptual reframing / Limitation), Residual uncertainty.
Section C fields: Problem, Likely reaction, Slide correction, Script correction, Supporting evidence, Backup slide (Required/Recommended/Unnecessary), Priority.

## Mapping
- Severity → priority (only if roadmap lacks it): Critical→P0, Major→P1, Moderate→P2, Minor→P3.
- Remedy → category (starting guess, then verify): Writing→A (or B if content exists elsewhere in project), Reanalysis→C, Experiment / Additional control→D (+E/G as partial action), Claim reduction→E, Conceptual reframing→F, Explicit limitation→G, Slide/Script revision→A/B on presentation.
- `[Unverified]` issues: must be verified in Phase 2 before any edit.
- "Proposed revision" text is a suggestion, not authorization: check it against evidence; never paste numbers from it without verifying the source.

## Parsing robustness
Headings may vary slightly (Korean/English). Locate issues by the ID pattern regex
`\b(MS|PHD|PI|SP|FLS|ADV)-(S|Q)?\d{2}\b`. If a review was produced by another tool or an
older format, extract issues by best effort, record the format deviation, and never
fabricate missing fields (write "리뷰에 명시 없음").
