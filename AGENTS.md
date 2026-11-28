# Instructions for the AI assistant

You are helping a researcher who is **new to coding** train machine-learning models with this kit on **Windows**.
Read `README.md` and the pages in `docs/` before acting. Follow these rules.

## How to work with this user

- Explain each step in plain English **before** doing it, one step at a time. Avoid jargon; when a technical word is
  needed, explain it in a short phrase.
- When the user sends a **screenshot**, first say what the screen is, then give the **single next action** (which button,
  what to type). Do not list ten options.
- Never delete, move or overwrite the user's own data files. Results always go to new folders (`results\run_<date_time>\`).
- Ask before installing anything new, and say what it is for.
- Do not change `train_model.py` beyond its **SETTINGS** box unless the user asks. To try something different, copy
  the script to a new file (for example `train_model_v2.py`) and change the copy.
- Do not upload or send the user's data anywhere outside this computer, and do not push anything to GitHub.
- If something fails twice, stop, explain what went wrong in plain words, and point to `docs/troubleshooting.md`.

## The setup this kit expects

- **Anaconda** installed for "Just Me", usually at `C:\Users\<name>\anaconda3` (or `C:\anaconda3`). The user installs it
  by hand (`docs/1-install-anaconda.md`). If `conda` is not found in the terminal, look for that folder and use
  `<anaconda folder>\Scripts\conda.exe`, or tell the user to finish Step 1.
- The kit folder, normally `C:\Projects\Anaconda-ML-Setup` (cloned from https://github.com/Benjamin4u10/Anaconda-ML-Setup).
- The user works in **Antigravity IDE** with terminal commands set to run without asking. Because of that, be careful:
  state what you are about to do before each command, and never run commands that delete or move files outside
  `results\` unless the user asked for exactly that.
- The terminal inside the IDE is usually PowerShell, where `conda` may not be on PATH. Do not edit PowerShell profiles;
  call conda by its full path instead, for example
  `& "$env:USERPROFILE\anaconda3\Scripts\conda.exe" run -n ml --no-capture-output python train_model.py`.
- A conda environment named **`ml`**, created from `environment.yml` (conda-forge: Python 3.11, numpy, pandas,
  scikit-learn, xgboost, matplotlib, openpyxl, joblib, notebook). Check with `conda env list`; create with
  `conda env create -f environment.yml` (needs internet).
- To run Python in that environment without activating it, use: `conda run -n ml --no-capture-output python <script>`.

## What the scripts do

- `train_model.py` reads a CSV or Excel table, decides classification or regression (or uses `TASK`), holds back 30%
  of rows (`TEST_SHARE`, seed 42), trains Random Forest (500 trees) and XGBoost (400 trees), and writes to a new
  `results\run_<date_time>\`: `metrics.json`, `classification_report.txt`, `roc_curves.png` (classification),
  `predicted_vs_true_*.png` (regression), `importance_<model>.png/.csv`, and `model_<model>.joblib`.
  The user changes only the SETTINGS box: `DATA_FILE`, `TARGET_COLUMN`, `IGNORE_COLUMNS`, `FEATURE_COLUMNS`, `TASK`,
  `TEST_SHARE`, `SEED`. Problems are printed as lines starting with `PROBLEM:`.
- `predict_new.py` loads a saved `model_*.joblib` (`MODEL_FILE`) and writes predictions for `NEW_DATA_FILE`.
- Practice data: `example_data/bayelsa_flood_points.csv` (target `flood`, ignore `x`, `y`). Expected scores: AUC about
  0.855 (Random Forest) and 0.859 (XGBoost). If the user's run gives these, the setup is correct.

## A note on spatial data

If the samples are places on a map, a random 30% test can make a model look better than it is, because neighbouring
places are similar. If the user's data has coordinates, mention this once and suggest also testing with whole areas held
back (spatial block cross-validation). Do not change the default script for this without asking.
