r"""
train_model.py - train and test a Random Forest and an XGBoost model on a table of data (CSV or Excel).

HOW TO USE
  1. Open "Anaconda Prompt", then type:   conda activate ml
  2. Go to this folder:                     cd /d C:\Projects\Anaconda-ML-Setup
  3. Run:                                   python train_model.py
  The first time, it trains on the example data (Benjamin's 6,000 flood/dry points from Bayelsa).
  To use your own data, change ONLY the settings in the box below, save, and run again.

WHAT IT DOES
  - reads the table; one row = one sample, one column = one factor, plus one "target" column (the answer)
  - decides whether the task is CLASSIFICATION (target is a class, e.g. flood/dry) or REGRESSION (target is
    a number, e.g. depth in metres), unless you set TASK yourself
  - holds back part of the rows (TEST_SHARE) and never shows them to the models while they learn
  - trains Random Forest and XGBoost on the rest, then tests both on the held-back rows
  - writes everything into a new folder  results\run_<date_time>\  (nothing is ever overwritten)
"""

# ============================ SETTINGS: change these for your own data ============================
DATA_FILE = r"example_data\bayelsa_flood_points.csv"   # your file (.csv, .xlsx or .xls); full path is fine
TARGET_COLUMN = "flood"                                 # the column holding the answer the model must learn
IGNORE_COLUMNS = ["x", "y"]                             # columns that are NOT factors (IDs, coordinates, names)
FEATURE_COLUMNS = None                                  # None = use every other column; or a list, e.g. ["slope", "twi"]
TASK = "auto"                                           # "auto", "classification" or "regression"
TEST_SHARE = 0.30                                       # share of rows held back for testing (0.30 = 30%)
SEED = 42                                               # fixed number so every run gives the same result
# ===================================================================================================

import os
import sys
import json
from datetime import datetime

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")                     # draw charts straight to files (no pop-up windows)
import matplotlib.pyplot as plt
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.metrics import (accuracy_score, roc_auc_score, confusion_matrix, classification_report,
                             RocCurveDisplay, r2_score, mean_squared_error, mean_absolute_error)

try:
    from xgboost import XGBClassifier, XGBRegressor
    HAVE_XGB = True
except ImportError:
    HAVE_XGB = False
    print("Note: XGBoost is not installed in this environment, so only Random Forest will run.")

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)                            # so that relative paths such as example_data\... always work


def stop(message):
    print("\nPROBLEM: " + message)
    sys.exit(1)


# ---------- 1. Read the data ----------
if not os.path.exists(DATA_FILE):
    stop(f"the file '{DATA_FILE}' was not found. Check DATA_FILE at the top of this script.")
if DATA_FILE.lower().endswith((".xlsx", ".xls")):
    df = pd.read_excel(DATA_FILE)
else:
    df = pd.read_csv(DATA_FILE)
print(f"Read {len(df):,} rows and {df.shape[1]} columns from {DATA_FILE}")

if TARGET_COLUMN not in df.columns:
    stop(f"there is no column called '{TARGET_COLUMN}'. The columns are: {list(df.columns)}")
if FEATURE_COLUMNS is None:
    features = [c for c in df.columns if c != TARGET_COLUMN and c not in IGNORE_COLUMNS]
else:
    missing = [c for c in FEATURE_COLUMNS if c not in df.columns]
    if missing:
        stop(f"these factor columns were not found: {missing}")
    features = list(FEATURE_COLUMNS)

text_cols = [c for c in features if not pd.api.types.is_numeric_dtype(df[c])]
if text_cols:
    stop(f"these factor columns contain text, not numbers: {text_cols}. "
         "Convert them to numbers or add them to IGNORE_COLUMNS.")

before = len(df)
df = df.dropna(subset=features + [TARGET_COLUMN])
if len(df) < before:
    print(f"Removed {before - len(df):,} rows with empty cells.")
X = df[features].to_numpy(dtype=float)
y_raw = df[TARGET_COLUMN]
print(f"Factors used ({len(features)}): {', '.join(features)}")

# ---------- 2. Classification or regression? ----------
task = TASK
if task == "auto":
    numeric = pd.api.types.is_numeric_dtype(y_raw)
    task = "regression" if (numeric and y_raw.nunique() > 10) else "classification"
print(f"Task: {task}")

if task == "classification":
    encoder = LabelEncoder()               # turns any class names into 0, 1, 2, ... (XGBoost needs this)
    y = encoder.fit_transform(y_raw)
    classes = [str(c) for c in encoder.classes_]
    counts = pd.Series(y_raw).value_counts()
    print("Rows per class: " + ", ".join(f"{k} = {v:,}" for k, v in counts.items()))
    if counts.min() < 10:
        stop("at least one class has fewer than 10 rows; that is too few to train and test.")
else:
    y = y_raw.to_numpy(dtype=float)

# ---------- 3. Hold back the test rows ----------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=TEST_SHARE, random_state=SEED, stratify=y if task == "classification" else None)
print(f"Training rows: {len(y_train):,}   Test rows (held back): {len(y_test):,}")

# ---------- 4. The models ----------
models = {}
if task == "classification":
    models["RandomForest"] = RandomForestClassifier(n_estimators=500, min_samples_leaf=2, n_jobs=-1, random_state=SEED)
    if HAVE_XGB:
        models["XGBoost"] = XGBClassifier(n_estimators=400, max_depth=6, learning_rate=0.05, subsample=0.8,
                                          colsample_bytree=0.8, random_state=SEED, n_jobs=-1)
else:
    models["RandomForest"] = RandomForestRegressor(n_estimators=500, min_samples_leaf=2, n_jobs=-1, random_state=SEED)
    if HAVE_XGB:
        models["XGBoost"] = XGBRegressor(n_estimators=400, max_depth=6, learning_rate=0.05, subsample=0.8,
                                         colsample_bytree=0.8, random_state=SEED, n_jobs=-1)

out = os.path.join(HERE, "results", "run_" + datetime.now().strftime("%Y%m%d_%H%M%S"))
os.makedirs(out)
summary = {"data_file": DATA_FILE, "target": TARGET_COLUMN, "task": task, "factors": features,
           "rows_train": int(len(y_train)), "rows_test": int(len(y_test)), "models": {}}
report_lines = []

if task == "classification":
    fig_roc, ax_roc = plt.subplots(figsize=(5, 5))

for name, model in models.items():
    print(f"\nTraining {name}...")
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    res = {}
    if task == "classification":
        res["accuracy"] = round(float(accuracy_score(y_test, pred)), 4)
        prob = model.predict_proba(X_test)
        if len(classes) == 2:
            res["auc"] = round(float(roc_auc_score(y_test, prob[:, 1])), 4)
            RocCurveDisplay.from_predictions(y_test, prob[:, 1], name=name, ax=ax_roc)
        else:
            res["auc_one_vs_rest"] = round(float(roc_auc_score(y_test, prob, multi_class="ovr")), 4)
        cm = confusion_matrix(y_test, pred)
        res["confusion_matrix (rows = true class, columns = predicted)"] = cm.tolist()
        report_lines += [f"===== {name} =====", f"Classes: {classes}",
                         classification_report(y_test, pred, target_names=classes), ""]
        print(f"  accuracy {res['accuracy']:.3f}   AUC {res.get('auc', res.get('auc_one_vs_rest')):.3f}")
    else:
        res["r2"] = round(float(r2_score(y_test, pred)), 4)
        res["rmse"] = round(float(np.sqrt(mean_squared_error(y_test, pred))), 4)
        res["mae"] = round(float(mean_absolute_error(y_test, pred)), 4)
        print(f"  R2 {res['r2']:.3f}   RMSE {res['rmse']:.4g}   MAE {res['mae']:.4g}")
        fig, ax = plt.subplots(figsize=(5, 5))
        ax.scatter(y_test, pred, s=6, alpha=0.5)
        lims = [min(y_test.min(), pred.min()), max(y_test.max(), pred.max())]
        ax.plot(lims, lims, "k--", lw=1)
        ax.set_xlabel("True value"); ax.set_ylabel("Predicted value"); ax.set_title(f"{name}: test rows")
        fig.tight_layout(); fig.savefig(os.path.join(out, f"predicted_vs_true_{name}.png"), dpi=200); plt.close(fig)

    imp = pd.Series(model.feature_importances_, index=features).sort_values()
    res["importance"] = {k: round(float(v), 4) for k, v in imp[::-1].items()}
    imp[::-1].to_csv(os.path.join(out, f"importance_{name}.csv"), header=["importance"])
    fig, ax = plt.subplots(figsize=(6, 0.35 * len(features) + 1.2))
    imp.plot.barh(ax=ax, color="#3b7dd8"); ax.set_title(f"Factor importance: {name}"); ax.set_xlabel("importance")
    fig.tight_layout(); fig.savefig(os.path.join(out, f"importance_{name}.png"), dpi=200); plt.close(fig)

    joblib.dump({"model": model, "features": features, "task": task,
                 "classes": classes if task == "classification" else None},
                os.path.join(out, f"model_{name}.joblib"))
    summary["models"][name] = res

if task == "classification":
    ax_roc.plot([0, 1], [0, 1], "k--", lw=1); ax_roc.set_title("ROC curves (test rows)")
    fig_roc.tight_layout(); fig_roc.savefig(os.path.join(out, "roc_curves.png"), dpi=200); plt.close(fig_roc)
    with open(os.path.join(out, "classification_report.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(report_lines))

with open(os.path.join(out, "metrics.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2)
print(f"\nDone. All results are in:\n  {out}")
