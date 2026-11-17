# 1. Install Anaconda

Anaconda installs Python and its scientific packages and keeps them organised. You do this once per computer.

1. **Download.** Go to <https://www.anaconda.com/download> and get the **Windows 64-bit** installer (about 1 GB). If the page asks for an email address, use the link to skip registration.
2. **Run the installer.** Double-click the file, then click **Next** and **I Agree**.
3. **Install for: Just Me (recommended).** This needs no administrator password.
4. **Install location.** Keep the suggested folder (`C:\Users\<name>\anaconda3`) unless the user name contains a space. If it does (for example `C:\Users\My Name`), change the folder to `C:\anaconda3`, because spaces in the path cause errors later.
5. **Options.** Leave them as they are, and do **not** tick *Add Anaconda to my PATH*. Click **Install** and wait 5–15 minutes, then click **Finish**.
6. **Check it works.** Open the Start menu, type **Anaconda Prompt**, and open it. A black window appears whose line starts with `(base)`. Run:

   ```bat
   conda --version
   ```

   If it prints a version number (for example `conda 26.7.3`), Anaconda is installed.

> [!IMPORTANT]
> Type every command in **Anaconda Prompt**. The ordinary Command Prompt and PowerShell don't know where Anaconda is, and they reply `'conda' is not recognized`.

**Next:** [2. Create the environment](2-create-environment.md)
