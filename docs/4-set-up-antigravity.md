# 4. Set up Antigravity and clone the kit

## 4a. Let the agent work without stopping to ask

By default the agent asks before every command. To let it work on its own:

1. In Antigravity IDE, open **Settings** and go to the **Agent** settings.
2. Set **Terminal command auto execution** to **Always Proceed**.
3. If there is an **Artifact review** (review policy) setting, set it to **Always Proceed** as well.
4. Make sure **Strict mode** is **off** (strict mode forces every command back to "ask first").
5. Restart Antigravity IDE so the settings take effect.

> **What this means:** the agent now runs commands without asking. It is the fastest way to work. Google labels it
> "high autonomy, high risk", so keep your important data backed up, and use **Request Review** instead if you ever
> want to approve each command.

## 4b. Clone the kit

1. Create a folder `C:\Projects` (File Explorer → **This PC → Local Disk (C:)** → right-click → **New → Folder**).
2. In Antigravity IDE: **File → Open Folder…** → choose `C:\Projects`.
3. Open the agent panel and send:

   ```text
   Clone https://github.com/Benjamin4u10/Anaconda-ML-Setup.git into this folder. If Git is not installed,
   install it first (winget install --id Git.Git -e), or else download the repository as a ZIP and unzip it here.
   ```

4. When it has finished, open the kit itself: **File → Open Folder…** → `C:\Projects\Anaconda-ML-Setup`.

Opening the kit folder matters: the agent then reads the kit's `AGENTS.md` automatically and knows what the kit is,
where Anaconda is and how to guide you.

**Next:** [5. Train your model with Antigravity](5-train-with-antigravity.md)
