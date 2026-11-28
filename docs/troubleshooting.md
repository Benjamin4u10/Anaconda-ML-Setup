# Troubleshooting

| What you see | Cause | Fix |
|---|---|---|
| `'conda' is not recognized as an internal or external command` | You opened the ordinary Command Prompt or PowerShell. | Open **Anaconda Prompt** from the Start menu. |
| Line starts with `(base)`, and Python says `No module named 'sklearn'` or `'xgboost'` | The environment is not active. | Run `conda activate ml`. |
| *Solving environment* never finishes, or you get an HTTP, SSL or connection error | The internet connection is slow or blocks downloads. | Switch to a phone hotspot, run `conda env remove -n ml`, then run `conda env create -f environment.yml` again. |
| `CondaValueError: prefix already exists` | The `ml` environment already exists. | Just run `conda activate ml`, or remove the environment and create it again. |
| `can't open file ... train_model.py: No such file or directory` | Anaconda Prompt is in the wrong folder. | Run `cd /d C:\Projects\Anaconda-ML-Setup` first. |
| `PROBLEM: the file ... was not found` | `DATA_FILE` doesn't match the file's name or location. | Check the spelling and the extension (`.csv` or `.xlsx`). |
| `PROBLEM: there is no column called ...` | `TARGET_COLUMN` doesn't match a column name exactly. | Use one of the names the message lists. |
| `PROBLEM: these factor columns contain text` | A factor column holds words or symbols. | Clean the column, or add it to `IGNORE_COLUMNS`. |
| `PROBLEM: at least one class has fewer than 10 rows` | One class has too few samples to train and test. | Add more samples of that class, or merge it with a similar class. |
| The window closes or the script crashes with no message | The script ran outside the activated environment, for example because you double-clicked the `.py` file. | Run it from Anaconda Prompt after `conda activate ml`. |
| `MemoryError`, or the computer freezes | The table is too large for the computer's memory. | Train on a random sample of the rows first. |
| `No module named 'openpyxl'` when reading Excel | The Excel reader is missing. | Run `conda install -c conda-forge openpyxl`, or save the table as CSV. |
| Cloning failed (`git` is not recognized) | Git is not installed. | Ask the agent to install Git (`winget install --id Git.Git -e`), or download the kit as a ZIP from the GitHub page (**Code → Download ZIP**), unzip it into `C:\Projects` and rename the folder to `Anaconda-ML-Setup`. |

## Antigravity IDE

| What you see | Fix |
|---|---|
| The agent says it cannot find `conda` | Anaconda is not installed yet (Step 2), or it was installed for "All Users". After installing, ask: *"Find my Anaconda installation and use the ml environment."* |
| It still asks before every command | Check **Terminal command auto execution = Always Proceed** and **Strict mode = off** (Step 4a), then restart Antigravity IDE. Some versions need the restart before the setting works. |
| It does not seem to know about the kit | Make sure the open folder is `C:\Projects\Anaconda-ML-Setup` itself, not `C:\Projects`, and start a new conversation. |
| A pasted screenshot seems to be ignored | Attach the saved file instead (**Pictures → Screenshots**). |
| It stopped because of a usage limit | The free plan has a weekly limit; Google AI Pro's limits refresh every few hours. Continue by hand in Anaconda Prompt or wait. |

**Back to the [guide](../README.md)**
