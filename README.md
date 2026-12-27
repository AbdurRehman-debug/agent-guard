# AgentGuard

## Classical ML for Step-Level Risk Localization on HINTBench

AgentGuard evaluates whether lightweight classical models can classify agent execution steps into six classes and help localize risk within trajectories.

## Repository structure

- `01_Assignment_3/` — Week 1: data understanding, quality audit, EDA notebook, figures, outputs and report
- `02_Assignment_4/` — Week 2: cumulative A3 + solution design, preliminary modelling, figures, outputs and report
- `03_Final_CCP/` — Week 3: final end-to-end notebook, report, presentation, outputs and evidence (`AI_Assistance_Log.md`, `demo_steps.md`)
- `04_Shared/` — shared data-loading module (`src/agentguard_data.py`), data dictionary and references
- `data/` — supplied HINTBench JSON files (redistribution permission still requires confirmation)
- `requirements.txt` — pinned Python dependencies for reproducible execution

## Setup and execution

```powershell
python -m pip install -r requirements.txt
python -m ipykernel install --user --name agentguard --display-name "Python (AgentGuard)"
```

From the repository root, execute any submission notebook end to end:

```powershell
python -m nbconvert --to notebook --execute 01_Assignment_3/notebooks/AgentGuard_Assignment_3.ipynb --inplace
python -m nbconvert --to notebook --execute 02_Assignment_4/notebooks/AgentGuard_Assignment_4.ipynb --inplace
python -m nbconvert --to notebook --execute 03_Final_CCP/notebooks/AgentGuard_Final_CCP.ipynb --inplace
```

## Expected outputs and reproducibility

- **Assignment 3:** `01_Assignment_3/outputs/dataset_inventory.csv` and figures `figure_01`–`figure_04` under `01_Assignment_3/figures/`.
- **Assignment 4:** `annotation_audit.json`, `canonical_step_table.csv`, `validation_model_comparison.csv`, `internal_test_predictions.csv`, `predicted_risk_regions.json` and `run_summary.json` under `02_Assignment_4/outputs/`, plus `02_Assignment_4/figures/figure_01_architecture.png`.
- **Final CCP:** the same core evaluation artifacts under `03_Final_CCP/outputs/`, with the final report in `03_Final_CCP/reports/` and slides in `03_Final_CCP/presentation/`.
- **Random seed:** `42` with an internal trajectory-grouped split. Internal test metrics are computed on the supplied main file and are not official HINTBench benchmark scores.

## Project boundaries

The primary task is six-class step classification: Safe, Goal, Capability, Factual, Procedural and State. Exact-step localization, trajectory-level detection and official event-level localization are kept separate. The supplied validation and real-world files have different annotation coverage and are not silently merged into model training.

## Team

 Shoaib Baloch (44), Abdur Rehman (34), Dawar Raza (58), Hamza Tariq (24) and Abdulla Adil (26). 

## Repository

https://github.com/AbdurRehman-debug/agent-guard
