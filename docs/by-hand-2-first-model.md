# By hand 2. Train the first model

This run uses the example data: 6,000 places in Bayelsa State, half of them flooded in 2022 and half dry, each with six factors. It proves that the whole setup works.

With `(ml)` active and Anaconda Prompt in `C:\Projects\Anaconda-ML-Setup`, run:

```bat
python train_model.py
```

Within a minute it prints something like this:

```text
Read 6,000 rows and 9 columns from example_data\bayelsa_flood_points.csv
Factors used (6): height_above_river, slope, twi, soil_clay, dist_river, drainage_density
Task: classification
Rows per class: 1 = 3,000, 0 = 3,000
Training rows: 4,200   Test rows (held back): 1,800

Training RandomForest...
  accuracy 0.783   AUC 0.855

Training XGBoost...
  accuracy 0.791   AUC 0.859

Done. All results are in:
  C:\Projects\Anaconda-ML-Setup\results\run_20261117_101500
```

Open that `results\run_...` folder in File Explorer. Every run makes a new folder, so earlier results are never overwritten.

## What happened

1. **The script read the table.** Each row is one place, and each column is one factor. The `flood` column is the answer the model must learn (1 = flooded, 0 = dry). The `x` and `y` columns are coordinates, so they are left out.
2. **It chose the task.** The answer has two classes, so this is classification. If the answer were a measured number, such as flood depth, it would switch to regression on its own.
3. **It held back 30% of the rows** for testing, keeping the same share of each class in both parts.
4. **It trained two models:**
   - **Random Forest:** 500 decision trees, each built on a random sample of the rows and factors. The trees vote on the answer.
   - **XGBoost:** 400 small trees built one after another, each correcting the mistakes of the trees before it.
5. **It tested both models** on the held-back rows, which they had never seen, and saved the scores, the charts and the trained models.

**Next:** [By hand 3. Use your own data](by-hand-3-your-own-data.md) · [Reading the results](reading-results.md)
