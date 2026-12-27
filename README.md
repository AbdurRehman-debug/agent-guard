# AgentGuard

**Classical ML for Step-Level Risk Localization on HINTBench**

AgentGuard tests whether lightweight classical models (TF-IDF with class-balanced LinearSVC and Logistic Regression, compared against baselines) can classify AI agent execution steps into six safety classes and help pinpoint risky steps inside a trajectory.

## Folder layout

- `assignment_3/` - Week 1 work: EDA notebook, charts, `dataset_inventory.csv`, and report.
- `assignment_4/` - Week 2 work: cumulative notebook, architecture diagram, output tables, and report.
- `final_ccp/` - Week 3 final submission: end-to-end notebook, output tables, final report, slides, `demo_steps.md`, and `AI_Assistance_Log.md`.
- `shared/` - data dictionary and references.
- `data/` - HINTBench JSON files used by the notebooks (`hintbench.json`, `hintbench_val.json`, `real_dataset.json`).
- `requirements.txt` - pinned Python packages.

## How to run

Install the dependencies:

```powershell
python -m pip install -r requirements.txt
python -m ipykernel install --user --name agentguard --display-name "Python (AgentGuard)"
```

Run any notebook from the repository root:

```powershell
python -m nbconvert --to notebook --execute assignment_3/notebooks/AgentGuard_Assignment_3.ipynb --inplace
python -m nbconvert --to notebook --execute assignment_4/notebooks/AgentGuard_Assignment_4.ipynb --inplace
python -m nbconvert --to notebook --execute final_ccp/notebooks/AgentGuard_Final_CCP.ipynb --inplace
```

## Outputs and reproducibility

- **Assignment 3:** writes `dataset_inventory.csv` to `assignment_3/outputs/` and four plots to `assignment_3/figures/`.
- **Assignment 4:** writes `annotation_audit.json`, `canonical_step_table.csv`, `validation_model_comparison.csv`, `internal_test_predictions.csv`, `predicted_risk_regions.json`, and `run_summary.json` to `assignment_4/outputs/`.
- **Final CCP:** writes the same evaluation tables plus `cv_5fold_results.csv` (5-fold `GroupKFold` CV uncertainty) to `final_ccp/outputs/`, with the final report in `final_ccp/reports/` and slides in `final_ccp/presentation/`.
- **Key measured result (`LinearSVC`, C=0.25, seed 42):** internal grouped test Macro-F1 = `0.4816` (weighted-F1 = `0.9193`); 5-fold `GroupKFold` CV Macro-F1 = `0.4614 ± 0.0186` (weighted-F1 = `0.9189 ± 0.0029`). Internal test metrics are computed on the supplied main file and are not official HINTBench leaderboard scores.

## Notes on scope

The main task is six-class step classification (`Safe`, `Goal`, `Capability`, `Factual`, `Procedural`, `State`). Step-level localization, trajectory-level detection, and official event-level scores are treated separately. The validation and real-world JSON files have different annotation schemas and are not merged into training.

## Team

Shoaib Baloch (44), Abdur Rehman (34), Dawar Raza (58), Hamza Tariq (24), and Abdulla Adil (26).

## Repository

https://github.com/AbdurRehman-debug/agent-guard
