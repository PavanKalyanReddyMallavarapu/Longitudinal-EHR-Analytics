import json
from pathlib import Path
import numpy as np, pandas as pd

cfg = json.loads((Path(__file__).parents[1]/"config.json").read_text())
np.random.seed(cfg["seed"])
n = cfg["n_patients"]; months=cfg["months"]

age = np.clip(np.random.normal(54, 15, n), 18, 90)
treat = (np.random.rand(n) < (0.35 + 0.1*(age>65))).astype(int)
baseline = np.random.normal(50, 10, n) + 4*(age>65) + 3*treat

rows=[]
for i in range(n):
    for m in range(months):
        time = m
        # recovery trend: treated improves slightly faster; older recover slower
        y = baseline[i] - 1.2*time - 0.6*treat[i]*time + 0.4*(age[i]>65)*time + np.random.normal(0, 4)
        # missing visits
        if np.random.rand() < 0.08: 
            continue
        rows.append([i+1, time, age[i], treat[i], y])
df = pd.DataFrame(rows, columns=["patient_id","month","age","treat","symptom_score"])
out = Path(__file__).parents[1]/"data/raw"; out.mkdir(parents=True, exist_ok=True)
df.to_csv(out/"panel.csv", index=False)
print("✅ wrote data/raw/panel.csv")
