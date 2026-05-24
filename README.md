# 🛡️ Tripwire Script — File Integrity Monitor

A command-line Python tool that watches a directory for changes by comparing file hashes against a saved snapshot. Detects modified, removed, and added files.

---

## 📋 Table of Contents

- [What It Does](#what-it-does)
- [Requirements](#requirements)
- [Project Structure](#project-structure)
- [Setup on Linux (Ubuntu/Debian)](#setup-on-linux-ubuntudebian)
- [Setup on Windows](#setup-on-windows)
- [Setup in VS Code (Any OS)](#setup-in-vs-code-any-os)
- [How to Run](#how-to-run)
- [Example Output](#example-output)
- [Error Handling](#error-handling)

---

## What It Does

```
python3 tripwire.py tripwireDir tripwireRecord c   → creates a snapshot
python3 tripwire.py tripwireDir/tripwireRecord     → checks what changed
```

Two modes:
- **Create mode** — scans a directory, hashes every file, saves results to a record file
- **Evaluate mode** — re-scans the same directory, compares against the saved record, reports what's `Modified`, `Removed`, or `Added`

---

## Requirements

| Requirement | Version |
|-------------|---------|
| Python      | 3.6 or higher |
| No external libraries needed | uses only `os`, `sys`, `hashlib` (all built-in) |

---

## Project Structure

```
tripwire_project/
├── tripwire.py          ← the main script
└── tripwireDir/         ← the directory you want to monitor
    ├── file1.txt
    ├── file2.txt
    └── tripwireRecord   ← auto-created when you run create mode
```

---

## Setup on Linux (Ubuntu/Debian)

### Step 1 — Check Python is installed

```bash
python3 --version
```

You should see something like `Python 3.10.x`. If not, install it:

```bash
sudo apt update
sudo apt install python3 -y
```

### Step 2 — Create the project folder

```bash
mkdir ~/tripwire_project
cd ~/tripwire_project
```

### Step 3 — Download or create the script

If you have the file already, copy it here. Or create it fresh:

```bash
nano tripwire.py
```

Paste the script content, then save with `Ctrl+O` → `Enter`, exit with `Ctrl+X`.

### Step 4 — Create a test directory with files

```bash
mkdir tripwireDir
echo "Your Name - file one" > tripwireDir/file1.txt
echo "Your Name - file two" > tripwireDir/file2.txt
```

### Step 5 — Make the script executable (optional)

```bash
chmod +x tripwire.py
```

You're ready to run. Jump to [How to Run](#how-to-run).

---

## Setup on Windows

### Option A — Using Python directly (Command Prompt / PowerShell)

#### Step 1 — Install Python

1. Go to [https://www.python.org/downloads/](https://www.python.org/downloads/)
2. Download the latest Python 3.x installer
3. Run the installer — **make sure to check "Add Python to PATH"** before clicking Install

#### Step 2 — Verify installation

Open **Command Prompt** (`Win + R` → type `cmd` → Enter):

```cmd
python --version
```

Should show `Python 3.x.x`. If it says `python is not recognized`, restart your computer and try again.

#### Step 3 — Create the project folder

```cmd
mkdir C:\tripwire_project
cd C:\tripwire_project
```

#### Step 4 — Save the script

Save `tripwire.py` into `C:\tripwire_project\` using Notepad, VS Code, or any editor.

#### Step 5 — Create a test directory

```cmd
mkdir tripwireDir
echo Your Name - file one > tripwireDir\file1.txt
echo Your Name - file two > tripwireDir\file2.txt
```

> **Note:** On Windows use backslash `\` for paths instead of forward slash `/`

You're ready to run. Jump to [How to Run](#how-to-run) and use `python` instead of `python3`.

---

### Option B — Using WSL (Windows Subsystem for Linux)

If you prefer a Linux-like environment on Windows:

#### Step 1 — Enable WSL

Open **PowerShell as Administrator** and run:

```powershell
wsl --install
```

Restart your computer when prompted.

#### Step 2 — Open WSL terminal

Press `Win`, search for **Ubuntu**, open it. Then follow the [Linux setup steps](#setup-on-linux-ubuntudebian) exactly.

---

## Setup in VS Code (Any OS)

### Step 1 — Install VS Code

Download from [https://code.visualstudio.com/](https://code.visualstudio.com/) and install it.

### Step 2 — Install the Python extension

1. Open VS Code
2. Press `Ctrl+Shift+X` to open Extensions
3. Search for **Python** (by Microsoft)
4. Click **Install**

### Step 3 — Open your project folder

```
File → Open Folder → select your tripwire_project folder
```

Or from the terminal:

```bash
# Linux / macOS
code ~/tripwire_project

# Windows
code C:\tripwire_project
```

### Step 4 — Open the built-in terminal

Press `` Ctrl+` `` (backtick) to open the terminal inside VS Code.

On **Windows** you may want to set the default terminal to **Command Prompt** or **PowerShell**:
- Click the `+` dropdown arrow in the terminal panel
- Select **Command Prompt** or **PowerShell**

On **Linux/macOS** it opens bash by default — that's fine.

### Step 5 — Select Python interpreter

Press `Ctrl+Shift+P` → type `Python: Select Interpreter` → choose your Python 3.x install.

### Step 6 — Create and open tripwire.py

Create a new file in VS Code (`Ctrl+N`), paste the script, save as `tripwire.py` inside your project folder.

### Step 7 — Create test files from the VS Code terminal

**Linux/macOS:**
```bash
mkdir tripwireDir
echo "Your Name - file one" > tripwireDir/file1.txt
echo "Your Name - file two" > tripwireDir/file2.txt
```

**Windows:**
```cmd
mkdir tripwireDir
echo Your Name - file one > tripwireDir\file1.txt
echo Your Name - file two > tripwireDir\file2.txt
```

---

## How to Run

### Create a snapshot record

**Linux / macOS / WSL / VS Code (Linux terminal):**
```bash
python3 tripwire.py tripwireDir tripwireRecord c
```

**Windows CMD / PowerShell / VS Code (Windows terminal):**
```cmd
python tripwire.py tripwireDir tripwireRecord c
```

Expected output:
```
Record saved to: /home/yourname/tripwire_project/tripwireDir/tripwireRecord
Captured 2 file(s).
```

---

### Check the record file contents

**Linux:**
```bash
cat tripwireDir/tripwireRecord
```

**Windows:**
```cmd
type tripwireDir\tripwireRecord
```

Output will look like:
```
/home/yourname/tripwire_project/tripwireDir
file1.txt  f5ba3a0d9270b142bb639b66f312bb8c
file2.txt  d153eafe7735c7c51a538c40f129517e
```

---

### Make some test changes

**Linux:**
```bash
echo "Changed content" >> tripwireDir/file1.txt    # modify
rm tripwireDir/file2.txt                            # delete
echo "Brand new file" > tripwireDir/file3.txt       # add
```

**Windows:**
```cmd
echo Changed content >> tripwireDir\file1.txt
del tripwireDir\file2.txt
echo Brand new file > tripwireDir\file3.txt
```

---

### Evaluate against the record

**Linux / macOS / WSL:**
```bash
python3 tripwire.py tripwireDir/tripwireRecord
```

**Windows:**
```cmd
python tripwire.py tripwireDir\tripwireRecord
```

---

## Example Output

```
/home/yourname/tripwire_project/tripwireDir

Modified:
  file1.txt

Removed:
  file2.txt

Added:
  file3.txt
```

If nothing has changed since the record was created:

```
/home/yourname/tripwire_project/tripwireDir

Modified:
  (none)

Removed:
  (none)

Added:
  (none)
```

---

## Error Handling

| Situation | What the script does |
|-----------|----------------------|
| Wrong number of arguments | Prints usage instructions and exits |
| Directory doesn't exist | Prints a clear error message and exits |
| Record file not found | Prints a clear error message and exits |
| File can't be read | Prints which file failed and exits |
| Malformed line in record | Prints a warning and skips that line |

### Common issues

**`python3: command not found` on Windows**
→ Use `python` instead of `python3`, or check that Python was added to PATH during install.

**`Permission denied` on Linux**
→ Run `chmod +x tripwire.py` or use `python3 tripwire.py` explicitly.

**Paths with spaces on Windows**
→ Wrap the path in quotes: `python tripwire.py "My Folder\tripwireRecord"`

**Script flags the record file itself as Added**
→ This shouldn't happen — the script filters it out by filename. If it does, make sure you're passing the record filename exactly as you created it.

---

## Quick Reference

```
# Linux / macOS
python3 tripwire.py <directory> <recordFile> c    # create
python3 tripwire.py <recordFile>                  # evaluate

# Windows
python tripwire.py <directory> <recordFile> c     # create
python tripwire.py <recordFile>                   # evaluate
```

---

*Built for SAIT — File Integrity Monitoring Assignment*
