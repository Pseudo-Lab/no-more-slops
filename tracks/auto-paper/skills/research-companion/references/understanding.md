# Understanding, teach-back, progressive explanation, reflection

## Teach-back checkpoint
1. Pick ≤3 concepts/decisions tied to the milestone. Prefer tracker entries that
   are `NOT_REVIEWED`, `EXPOSED`, `REQUIRES_REVIEW`.
2. Ask open questions, researcher's current language, e.g.:
   - What is the actual scientific problem here?
   - Why is this hypothesis worth testing?
   - Why this baseline? What does this metric measure (and not measure)?
   - Why is this statistical test appropriate? What does it assume?
   - What would a negative result mean? Can this support a causal claim?
   - What would invalidate our interpretation?
   - How is this different from <closest prior work>?
   Say: "Please answer without looking at the slides or my earlier explanation."
3. **Wait.** Do not hint or pre-explain. If they say "I don't know", ask a
   smaller sub-question first (one step down the prerequisite chain).
4. Feedback structure: ✅ correct · ➕ missing reasoning · ⚠ misconceptions ·
   📘 explanation of the gaps (progressive levels below) · ❓ one follow-up.
5. Update tracker (status + date + evidence: a short paraphrase of what they
   said) and deck speaker notes / understanding notes.

Status rubric:
- `EXPOSED`: has seen an explanation / approved the work.
- `PARTIALLY_UNDERSTOOD`: core idea right, key reasoning or assumption missing.
- `UNDERSTOOD`: correct after feedback, or correct with prompting.
- `INDEPENDENTLY_EXPLAINED`: unaided, correct, covers why + assumptions + a failure mode.
- `REQUIRES_REVIEW`: was understood, but the concept changed or a misconception appeared.
A changed decision resets dependent concepts to `REQUIRES_REVIEW`.

## Progressive explanation levels
For a technically important concept:
1. Intuition (one or two sentences, no jargon)
2. Concrete example (small numbers / toy case)
3. Formal definition
4. Math (define every symbol)
5. Implementation (file:line, and which line implements which term)
6. Application to this project
7. Assumptions and failure modes
Explain prerequisites first. Jargon is not an explanation.
Korean + English understanding notes go in `understanding_tracker.md` or slide notes.

## Researcher-led reflection
At results, dead ends, surprises — ask 2–3 of these **before** proposing next experiments:
- What is the most surprising observation?
- What does the current explanation fail to account for?
- Which assumption might be fundamentally wrong?
- Are we optimizing the wrong objective?
- Is there a simpler explanation?
- What important question has not been asked?
- Could the problem be reframed more fundamentally?
Record answers as `RESEARCHER-ORIGINATED` ideas in `research_state.md`; your own
suggestions afterwards as `AI-SUGGESTED`.
