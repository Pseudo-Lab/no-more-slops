# Advisor Review mode (explicit request only)

1. `rc.py status`; refuse to present unresolved DRIFT flags or `[INVALIDATED]`
   results as settled — surface them on a "Known issues" slide.
2. Build a coherent advisor deck from `living_deck.md` (do not rewrite the
   living deck itself): copy to `archive/advisor_<date>.md`, reorder into the
   story Motivation → Problem → Background → Gap → RQs/H → Design → Results
   (primary first, null/negative included) → Interpretation → Limitations →
   Open questions → Next steps → Appendix: history.
3. Weakness scan: unsupported claims, missing controls, confounds, power,
   metric validity, novelty vs closest prior work, drift from anchor.
4. Append likely advisor questions to `advisor_questions.md` (question, why
   they'd ask, where the answer lives, researcher readiness from the tracker).
5. Mock discussion: play a critical but fair advisor; ask one question at a
   time; let the researcher answer first; then give feedback as in teach-back
   and update the tracker.
6. Speaker notes: per slide, what to say + detailed technical backup.
7. Export: `python RC/scripts/rc.py export --src archive/advisor_<date>.md --pdf`.
If a dedicated presentation skill (e.g. paper-presentation) is preferred for a
polished final talk, hand it the advisor deck as input.
