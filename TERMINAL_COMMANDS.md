# CloudSentinel Mini: Terminal Commands

This guide explains how to operate CloudSentinel Mini v0.3 from Android, Windows, and macOS terminals.

## 1. Open the project folder

First, download the repository ZIP from GitHub and extract it. The commands below assume the extracted folder is named `CloudSentinel_v0.3` and contains a nested `CloudSentinel` folder. If your folder names differ, adjust the path.

The project root is the folder containing `main.py`, `README.md`, `scanner/`, and `tests/`.

### Android (Pydroid 3)

Open Pydroid Terminal and run:

```bash
cd /storage/emulated/0/Download/CloudSentinel_v0.3/CloudSentinel
```

### Windows (PowerShell)

Open PowerShell and run:

```powershell
cd "$HOME\Downloads\CloudSentinel_v0.3\CloudSentinel"
```

If you use Command Prompt (cmd.exe), run:

```bat
cd /d "%USERPROFILE%\Downloads\CloudSentinel_v0.3\CloudSentinel"
```

### macOS (Terminal)

Open Terminal and run:

```bash
cd "$HOME/Downloads/CloudSentinel_v0.3/CloudSentinel"
```

If you extracted the ZIP somewhere else, use that folder's actual path. On macOS, you can drag the extracted project folder into the Terminal window to insert its path.

## 2. Confirm that you are in the project root

### Android and macOS

```bash
pwd
ls
```

### Windows PowerShell

```powershell
Get-Location
Get-ChildItem
```

### Windows Command Prompt

```bat
cd
dir
```

You should see `main.py`, `README.md`, `scanner`, and `tests`. If you only see a folder named `CloudSentinel`, enter it with:

```text
cd CloudSentinel
```

Run the directory-listing command again to confirm.

## 3. Check that Python is installed

### Android (Pydroid 3)

Python is provided by the Pydroid environment. Use `python` in its terminal.

### Windows

In PowerShell or Command Prompt, try:

```powershell
py --version
```

If the Python launcher is unavailable, try:

```powershell
python --version
```

Use `py` or `python` below, depending on which command works on your computer.

### macOS

Try:

```bash
python3 --version
```

Use `python3` for the commands below.

## 4. Run the unit tests

Run the test command from the project root.

### Android (Pydroid 3)

```bash
python -m unittest discover -s tests -v
```

### Windows (PowerShell or Command Prompt)

If `py` works:

```powershell
py -m unittest discover -s tests -v
```

Otherwise:

```powershell
python -m unittest discover -s tests -v
```

### macOS (Terminal)

```bash
python3 -m unittest discover -s tests -v
```

A successful run for the current v0.3 test suite should end with output similar to:

```text
Ran 6 tests
OK
```

The exact runtime may differ. If a test fails, read the failure details before changing code.

## 5. Run the scanner

Run this from the project root.

### Android (Pydroid 3)

```bash
python main.py
```

### Windows

Use the Python command that worked on your computer:

```powershell
py main.py
```

Or:

```powershell
python main.py
```

### macOS

```bash
python3 main.py
```

The program validates its built-in sample configuration, runs the configured checks, prints findings, and writes a report to `report.json` in the project root.

## 6. Validate and view the JSON report

Run this after the scanner has completed.

### Android (Pydroid 3)

Validate:

```bash
python -m json.tool report.json
```

View the file:

```bash
cat report.json
```

### Windows (PowerShell)

Validate:

```powershell
py -m json.tool report.json
```

View the file:

```powershell
Get-Content report.json
```

If you use `python` instead of `py`, replace `py` with `python`.

### Windows (Command Prompt)

Validate:

```bat
py -m json.tool report.json
```

View the file:

```bat
type report.json
```

### macOS (Terminal)

Validate:

```bash
python3 -m json.tool report.json
```

View the file:

```bash
cat report.json
```

If the JSON is valid, Python prints a formatted version. If it is invalid, Python reports a parsing error.

## 7. Useful navigation commands

| Purpose | Android / macOS / PowerShell | Windows Command Prompt |
| --- | --- | --- |
| Show current folder | `pwd` (PowerShell: `Get-Location`) | `cd` |
| List files | `ls` (PowerShell: `Get-ChildItem`) | `dir` |
| Enter a folder | `cd folder_name` | `cd folder_name` |
| Move up one folder | `cd ..` | `cd ..` |
| Display a text file | `cat filename` (PowerShell: `Get-Content filename`) | `type filename` |
| Clear the terminal | `clear` (PowerShell: `Clear-Host`) | `cls` |

## 8. Optional Git commands

These commands are for an environment where Git is installed and configured. Git is not required to run the scanner.

Check the working tree:

```bash
git status
```

See recent commits:

```bash
git log --oneline -5
```

After intentionally editing and testing files, stage and commit your changes:

```bash
git add main.py scanner/ tests/ README.md
git commit -m "Describe the change"
```

Check the current branch and remote before pushing:

```bash
git branch --show-current
git remote -v
git push
```

If Git is not installed or configured, use GitHub's website or install Git using its official documentation. Never put a GitHub password or access token in a source file or public repository.

## 9. Common problems

### `python: command not found` or Python is not recognized

Your environment may use a different Python command. Check the relevant command for your operating system:

- Android (Pydroid): `python --version`
- Windows: `py --version`, then `python --version`
- macOS: `python3 --version`

Use the command that works consistently in your environment.

### `No such file or directory: main.py` or file not found

You are probably not in the project root. Check your current folder and list its contents, then navigate to the folder containing `main.py`.

### `ModuleNotFoundError: No module named 'scanner'`

Run the program from the project root, not from inside the `scanner/` or `tests/` folder.

### Tests cannot be discovered

Confirm that the `tests/` folder exists and run the test command from the project root.

## 10. Scope of v0.3

CloudSentinel Mini v0.3 is an early-stage, rule-based learning prototype. It checks a sample configuration defined in `main.py`. The `sample_config.json` file is an example and is not loaded by this version.

This version does not connect to AWS, Azure, Google Cloud, or live cloud accounts. Its findings are not a substitute for a professional security assessment.

## Recommended verification sequence

Run these commands in order from the project root, using the Python command for your operating system:

### Android

```bash
python -m unittest discover -s tests -v
python main.py
python -m json.tool report.json
```

### Windows

```powershell
py -m unittest discover -s tests -v
py main.py
py -m json.tool report.json
```

If `py` is unavailable, use `python` instead.

### macOS

```bash
python3 -m unittest discover -s tests -v
python3 main.py
python3 -m json.tool report.json
```
