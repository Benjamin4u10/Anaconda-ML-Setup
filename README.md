# Anaconda ML Setup

Set up Anaconda on a Windows PC from scratch, then train and test **Random Forest** and **XGBoost** models on any table of data (CSV or Excel).

This is the same setup and the same two models used for a flood-susceptibility model of Bayelsa State, Nigeria. Its 6,000 training points come with the repo as example data, so the first run proves everything works before you use your own data.

## Quick start

If Anaconda is already installed, open **Anaconda Prompt** and run:

```bat
cd /d C:\Anaconda-ML-Setup
conda env create -f environment.yml
conda activate ml
python train_model.py
```

Results appear in `results\run_<date_time>\`.

If Anaconda is not installed yet, follow the steps below in order.

## Step-by-step guide

| Step | What you do | Done once? |
|---|---|---|
| [1. Install Anaconda](docs/1-install-anaconda.md) | Download and install Anaconda; open Anaconda Prompt | Yes |
| [2. Create the environment](docs/2-create-environment.md) | Download this repo; install the ML packages into an environment called `ml` | Yes |
| [3. Train the first model](docs/3-first-model.md) | Run the training script on the example data | Yes |
| [4. Read the results](docs/4-reading-results.md) | What accuracy, AUC, the confusion matrix and factor importance mean | |
| [5. Use your own data](docs/5-your-own-data.md) | Prepare your table, change three settings, train, predict new rows | |
| [6. Extras](docs/6-extras.md) | Jupyter Notebook, Spyder, GIS packages, more environments, spatial data | |
| [Troubleshooting](docs/troubleshooting.md) | Common errors and their fixes | |

The first time takes 45–60 minutes, mostly downloading: about 1 GB for the installer and 300–500 MB for the packages. After that, the routine is three commands:

```bat
conda activate ml
cd /d C:\Anaconda-ML-Setup
python train_model.py
```

## What is in this repo

| File | Purpose |
|---|---|
| `environment.yml` | List of packages for the `ml` environment (Python 3.11, pandas, scikit-learn, XGBoost, matplotlib, Jupyter) |
| `train_model.py` | Trains and tests Random Forest and XGBoost. Edit only the **SETTINGS** box at the top |
| `predict_new.py` | Loads a trained model and predicts new rows |
| `example_data/bayelsa_flood_points.csv` | 6,000 places in Bayelsa State (3,000 flooded in 2022, 3,000 dry) with six terrain and river factors |

## What `train_model.py` does

1. Reads your table: one row per sample, one column per factor, one target column (the answer).
2. Detects the task: **classification** if the target is a class (flood/dry, low/medium/high), **regression** if it is a measured number.
3. Holds back 30% of the rows for testing; the models never see them while learning.
4. Trains Random Forest (500 trees) and XGBoost (400 trees) on the other 70%.
5. Tests both on the held-back rows. It saves the scores, the charts, the factor importance and the trained models to a new folder; earlier results are never overwritten.

With the example data, the test scores are Random Forest AUC 0.855 and XGBoost AUC 0.859.

---
Prepared by Benjamin Obadimu, Department of Surveying and Geoinformatics, University of Ilorin, November 2026.
