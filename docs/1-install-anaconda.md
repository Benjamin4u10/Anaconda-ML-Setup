# 1. Install Anaconda

Anaconda installs Python and its science tools and keeps them organised. You do this once per computer.

## 1a. Check what kind of computer you have

Click **Start**, type `About your PC`, press **Enter**, and look at **System type**:

- **x64-based processor** (almost all Intel and AMD laptops): follow the steps below.
- **ARM-based processor** (some new Snapdragon laptops): the full Anaconda is not made for these. Download
  **Miniconda, Windows 64-bit (arm64)** from the same page instead; every other step of this guide works the same.

## 1b. Download the installer

1. Go to **<https://www.anaconda.com/download>**.
2. Under the green **Sign Up to Get Started** button, click the small link **Skip to download**. You do not need an account.

   ![Anaconda download page with the "Skip to download" link](images/01-anaconda-download-page.jpg)

3. On **Choose Your Download**, make sure **Windows** is selected, and under **Anaconda Distribution** click
   **Windows 64-bit (x86_64) graphical installer**.

   ![The Windows graphical installer link](images/02-anaconda-windows-installer-link.jpg)

4. A file of about 1 GB downloads, named like `Anaconda3-2026.07-1-Windows-x86_64.exe`. Wait for it to finish.

## 1c. Run the installer

Open your **Downloads** folder (Windows key + E, then **Downloads**) and double-click the installer.
If Windows asks *"Do you want to allow this app to make changes?"*, click **Yes**.

Then, screen by screen:

| Screen | What to do |
|---|---|
| Welcome | Click **Next** |
| License Agreement | Click **I Agree** |
| Select Installation Type | Choose **Just Me (recommended)**, click **Next** |
| Choose Install Location | Keep the suggested folder, click **Next** (see the note below) |
| Advanced Installation Options | **Leave the boxes as they are.** In particular, do **not** tick *Add Anaconda3 to my PATH environment variable*. Click **Install** |
| Installing | Wait 5–15 minutes. You can click **Show details** to watch |
| Installation Complete | Click **Next** |
| (information page) | Click **Next** |
| Completing setup | Untick any offer to open tutorials, then click **Finish** |

> **Note on the install folder:** if your Windows user name contains a space (for example `C:\Users\My Name\anaconda3`),
> change the folder to `C:\anaconda3`. Spaces in this path cause errors later.
>
> **If the installation fails:** pause your antivirus during the install and switch it back on afterwards
> (this is Anaconda's own advice).

## 1d. Check it works

1. Click **Start**, type `Anaconda Prompt`, and click **Anaconda Prompt** when it appears.
   A black window opens with a line that starts with `(base)`.
2. Type this and press **Enter**:

   ```bat
   conda --version
   ```

3. If it shows a version number such as `conda 26.7.3`, Anaconda is installed.

> **Always use Anaconda Prompt** for the commands in this guide. The ordinary Command Prompt and PowerShell do not know
> where Anaconda is and reply `'conda' is not recognized`.
>
> **Copying commands:** select a command on this page, press **Ctrl + C**, click in Anaconda Prompt and press
> **Ctrl + V**, then **Enter**.

**Next:** [2. Create the environment](2-create-environment.md)
