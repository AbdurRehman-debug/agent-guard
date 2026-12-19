# AgentGuard

## Classical ML for Step-Level Risk Localization on HINTBench

AgentGuard evaluates whether lightweight classical models can classify agent execution steps into six classes and help localize risk within trajectories.

## Separate submissions

- `01_Assignment_3/` — data understanding, quality audit and EDA
- `02_Assignment_4/` — cumulative Assignment 3 plus solution design and preliminary modelling
- `03_Final_CCP/` — final-stage end-to-end notebook, report, presentation and evidence
- `00_Project_Audit/` — source-of-truth, status, decisions and detailed instructor checklist
- `04_Shared/` — shared code, data dictionary, references and pinned dependencies
- `05_Research_Development/archive/` — clearly labelled earlier working drafts and outputs
- `data/` — supplied JSON files; redistribution permission still requires confirmation

## Setup and execution

```powershell
python -m pip install -r requirements.txt
python -m ipykernel install --user --name agentguard --display-name "Python (AgentGuard)"
```

From the repository root, execute a submission notebook with:

```powershell
python -m nbconvert --to notebook --execute 01_Assignment_3/notebooks/AgentGuard_Assignment_3.ipynb --inplace
python -m nbconvert --to notebook --execute 02_Assignment_4/notebooks/AgentGuard_Assignment_4.ipynb --inplace
python -m nbconvert --to notebook --execute 03_Final_CCP/notebooks/AgentGuard_Final_CCP.ipynb --inplace
```

Generated figures and tables are placed under each submission's `figures/` and `outputs/` folders. The A4/final model uses seed 42 and an internal trajectory-grouped split. The test metrics are internal to the supplied main file and are not official HINTBench scores.

## Project boundaries

The primary task is six-class step classification: Safe, Goal, Capability, Factual, Procedural and State. Exact-step localization, trajectory-level detection and official event-level localization are kept separate. The supplied validation and real-world files have different annotation coverage and are not silently merged into model training.

## Team

The earlier report lists Shoaib Baloch (44), Abdur Rehman (34), Dawar Raza (58), Hamza Tariq (24) and Abdulla Adil (26). Assignment handouts specify a maximum group of four; obtain the course-approved roster before submission rather than changing the list without confirmation.

## Repository

https://github.com/AbdurRehman-debug/agent-guard
