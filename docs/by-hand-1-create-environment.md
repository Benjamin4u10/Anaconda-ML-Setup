# By hand 1. Create the environment

An **environment** is a separate, named box of tools. This kit's box is called `ml`. Keeping each project in its own box
means one project can never break another. You create it once.

1. **Open Anaconda Prompt** (Start → type `Anaconda Prompt` → click it).

2. **Go into the kit folder.** Type this and press **Enter** (`cd` means *change directory*; `/d` lets it change drive):

   ```bat
   cd /d C:\Projects\Anaconda-ML-Setup
   ```

   The line now ends with `C:\Projects\Anaconda-ML-Setup>`.

3. **Create the environment.** Type this and press **Enter**:

   ```bat
   conda env create -f environment.yml
   ```

   What you will see:
   - `Channels:` and `Collecting package metadata` and `Solving environment` (this can take a few minutes; it is not frozen).
   - A list of packages, then download bars.
   - If it asks `Proceed ([y]/n)?`, type `y` and press **Enter**.
   - It finishes with a message ending in `conda activate ml`. The whole step takes 5–20 minutes and downloads about 300–500 MB.

4. **Switch into it.** Type this and press **Enter**:

   ```bat
   conda activate ml
   ```

   The start of the line changes from `(base)` to `(ml)`. You need to do this every time you open Anaconda Prompt.

5. **Check the tools.** Type this and press **Enter**:

   ```bat
   python -c "import sklearn, xgboost; print('ready')"
   ```

   If it prints `ready`, the setup is complete.

> **If the download fails or hangs** on an office network, switch to a phone hotspot. Then remove the half-made box with
> `conda env remove -n ml` and repeat step 3.

**Next:** [By hand 2. Train the first model](by-hand-2-first-model.md)
