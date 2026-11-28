# By hand 3. Use your own data

## 1. Prepare the table

Lay the data out as one table, in Excel or any other program:

- **One row per sample**: a site, a pixel, a household, and so on.
- **One column per factor**, with a short name in the first row. Use `_` instead of spaces in names.
- **One target column**: the answer the model must learn. It can be a class (`0`/`1`, `low`/`medium`/`high`) or a measured number.
- **Numbers only in factor columns.** Leave a cell empty instead of writing `n/a`. Rows with empty cells are skipped.
- **ID, name and coordinate columns** may stay in the table; list them in `IGNORE_COLUMNS` so the model doesn't use them.

Save the table as **CSV** (in Excel: *File > Save As > CSV (Comma delimited)*) or keep it as `.xlsx`; both work. Put the file in `example_data\`, or anywhere else and give its full path in the next step.

## 2. Change the settings

Open `train_model.py` in Notepad: right-click it, then choose *Open with > Notepad*. Change only the **SETTINGS** box near the top, keep the quotation marks, and save:

```python
DATA_FILE = r"example_data\my_data.csv"     # your file (.csv, .xlsx or .xls)
TARGET_COLUMN = "my_answer_column"          # the column holding the answer
IGNORE_COLUMNS = ["site_id", "x", "y"]      # columns that are not factors
FEATURE_COLUMNS = None                      # None = all other columns, or e.g. ["ndvi", "slope", "rainfall"]
TASK = "auto"                               # or "classification" / "regression"
```

Column names must match the table exactly, including capital letters.

## 3. Train

Run the script from Anaconda Prompt, with `(ml)` active and the prompt in `C:\Projects\Anaconda-ML-Setup`:

```bat
python train_model.py
```

If something is wrong with the table, the script stops with a line starting `PROBLEM:` that says what to fix.

## 4. Predict new rows

Open `predict_new.py` in Notepad and set the two lines below. `MODEL_FILE` must name a real run folder inside `results\`; copy its name exactly. The new table must have the same factor columns as the training table.

```python
MODEL_FILE = r"results\run_20261117_101500\model_XGBoost.joblib"
NEW_DATA_FILE = r"example_data\new_sites.csv"
```

Then run:

```bat
python predict_new.py
```

It writes `new_sites_predictions.csv`, a copy of your table with new columns added. For classification, they hold the predicted class and the probability of each class; for regression, the predicted value.

> **Easier with Antigravity:** with the kit open in Antigravity IDE (Step 5), you can simply tell it the name of your file and
> which column is the answer. It will fill in the SETTINGS box and run the training for you.

**Back to:** [5. Train with Antigravity](5-train-with-antigravity.md)
