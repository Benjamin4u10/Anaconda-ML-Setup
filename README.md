# Anaconda ML Setup

Train **Random Forest** and **XGBoost** models on your own data with **Anaconda**, with the **Antigravity IDE** agent
doing the typing. Windows.

## The plan

1. **[Install the Antigravity IDE](docs/1-install-antigravity-ide.md)**: Google's AI coding editor.
2. **[Install Anaconda](docs/2-install-anaconda.md)**: Python and the machine-learning tools.
3. **[Open Anaconda Prompt](docs/3-open-anaconda-prompt.md)**: where every command runs; check that Anaconda works.
4. **[Set up Antigravity and clone this kit](docs/4-set-up-antigravity.md)**: let the agent run on its own, then tell it to clone
   `https://github.com/Benjamin4u10/Anaconda-ML-Setup` and open the cloned folder.
5. **[Train your model with Antigravity](docs/5-train-with-antigravity.md)**: ready-to-copy requests, from the first test run
   to training on your own data.

The agent reads [`AGENTS.md`](AGENTS.md) automatically once the kit folder is open, so it already knows what this kit is,
where Anaconda is and how to run everything. Stuck at any point? Take a screenshot and paste it into the agent panel.

**Prefer to type the commands yourself?** [By hand 1: create the environment](docs/by-hand-1-create-environment.md) ·
[By hand 2: first model](docs/by-hand-2-first-model.md) · [By hand 3: your own data](docs/by-hand-3-your-own-data.md)

**Reference:** [Reading the results](docs/reading-results.md) · [Extras](docs/extras.md) ·
[Troubleshooting](docs/troubleshooting.md)

## What is in the kit

| File | What it is |
|---|---|
| `train_model.py` | Trains and tests Random Forest and XGBoost. Only the **SETTINGS** box at the top changes |
| `predict_new.py` | Uses a trained model to predict new rows |
| `environment.yml` | The tools Anaconda installs into the `ml` environment |
| `example_data/bayelsa_flood_points.csv` | Practice data: 6,000 places in Bayelsa State, Nigeria (3,000 flooded in 2022, 3,000 dry), six factors each |
| `AGENTS.md` | Instructions the Antigravity agent reads automatically |
| `docs/` | The pages of this guide |

## What the training does

1. Reads a CSV or Excel table: one row per sample, one column per factor, one column with the answer.
2. Treats it as **classification** (the answer is a class, e.g. flood or dry) or **regression** (a measured number).
3. Holds back 30% of the rows for testing; the models never see them while learning.
4. Trains Random Forest (500 trees) and XGBoost (400 trees) on the other 70%.
5. Saves the scores, charts and trained models in a new folder `results\run_<date_time>\`. Nothing is overwritten.

On the practice data: AUC 0.855 (Random Forest) and 0.859 (XGBoost). Getting these numbers means the setup works.

---
Prepared by Benjamin Obadimu, Department of Surveying and Geoinformatics, University of Ilorin, November 2026.
