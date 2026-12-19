# Decision Log

| ID | Decision | Reason/evidence | Consequence or open check |
|---|---|---|---|
| D-01 | Keep six-class step classification as primary task | Established project scope and instructor-aligned research objective | Binary risk metrics remain secondary |
| D-02 | Keep main, validation and real-world JSON files separate | Annotation fields and label granularity differ | External validation scoring is not performed |
| D-03 | Retain `risk_origin_step`, `affected_steps` and `step_id` separately | Fields may encode different semantics; 216 trajectories have non-contiguous IDs | Need official annotation guide to adjudicate |
| D-04 | Exclude 27 conflicted records from current single-label fit | Avoid overwriting multi-category annotations | Training sample reduced; conflict audit retained |
| D-05 | Report three unmatched references instead of coercing | References cannot be matched confidently | Resolve with dataset documentation |
| D-06 | Mark unannotated Safe targets provisional | Annotation completeness not verified | Current model metrics depend on this assumption |
| D-07 | Split by trajectory | Prevent same-trajectory steps crossing partitions | Internal test is not official HINTBench test |
| D-08 | Use Macro-F1 for model selection | Strong class imbalance makes accuracy/weighted score misleading | Report accuracy and weighted F1 only as supporting metrics |
| D-09 | Add ComplementNB as a distinct family | Assignment 4 asks for meaningful alternatives; LR and SVC are both linear | Candidate scores still preliminary |
| D-10 | Choose LinearSVC C using validation only | Small C grid 0.25/0.5/1.0; C=0.25 best in validation | Broader search/repeated runs remain |
| D-11 | Use custom exact-step metric only as diagnostic | Official evaluator/release not verified | No Strict-F1 claim |
| D-12 | Preserve five listed members, flag roster conflict | Report names five; official handouts limit group size to four | Course-approved roster needed |
| D-13 | Include AI-assistance disclosure in final package | Assignment instructions permit use but require a log and student responsibility | Team should review and confirm the disclosure |
| D-14 | Mark unknown external checks as open | No licence, similarity result, official evaluator or LMS receipt supplied | Team obtains evidence before submission |
