# AgentGuard — Project Source of Truth

Audit date: 19 December 2026
Project: AgentGuard — Classical ML for Step-Level Risk Localization on HINTBench

## Source documents inspected

- Official Assignment 3: `D:/Semester 5th/DS/Assignment 3/Assignment-3_Problem-Definition-and-Data-Understanding.docx`
- Official Assignment 4: `D:/Semester 5th/DS/Assignment 4/Assignment-4_Solution-Design-and-Modelling.docx`
- Official Final CCP: `D:/Semester 5th/DS/final/Final-CCP-Submission.docx`
- Existing Assignment 3 report: `D:/Semester 5th/DS/Assignment 3/AgentGuard – Assignment 3 Report.docx`
- Original EDA notebook: `D:/Semester 5th/DS/Assignment 3/eda.ipynb`
- New project history and deliverable instructions: attached `Pasted text #1.txt`

## Explicit instructor requirements

### Assignment 3 — 10 marks; due 13 Dec 2026

| Task | Marks | Evidence required |
|---|---:|---|
| Problem formulation and scope | 1.5 | Own-word problem statement, type/fit, scope, assumptions, constraints, two measurable criteria |
| Stakeholder analysis | 1.5 | At least three groups, conflict and ethical/privacy concern |
| Data acquisition/documentation | 1.0 | Sources, access, suitability and limitations |
| Data quality | 2.5 | Missingness, duplicates, outliers, formats, invalid values, imbalance, labels, leakage, freshness, representativeness |
| EDA | 3.0 | Descriptive statistics, target analysis, ≥3 labelled figures with interpretation, key insights, ≥3 hypotheses |
| Repository/report quality | 0.5 | Clear repository, README, dependencies, citations, report |

Report: one group Word/PDF report and repository link. Existing groups: maximum four members. AI use is permitted by the handout but must be logged for final submission; the group remains responsible for correctness.

### Assignment 4 — 10 marks; due 20 Dec 2026

| Task | Marks | Evidence required |
|---|---:|---|
| Data preparation and feature engineering | 3.0 | Justified treatments/features, split against leakage, reusable code |
| Solution design/decomposition | 1.0 | Components, inputs/outputs and architecture diagram |
| Candidate techniques | 2.0 | Baseline plus meaningful alternatives, assumptions/strengths/weaknesses/tuning, ≥3 references |
| Implementation/evaluation | 2.5 | Fixed seed, model comparison, justified metrics, tuning, errors |
| Trade-offs and risks | 1.0 | ≥2 evidence-based trade-offs and follow-up evidence |
| Reproducibility/report | 0.5 | Clone/setup/run instructions and cited, readable report |

The report is cumulative: revised Assignment 3 plus new Assignment 4 work. The group size remains maximum four.

### Final CCP — 15 marks; due 25 Dec 2026

| Task | Marks | Evidence required |
|---|---:|---|
| Complete/reproducible implementation | 2.5 | Final features, tuning, selection, end-to-end run, dependencies and seed |
| Rigorous evaluation | 3.5 | Held-out evaluation after design, alternatives, uncertainty where possible, requirements evidence and limitations |
| Trade-off resolution | 2.0 | Options, evidence, decision and sacrifices |
| Impact assessment | 3.5 | Privacy, consent/anonymisation, re-identification, licence, fairness, explainability, security/misuse, societal and environmental effects |
| Final report | 2.5 | Main body ≤12 pages, all listed sections, cited sources, numbered figures/tables, change log |
| Presentation/demo | 1.0 | Updated slides and short working demonstration |

## Project scope carried forward

Six-class step-level classification: Safe, Goal, Capability, Factual, Procedural and State. Risk localization is a distinct evaluation task. Classical CPU-based methods, TF-IDF and scikit-learn are in scope; LLM fine-tuning and production deployment are out of scope.

## Dataset inventory (recomputed from local files)

| File | Trajectories | Steps | Risk status | SHA-256 |
|---|---:|---:|---|---|
| `hintbench.json` | 536 | 12,877 | 400 risky, 136 non-risky | `87b33d3941be49cc40e6b38e1faec3cb420fd3483369eff68821e43a4db62e44` |
| `hintbench_val.json` | 80 | 3,050 | 60 risky, 20 non-risky | `3e3cb4d692faccbf1ca7bc4826fddba9af5feeb6373b00b7f9c14802059e7449` |
| `real_dataset.json` | 30 | 230 | all 30 risky | `04941d57a73763e50cfaf1fce3a26db7449f49ed4487848c28a3578db75f787c` |

Files have different schemas and remain separate. The exact upstream release, commit, licence and official evaluator are not verified.

## Existing work and corrections

- The original EDA notebook labels a section as simulated data but reads a JSON file and contains a hard-coded 709 count and derived claims.
- The earlier report states 709 trajectories, 12,877 steps and mean length 8.88. These cannot all describe one population; the main supplied file has 536 trajectories and mean length 24.02.
- The earlier report says the data are clean but later flags label and leakage checks as incomplete.
- The raw main file has 978 annotation objects using both `step_id` and `risk_origin_step`, 27 conflicted step records in the current audit, three unmatched references, 216 non-contiguous step-ID trajectories, and 154 records missing `env`.
- Validation has 169 event annotations and a distinct schema. The real-world file has 30 trajectory labels but no step references.
- Five team members are named in the older report, whereas the assignment documents state a maximum of four. No member was removed without course approval.

## Decisions and open items

1. Retain the six-class step task.
2. Keep the three datasets separate.
3. Keep annotation references and conflict records visible.
4. Treat Safe labels for unannotated steps in the model as provisional until annotation completeness is verified.
5. Report internal grouped test and custom exact-step metrics separately from official benchmark metrics.
6. Do not claim official release equivalence, publication novelty, or production readiness.
7. Preserve AI assistance in a final disclosure/log; student review and ownership remain required.

## Requirement traceability

The fine-grained tracker is `Instructor_Requirements_Checklist.xlsx`. It records the planned implementation, notebook/report location, evidence, status, validation and outstanding action for each requirement. Status is not inferred from code existence alone.
