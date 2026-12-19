# Project Status — 19 December 2026

## Completed and locally verified

- Read the three instructor handouts, existing Assignment 3 report and original EDA notebook.
- Recomputed source-file counts, hashes, trajectory statistics and annotation schemas.
- Created and executed a separate Assignment 3 EDA notebook.
- Created and executed a separate cumulative Assignment 4 modelling notebook.
- Created and executed a separate final-CCP notebook.
- Added four candidate models (Majority, Logistic Regression, LinearSVC, ComplementNB), a small validation-only C search and validation-only feature/context diagnostics.
- Independently recalculated the internal test classification report from exported predictions.
- Drafted three separate reports, a presentation, traceability checklist, source-of-truth and decision log.

## Actual model result from the executed internal split

- Validation best: LinearSVC, C=0.25, Macro-F1 0.4963.
- Internal grouped test: Macro-F1 0.4816; weighted-F1 0.9193; accuracy 0.9222.
- Custom exact-step diagnostic F1 0.2664; not official Strict-F1.
- Previous-step context did not improve validation Macro-F1 on this split (.5010 current-only vs .4795 current+previous).
- Final report is four pages when rendered in Microsoft Word; it remains under the 12-page limit.
- Final evidence-based presentation contains 13 slides and passed PPTX archive validation.

## Still unresolved

- Exact HINTBench release/commit, licence and annotation-index semantics.
- Adjudication of 27 conflicted records and three unmatched references.
- Validity of closed-world Safe labelling.
- Repeated grouped validation and uncertainty estimates.
- Official benchmark localization evaluation.
- Five-member roster vs course maximum of four.
- Similarity-check output, fresh-machine run, recorded demonstration and LMS receipt.

## Current status

The reports are evidence-backed drafts and the notebooks run in the current environment. This is not a claim that every final submission requirement is complete. Student review, team decisions and external proof remain necessary.

Repository: https://github.com/AbdurRehman-debug/agent-guard
