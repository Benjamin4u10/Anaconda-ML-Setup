# 6. Work faster with Antigravity

**Google Antigravity** is a desktop AI assistant that can read the files in a folder, write and run code, and explain
what it is doing. You describe what you want in plain English; it proposes the steps and **asks your permission** before
anything sensitive. This kit includes a file called `AGENTS.md`, which Antigravity reads automatically, so it already
knows what the kit is, how to run it and how to guide a beginner.

> **Plans (checked November 2026; Google changes these, so check the site):** there is a free plan with a weekly usage
> limit. **Google AI Pro** (about USD 20 a month) gives much higher limits that refresh every few hours. You sign in with
> an ordinary Google account.

## 6a. Install

1. Go to **<https://antigravity.google/download>**. With **Windows** selected, click **Download for x64**
   (choose **Download for ARM64** only if Step 1a showed an ARM-based processor).

   ![Antigravity download page](images/03-antigravity-download-page.jpg)

2. Open your **Downloads** folder and double-click the downloaded `.exe` file. Follow the setup wizard (click **Next**
   through the screens, then **Finish**). If Windows asks to allow changes, click **Yes**.

## 6b. Sign in

1. Open **Antigravity** from the Start menu.
2. Choose to sign in. Your web browser opens; sign in with your Google account and allow access, then return to Antigravity.
3. When it asks what best describes your work, choose **Data & Analytics**.
4. Read and accept the **Terms & Data Use** notice.

## 6c. Open the kit as a project

1. In the left sidebar, click the **New Project** icon (a folder with a plus sign).
2. Click **Add Folder**, select `C:\Anaconda-ML-Setup` (the kit from Step 0), and click **Create**.
3. If it asks you to choose a **Mode**, choose **Local mode** (it then works directly in your kit folder).

## 6d. Your first request

Click in the message box, paste this, and press **Enter**:

```text
Please read AGENTS.md and README.md. Then check my setup step by step: is Anaconda installed, does the ml
environment exist, and does train_model.py run on the example data? Explain each step simply before you do it.
```

Antigravity will check, fix what is missing (for example create the `ml` environment) and run the example. Each time it
wants to run a command outside its safe sandbox (for instance one that needs the internet), it shows the command and
asks you to approve it. **Read it, then approve it if it matches what you asked for.** Keep the permission setting on
**Default**, which is the safe setting.

> **No kit on the computer yet?** Create an empty folder `C:\Anaconda-ML-Setup`, open it as a project as above, and
> start with: *"Download the kit from https://github.com/Benjamin4u10/Anaconda-ML-Setup into this folder, then read
> AGENTS.md and set me up."* Anaconda itself (Step 1) is best installed by hand first.

## 6e. Requests you can copy

```text
Train the models on my file data\my_survey.csv. The answer column is "yield". Leave out the columns "site_id" and "date".
```

```text
Explain the results in plain words: which model did better, and which factors mattered most?
```

```text
My target is a measured number, not a class. Set the task to regression and train again.
```

```text
Use the trained XGBoost model to predict the rows in data\new_sites.csv and save the predictions.
```

```text
Make a chart of the factor importance with larger labels that I can put in a report.
```

## 6f. When you are stuck: show it a screenshot

1. Press **Windows key + Shift + S**, drag a box around the problem (an error, a window you do not understand).
2. Click in Antigravity's message box and press **Ctrl + V**, then add a line such as *"What does this mean and what do I do?"*
3. If the picture does not seem to be read, save it instead (the screenshot is also saved in **Pictures → Screenshots**)
   and attach the file to your message.

## 6g. Good habits

- **One step at a time.** If it proposes many changes at once, ask it to do one step and explain it first.
- **Keep your original data safe.** Keep a copy of your data files outside the kit folder.
- **Privacy.** An AI assistant sends parts of the files it works with to Google's servers to process them. For
  unpublished research data, decide whether you are comfortable with that. You can always describe your table
  (column names and what they mean) and let it write the code, without opening the data file itself.
- **Check what it tells you.** It is fast and usually right, but it can be wrong. Ask *"How did you check that?"* when a
  result matters.

**Next:** [7. Extras](7-extras.md)
