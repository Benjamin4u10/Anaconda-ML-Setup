# Anaconda ML Setup

A complete, click-by-click guide for training **Random Forest** and **XGBoost** models on your own data with
Anaconda on a Windows computer. No coding or GitHub experience is needed.

**[Download the kit (ZIP)](https://github.com/Benjamin4u10/Anaconda-ML-Setup/archive/refs/heads/main.zip)** · then start at Step 0 below.

---

## Two ways to follow this guide

**By hand.** Go through Steps 0 to 5 in order. Every click and every command is written out.

**With an AI assistant (recommended once Anaconda is installed).** Install Anaconda (Step 1) and Google Antigravity (Step 6).
Then let Antigravity read this kit and walk you through the rest. It reads the file `AGENTS.md` in this kit automatically,
so it already knows what the kit is for. If you get stuck at any point, take a screenshot and show it to Antigravity.

## The steps

| Step | What you do | Time |
|---|---|---|
| [0. Download the kit](docs/0-download-the-kit.md) | Get this kit onto your computer as a normal folder | 5 min |
| [1. Install Anaconda](docs/1-install-anaconda.md) | Install Python and its science tools | 20 min |
| [2. Create the environment](docs/2-create-environment.md) | Install the machine-learning tools into a box called `ml` | 15 min |
| [3. Train the first model](docs/3-first-model.md) | Run the example and check that everything works | 5 min |
| [4. Read the results](docs/4-reading-results.md) | What accuracy, AUC and the charts mean | 10 min |
| [5. Use your own data](docs/5-your-own-data.md) | Prepare your table and train on it | 15 min |
| [6. Work faster with Antigravity](docs/6-antigravity.md) | Install Google's AI assistant and let it help | 15 min |
| [7. Extras](docs/7-extras.md) | Jupyter Notebook, maps, more environments | optional |
| [Troubleshooting](docs/troubleshooting.md) | Every error message and what to do | as needed |

An internet connection is needed for Steps 0, 1, 2 and 6 (about 1.5 GB in total).

## After the first time

Every time after the first, training a model is three lines in Anaconda Prompt:

```bat
conda activate ml
cd /d C:\Anaconda-ML-Setup
python train_model.py
```

## What is in the kit

| File | What it is |
|---|---|
| `train_model.py` | The training program. You only change the **SETTINGS** box at the top |
| `predict_new.py` | Uses a trained model to predict new rows (for example new sites) |
| `environment.yml` | The list of tools Anaconda installs in Step 2 |
| `example_data/bayelsa_flood_points.csv` | Practice data: 6,000 places in Bayelsa State, Nigeria (3,000 flooded in 2022, 3,000 dry) with six factors each |
| `AGENTS.md` | Instructions that an AI assistant (Antigravity) reads automatically |
| `docs/` | The step-by-step pages of this guide |

## What the training program does

1. Reads your table: one row per sample, one column per factor, and one column with the answer (the target).
2. Works out the task: **classification** if the answer is a class (for example flood or dry), **regression** if it is a measured number.
3. Holds back 30% of the rows for testing; the models never see them while learning.
4. Trains Random Forest (500 trees) and XGBoost (400 trees) on the other 70%.
5. Tests both on the held-back rows and saves the scores, charts and trained models in a new folder. Earlier results are never overwritten.

On the practice data the scores are AUC 0.855 (Random Forest) and 0.859 (XGBoost).

---
Prepared by Benjamin Obadimu, Department of Surveying and Geoinformatics, University of Ilorin, November 2026.
