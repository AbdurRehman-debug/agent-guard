# AgentGuard

## Classical ML for Step-Level Risk Localization on HINTBench

AgentGuard studies whether classical machine-learning methods can identify and classify risky execution steps in agent trajectories.

## Repository

- `data/` — supplied HINTBench JSON datasets
- `notebooks/AgentGuard.ipynb` — complete data audit, EDA, modelling and evaluation workflow
- `reports/AgentGuard_Final_Report.docx` — consolidated project report
- `reports/AgentGuard_Final_Presentation.pptx` — final project presentation
- `requirements.txt` — Python dependencies

## Setup

```bash
python -m pip install -r requirements.txt
```

Open `notebooks/AgentGuard.ipynb` from the repository root or run it from the `notebooks/` directory. The notebook loads JSON files from `data/`.

## Reproducibility

The primary run uses seed 42. Trajectory-level grouping should be used for data splitting. Reported metrics must be interpreted separately for six-class step classification, binary risk detection and risk localization.

## Team

- Shoaib Baloch (44)
- Abdur Rehman (34)
- Dawar Raza (58)
- Hamza Tariq (24)
- Abdulla Adil (26)
