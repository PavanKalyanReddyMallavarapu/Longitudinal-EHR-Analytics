from pathlib import Path
import pandas as pd, numpy as np
import statsmodels.api as sm
from statsmodels.genmod.generalized_estimating_equations import GEE
from statsmodels.genmod.families import Gaussian
from statsmodels.genmod.cov_struct import Exchangeable
import matplotlib.pyplot as plt

df = pd.read_csv(Path(__file__).parents[1]/"data/raw/panel.csv")

# GEE as a practical longitudinal approach for correlated repeated measures
X = df[["month","treat","age"]].copy()
X["month_x_treat"] = df["month"]*df["treat"]
X = sm.add_constant(X.astype(float))
y = df["symptom_score"].astype(float)

model = GEE(y, X, groups=df["patient_id"], cov_struct=Exchangeable(), family=Gaussian())
res = model.fit()
res.summary().tables[1].to_csv(Path(__file__).parents[1]/"outputs/tables/gee_summary.csv")

# Plot mean trajectory by treat
fig = plt.figure()
for g,label in [(0,"Control"),(1,"Treated")]:
    sub = df[df.treat==g].groupby("month")["symptom_score"].mean()
    plt.plot(sub.index, sub.values, label=label)
plt.xlabel("Month"); plt.ylabel("Mean symptom score")
plt.title("Longitudinal trajectory by treatment")
plt.legend()
fig.savefig(Path(__file__).parents[1]/"outputs/figures/trajectory.png", dpi=200, bbox_inches="tight")
plt.close(fig)

(Path(__file__).parents[1]/"report/summary.md").write_text(
    f"# Longitudinal Results\n\nRows={len(df):,}\nPatients={df.patient_id.nunique():,}\n"
)
print("✅ longitudinal outputs written")
