# How to install Python and run the scripts

This guide is for readers who have never used Python. You will copy and paste a few commands, and you do not need to write any code. Allow about 20 minutes.

**You may not need Python at all.** The prompts work in any AI assistant, and the practice data in the [data](data) folder opens in Excel. Install Python only if you want to run the scripts or the code an assistant writes for you.

**On a work computer,** ask your IT team first. Many companies block new software. If yours does, see [Use Python in your browser](#use-python-in-your-browser) below.

Go to your computer: [Windows](#windows) or [Mac](#mac).

## Windows

### Step 1. Install Python

1. Open https://www.python.org/downloads/ in your browser.
2. Click **Download Python install manager**.
3. Open the downloaded file and click **Install**.

You can also get the same install manager from the [Microsoft Store](https://apps.microsoft.com/detail/9NQ7512CXL7T).

### Step 2. Check that it works

1. Click **Start**, type `cmd` and open **Command Prompt**. A window with a text prompt appears. This is where you paste commands.
2. Type this and press Enter:

   ```text
   python --version
   ```

The first time, Windows may take a minute to download Python. You should then see `Python 3.` followed by more numbers. Any version from 3.9 up is fine.

### Step 3. Download this repository

1. Go to https://github.com/rkprajapat/money-talks-prompts
2. Click the green **Code** button, then **Download ZIP**.
3. In your Downloads folder, right-click the ZIP file, choose **Extract All** and click **Extract**.
4. Open the extracted folder until you can see `README.md` and the `scripts` folder.

### Step 4. Open Command Prompt in that folder

In the folder from Step 3, click the address bar at the top of the window, type `cmd` and press Enter. A new Command Prompt opens, already in the right folder.

### Step 5. Install the packages the scripts need

Packages are free add-ons for Python. You do this once. Paste this and press Enter:

```text
python -m pip install -r requirements.txt
```

Wait until the prompt comes back. This can take a few minutes.

### Step 6. Run your first script

```text
python scripts/chapter-3/find_duplicate_invoices.py
```

You should see a line that starts with `63 likely duplicate pairs`, followed by a table. Python is working.

## Mac

### Step 1. Install Python

1. Open https://www.python.org/downloads/ in your browser.
2. Click the **Download Python** button.
3. Open the downloaded file and follow the screens: **Continue**, **Agree**, **Install**. You need an administrator password for the Mac.
4. When it finishes, open **Applications**, then the **Python** folder, and double-click **Install Certificates.command**. Close the window that opens once it says `update complete`.

### Step 2. Check that it works

1. Press Command and Space together, type `Terminal` and press Enter. A window with a text prompt appears. This is where you paste commands.
2. Type this and press Enter:

   ```text
   python3 --version
   ```

You should see `Python 3.` followed by more numbers. Any version from 3.9 up is fine. On a Mac, always type `python3`, with the 3.

### Step 3. Download this repository

1. Go to https://github.com/rkprajapat/money-talks-prompts
2. Click the green **Code** button, then **Download ZIP**.
3. In your Downloads folder, double-click the ZIP file if it has not already opened into a folder named `money-talks-prompts-main`.

### Step 4. Go to that folder in Terminal

1. In Terminal, type `cd` and then a space. Do not press Enter yet.
2. Drag the `money-talks-prompts-main` folder from Finder into the Terminal window. Its location appears after `cd`.
3. Press Enter.

If your Mac asks whether Terminal may access your Downloads folder, click **Allow** or **OK**.

### Step 5. Install the packages the scripts need

Packages are free add-ons for Python. You do this once. Paste this and press Enter:

```text
python3 -m pip install -r requirements.txt
```

Wait until the prompt comes back. This can take a few minutes.

### Step 6. Run your first script

```text
python3 scripts/chapter-3/find_duplicate_invoices.py
```

You should see a line that starts with `63 likely duplicate pairs`, followed by a table. Python is working.

## What next

The [README](README.md#scripts) lists every script and what it does. Its commands use `python3`. On Windows, type `python` instead.

Each time you come back, repeat only Step 4 and then run the script you want.

## Use Python in your browser

Google Colab runs Python on a web page, with nothing to install. You need a Google account.

1. Open https://colab.research.google.com and create a new notebook.
2. Paste this into the first box and click the play button beside it:

   ```text
   !git clone https://github.com/rkprajapat/money-talks-prompts.git
   %cd money-talks-prompts
   !python scripts/chapter-3/find_duplicate_invoices.py
   ```

To run another script, add a new box, type `!python` and then the script's location. Use only the fictional data in this repository. Do not upload company data.

## If something goes wrong

| What you see | What to do |
|---|---|
| Windows: `python` is not recognized, or the Microsoft Store opens | Click **Start**, type **Manage app execution aliases** and open it. Turn on the entries marked **Python (default)**. Then open a new Command Prompt. |
| Mac: `command not found: python` | Type `python3`, not `python`. |
| Mac: a message asks you to install "command line developer tools" | Click **Cancel**, finish Step 1, then open a new Terminal window. |
| `No such file or directory` or `can't open file` | You are in the wrong folder. Repeat Step 4. |
| `No module named pandas` (or `numpy`, `sklearn`) | Repeat Step 5. |
| `No data found` | Run `scripts/chapter-1/generate_dataset.py` first, or download the ZIP again. |
| An error while installing packages | Check your internet connection. On a work computer, ask IT whether it blocks Python packages. |

Still stuck? Copy the full message into your AI assistant and ask what it means, after removing anything private such as your name in a folder path. You can also [open an issue](https://github.com/rkprajapat/money-talks-prompts/issues).
