# Candidatura Patterns

Portable patterns extracted from an internal application workflow, and the parts deliberately left behind.

## Patterns kept

1. **Gate before pack.** The CV audit is ordered before Match and before drafting, because a tailored pack built on a hiding CV wastes the user's effort and produces confident nonsense.
2. **Intake as a table.** Offer, CV, LinkedIn, language, threshold, salary floor, deal-breakers, file consent. Every empty cell is either asked or marked unknown; none is filled by assumption.
3. **Offer decomposition with quoted lines.** Every `MUST`, `NICE`, and `HOUSE` item keeps the line that produced it, so a disputed score can be argued against the posting instead of against the model.
4. **Evidence pointers.** `[CV:...]`, `[LI:...]`, `[U]`, `[CALC]`, `TODO` - the same scheme as `cv-seniority-audit`, so a user running both skills sees one vocabulary instead of two.
5. **Single threshold.** The user's number decides. The skill suggests once and never negotiates.
6. **Noise as a fact.** Under 50% is labeled noise in the output whether or not the user proceeds. It informs without blocking what they are allowed to do.
7. **Drift reconciliation.** When the CV and the live profile disagree, the profile wins for the profile sub-assessment and both versions are shown. Averages hide the problem.
8. **Cooldown awareness.** Some companies enforce a reapply window, commonly around six months. Mention it when the user reports a recent application to the same company, and invent no history.
9. **Recorded overrides.** An override is written into the output as `squeeze-override: true`. A silent override becomes a lie by omission in the next application.
10. **Delivery boundary.** Every run ends by saying what was written and what was not.

## Left behind on purpose

| Internal artifact | Why it does not travel |
| --- | --- |
| Private knowledge-base paths and note hierarchy | The skill must run anywhere, for anyone, without a knowledge base |
| Internal link syntax and backlinks | Same reason: they break outside the system that defines them |
| Personal salary law | One person's floor is not a rule for another candidate |
| Brand, tone, and style files | Host-specific; the offer's register governs here |
| Three-zone Match UX | A threshold plus an explicit override is simpler and says the same thing |
| Automatic commits or note writes | The default is chat only; files are opt-in and final-only |

## Failure modes this design prevents

- **Tailoring a hiding CV.** The gate blocks it, or records that the user chose to proceed anyway.
- **Score inflation.** Must-haves cannot be quietly demoted, and rounding up to clear a threshold is forbidden.
- **Ghost LinkedIn reads.** A blocked profile is declared, never simulated.
- **Threshold drift.** Suggested numbers are labeled as suggestions, and the user's number is the one applied.
- **Leftover render junk.** Intermediates are deleted and the deletion is reported.
