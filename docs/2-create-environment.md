# 2. Create the environment

An **environment** is a separate, named box of packages. This repo's environment is called `ml`. Because each project's packages live in their own box, one project cannot break another. You create the environment once.

1. **Download this repo.** On the repo's GitHub page, click **Code**, then **Download ZIP**. Extract the ZIP and rename the folder from `Anaconda-ML-Setup-main` to `Anaconda-ML-Setup`, so that it sits at:

   ```
   C:\Anaconda-ML-Setup
   ```

   A short path with no spaces avoids most problems. If you use Git, you can run `git clone https://github.com/Benjamin4u10/Anaconda-ML-Setup.git C:\Anaconda-ML-Setup` instead.

2. **Go into the folder** in Anaconda Prompt. (`cd` means *change directory*; `/d` lets it switch drives.)

   ```bat
   cd /d C:\Anaconda-ML-Setup
   ```

3. **Create the environment.** Conda reads `environment.yml` and downloads Python 3.11, numpy, pandas, scikit-learn, XGBoost, matplotlib and Jupyter. It shows *Solving environment* and then download bars, which takes 5–20 minutes. If it asks `Proceed ([y]/n)?`, type `y`.

   ```bat
   conda env create -f environment.yml
   ```

4. **Activate it.** The start of the line changes from `(base)` to `(ml)`. Do this every time you open Anaconda Prompt.

   ```bat
   conda activate ml
   ```

5. **Check the packages.** If it prints `ready`, the setup is complete.

   ```bat
   python -c "import sklearn, xgboost; print('ready')"
   ```

> [!TIP]
> If the download fails or hangs on the office network, switch to a phone hotspot. Then remove the half-built environment with `conda env remove -n ml` and repeat step 3.

**Next:** [3. Train the first model](3-first-model.md)
