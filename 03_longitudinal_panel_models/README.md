# Project 3 — Longitudinal EHR Analytics (Repeated Measures)

Create a patient-month panel, model symptom trajectories with a correlated-repeated-measures approach (GEE), and produce clinician-friendly trend plots.

## How to run
```bash
pip install -r requirements.txt
python src/00_generate_longitudinal_panel.py
python src/01_longitudinal_model_gee.py
```

## Outputs
- `outputs/tables/`
- `outputs/figures/`
- `report/`
