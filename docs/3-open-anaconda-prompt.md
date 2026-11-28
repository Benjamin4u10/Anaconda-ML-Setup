# 3. Open Anaconda Prompt

**Anaconda Prompt** is where Anaconda's commands run. Everything the models need (creating the environment, training,
predicting) is a command here. Antigravity runs the same commands for you, but this is the place to check and to run
them yourself.

1. Click **Start**, type `Anaconda Prompt`, and open it. The line starts with `(base)`.
2. Check that Anaconda works:

   ```bat
   conda --version
   ```

   A version number (for example `conda 26.7.3`) means it is ready.

> Use **Anaconda Prompt**, not the ordinary Command Prompt or PowerShell; those reply `'conda' is not recognized`.

The commands you will use most, once the kit is on your computer (Step 4):

| Command | What it does |
|---|---|
| `conda env create -f environment.yml` | Creates the `ml` environment with all the tools (once) |
| `conda activate ml` | Switches into it (each time you open Anaconda Prompt) |
| `cd /d C:\Projects\Anaconda-ML-Setup` | Goes into the kit folder |
| `python train_model.py` | Trains and tests Random Forest and XGBoost |
| `python predict_new.py` | Predicts new rows with a trained model |

Every command is explained in full in the [by-hand pages](by-hand-1-create-environment.md).

**Next:** [4. Set up Antigravity and clone the kit](4-set-up-antigravity.md)
