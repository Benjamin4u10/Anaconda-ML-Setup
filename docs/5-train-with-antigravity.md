# 5. Train your model with Antigravity

With the kit folder open in Antigravity IDE, everything is a request in the agent panel. Copy any of these.

## First: set up and test

```text
Read AGENTS.md. Using my Anaconda installation, create the ml environment from environment.yml,
run train_model.py on the example data, and tell me if the scores match what AGENTS.md expects.
```

If it reports AUC about 0.855 (Random Forest) and 0.859 (XGBoost), the whole setup works.

## Your own data

Copy your data file into the kit's `example_data` folder (or tell the agent where it is), then:

```text
Train the models on example_data\my_data.csv. The answer column is "yield".
Leave out the columns "site_id" and "date". Explain the results in plain words.
```

More requests:

```text
My target is a measured number, not a class. Train it as regression.
```

```text
Which factors mattered most? Make a clear factor-importance chart I can put in a report.
```

```text
Use the trained XGBoost model to predict the rows in example_data\new_sites.csv and save the predictions.
```

```text
My data has coordinates. Also test the models with whole areas held back (spatial block cross-validation).
```

## When something looks wrong: show it

Press **Windows key + Shift + S**, select the error or window, click in the agent panel, press **Ctrl + V** and ask
*"What does this mean and what do I do?"* If a pasted picture is ignored, attach the saved screenshot file
(**Pictures → Screenshots**) instead.

## Reading the results

Each run makes a new folder `results\run_<date_time>\` with the scores, charts and trained models. What each file and
score means: [Reading the results](reading-results.md).

## Good to know

- **Data privacy:** the agent sends the contents of files it opens to Google to process them. For unpublished research
  data, you can describe the table (column names and meanings) instead of letting it open the file.
- **Check important answers:** ask *"How did you check that?"* when a result matters.
- **By hand:** every step the agent does can also be done in Anaconda Prompt; see the
  [by-hand pages](by-hand-1-create-environment.md).

**More:** [Extras](extras.md) · [Troubleshooting](troubleshooting.md)
