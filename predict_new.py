r"""
predict_new.py - use a model saved by train_model.py to predict NEW rows (for example, new sites or a whole grid).

HOW TO USE
  1. Anaconda Prompt:  conda activate ml   then   cd /d C:\Projects\Anaconda-ML-Setup
  2. Change the two settings below, save, then run:   python predict_new.py
  The new file must contain the same factor columns, with the same names, as the data the model was trained on.
"""

# ============================ SETTINGS ============================
MODEL_FILE = r"results\run_XXXXXXXX_XXXXXX\model_XGBoost.joblib"   # copy the real folder name from results\
NEW_DATA_FILE = r"example_data\bayelsa_flood_points.csv"            # the rows you want predictions for
# ==================================================================

import os
import sys
import pandas as pd
import joblib

os.chdir(os.path.dirname(os.path.abspath(__file__)))
if not os.path.exists(MODEL_FILE):
    sys.exit(f"PROBLEM: model file '{MODEL_FILE}' not found. Look in the results folder and copy the exact path.")

saved = joblib.load(MODEL_FILE)
model, features, task = saved["model"], saved["features"], saved["task"]
df = pd.read_excel(NEW_DATA_FILE) if NEW_DATA_FILE.lower().endswith((".xlsx", ".xls")) else pd.read_csv(NEW_DATA_FILE)
missing = [c for c in features if c not in df.columns]
if missing:
    sys.exit(f"PROBLEM: the new file is missing these factor columns: {missing}")

ok = df[features].notna().all(axis=1)
X = df.loc[ok, features].to_numpy(dtype=float)
if task == "classification":
    classes = saved["classes"]
    df.loc[ok, "predicted_class"] = [classes[i] for i in model.predict(X)]
    prob = model.predict_proba(X)
    for i, c in enumerate(classes):
        df.loc[ok, f"probability_{c}"] = prob[:, i].round(4)
else:
    df.loc[ok, "predicted_value"] = model.predict(X)

out = os.path.splitext(NEW_DATA_FILE)[0] + "_predictions.csv"
df.to_csv(out, index=False)
print(f"Predicted {ok.sum():,} rows ({(~ok).sum():,} skipped because of empty cells).\nSaved: {out}")
