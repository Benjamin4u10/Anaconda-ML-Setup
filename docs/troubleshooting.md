# Troubleshooting

| What you see | Cause | Fix |
|---|---|---|
| `'conda' is not recognized as an internal or external command` | You opened the ordinary Command Prompt or PowerShell. | Open **Anaconda Prompt** from the Start menu. |
| Line starts with `(base)`, and Python says `No module named 'sklearn'` or `'xgboost'` | The environment is not active. | Run `conda activate ml`. |
| *Solving environment* never finishes, or you get an HTTP, SSL or connection error | The internet connection is slow or blocks downloads. | Switch to a phone hotspot, run `conda env remove -n ml`, then run `conda env create -f environment.yml` again. |
| `CondaValueError: prefix already exists` | The `ml` environment already exists. | Just run `conda activate ml`, or remove the environment and create it again. |
| `can't open file ... train_model.py: No such file or directory` | Anaconda Prompt is in the wrong folder. | Run `cd /d C:\Anaconda-ML-Setup` first. |
| `PROBLEM: the file ... was not found` | `DATA_FILE` doesn't match the file's name or location. | Check the spelling and the extension (`.csv` or `.xlsx`). |
| `PROBLEM: there is no column called ...` | `TARGET_COLUMN` doesn't match a column name exactly. | Use one of the names the message lists. |
| `PROBLEM: these factor columns contain text` | A factor column holds words or symbols. | Clean the column, or add it to `IGNORE_COLUMNS`. |
| `PROBLEM: at least one class has fewer than 10 rows` | One class has too few samples to train and test. | Add more samples of that class, or merge it with a similar class. |
| The window closes or the script crashes with no message | The script ran outside the activated environment, for example because you double-clicked the `.py` file. | Run it from Anaconda Prompt after `conda activate ml`. |
| `MemoryError`, or the computer freezes | The table is too large for the computer's memory. | Train on a random sample of the rows first. |
| `No module named 'openpyxl'` when reading Excel | The Excel reader is missing. | Run `conda install -c conda-forge openpyxl`, or save the table as CSV. |
| The kit folder name ends in `-main`, or the files are one folder deeper | That is how GitHub ZIP files unpack. | Use the folder that directly contains `train_model.py`, renamed to `Anaconda-ML-Setup` (Step 0). |

## Antigravity

| What you see | Fix |
|---|---|
| Antigravity says it cannot find `conda` | Anaconda is not installed yet, or was installed for "All Users". Do Step 1 first, then ask Antigravity: *"Find my Anaconda installation and use the ml environment."* |
| A box asks you to approve a command | Read the command. Approve it if it matches what you asked for (installing packages, running `train_model.py`). If you are unsure, click to deny and ask: *"Explain what that command does."* |
| A pasted screenshot seems to be ignored | Save the screenshot as a file (it is in **Pictures → Screenshots** if you used the Snipping Tool), then attach the file to your message instead of pasting it. |
| It has stopped because of a usage limit | The free plan has a weekly limit; Google AI Pro has higher limits that refresh every few hours. Continue by hand from the step you are on, or wait for the limit to refresh. |
| It wants to change many files at once | Ask it to *"do one step at a time and explain each change first"*. |

**Back to the [guide](../README.md)**
