# AgentGuard: Classical ML for Step-Level Risk Localization on HINTBench

Data Science CCP semester project (NUTECH, BS Software Engineering).

## Problem
Classify AI agent execution steps into 6 safety classes (Safe, Goal, Capability,
Factual, Procedural, State) and localize risky steps in a trajectory, using
classical ML (TF-IDF + LinearSVC / Logistic Regression) on the HINTBench benchmark.

## Dataset
HINTBench (Wang et al., 2026): https://arxiv.org/abs/2604.13954
Code/data: https://github.com/Jiacheng-31/HINTBench

## Setup
pip install -r requirements.txt

## Structure
- data/ — HINTBench trajectory data
- notebooks/ — EDA and Assignment 3 notebooks
- src/ — reusable pipeline code (Assignment 4 onward)
- reports/ — assignment reports and figures

## Team
Shoaib Baloch (44), Abdur Rehman (34), Dawar Raza (58), Hamza Tariq (24), Abdulla Adil (26)