# Reading the results

Each run writes these files into `results\run_<date_time>\`:

| File | What it shows |
|---|---|
| `metrics.json` | All scores in one file (open it with Notepad) |
| `classification_report.txt` | Precision, recall and F1 score for each class (classification only) |
| `roc_curves.png` | ROC curve of each model |
| `importance_<model>.png` / `.csv` | How much each model relied on each factor |
| `predicted_vs_true_<model>.png` | Predicted against true values (regression only) |
| `model_<model>.joblib` | The trained model, saved for predicting new rows |

## The scores

- **Accuracy:** the share of test rows predicted correctly (0.79 means 79%).
- **AUC:** how well the model ranks positive cases above negative ones. 0.5 is no better than tossing a coin and 1.0 is perfect. As a rough guide, 0.7 is useful, 0.8 good and 0.9 excellent.
- **Confusion matrix** (in `metrics.json`): rows are the true classes and columns the predicted classes. The diagonal holds the correct predictions; every other cell is a mistake.
- **Precision:** of the rows the model called "flood", the share that really flooded.
- **Recall:** of the rows that really flooded, the share the model found.
- **Regression scores:** R² is the share of the variation the model explains (1 is perfect, 0 is no skill). RMSE and MAE give the typical size of the error, in the units of the target.

## Charts from the example run

<img src="images/roc_curves.png" width="380" alt="ROC curves"> <img src="images/importance_XGBoost.png" width="420" alt="Factor importance">

**ROC curve:** the further a curve bows towards the top-left corner, the better the model. The dashed diagonal is a coin toss.

**Factor importance** shows which factors the model leaned on most. It measures reliance, not cause. Factors that are correlated share importance between them.

**Back to:** [5. Train with Antigravity](5-train-with-antigravity.md)
