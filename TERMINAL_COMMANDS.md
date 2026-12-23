# CloudSentinel: Terminal Commands

This guide covers running CloudSentinel v0.4, checking its tests, and viewing its JSON report.

## 1. Open the project root

The project root is the folder containing `main.py`, `config.json`, `scanner/`, and `tests/`.

### Android (Pydroid terminal)

If you are using the v0.4 folder downloaded for this project, run:

```bash
cd "/storage/emulated/0/Download/CloudSentinel-feature-v0.4-config-engine/CloudSentinel-feature-v0.4-config-engine"
```

If your folder is stored elsewhere, change the path to its actual location.

### Windows PowerShell

```powershell
cd "$HOME\Downloads\CloudSentinel"
```

### macOS

```bash
cd "$HOME/Downloads/CloudSentinel"
```

## 2. Confirm the project root

On Android or macOS:

```bash
pwd
ls
```

On Windows PowerShell:

```powershell
Get-Location
Get-ChildItem
```

You should see `main.py`, `config.json`, `scanner`, and `tests`. If you do not, navigate to the correct folder before running the commands below.

## 3. Check Python

Android (Pydroid):

```bash
python --version
```

Windows:

```powershell
py --version
```

If `py` is unavailable, try `python --version`.

macOS:

```bash
python3 --version
```

Use the Python command that works in your environment for the remaining steps.

## 4. Run the unit tests

Run from the project root.

Android:

```bash
python -m unittest discover -s tests -v
```

Windows:

```powershell
py -m unittest discover -s tests -v
```

macOS:

```bash
python3 -m unittest discover -s tests -v
```

A successful run ends with `OK`. The test suite covers configuration loading, validation, and detection behavior. If a test fails, inspect the failure output before changing code.

## 5. Run CloudSentinel

Android:

```bash
python main.py
```

Windows:

```powershell
py main.py
```

macOS:

```bash
python3 main.py
```

Run the scanner from the project root. It reads the project's configuration and writes its generated report to `report.json`.

## 6. Validate and view the report

After running the scanner, validate the JSON report.

Android:

```bash
python -m json.tool report.json
```

To display it:

```bash
cat report.json
```

Windows:

```powershell
py -m json.tool report.json
Get-Content report.json
```

macOS:

```bash
python3 -m json.tool report.json
cat report.json
```

If the JSON is valid, the command prints a formatted version. If it is invalid, Python reports a parsing error.

## 7. Useful navigation commands

| Purpose | Command |
| --- | --- |
| Show current directory | `pwd` |
| List files | `ls` |
| Enter a directory | `cd folder_name` |
| Move up one directory | `cd ..` |
| Display a text file | `cat filename` |
| Clear terminal | `clear` |

In Windows PowerShell, use `Get-Location`, `Get-ChildItem`, `Get-Content filename`, and `Clear-Host` for the equivalent operations.

## 8. Common problems

### `python: command not found`

Check which Python command is available in your environment. Pydroid normally uses `python`; Windows may use `py` or `python`; macOS commonly uses `python3`.

### `No such file or directory: main.py`

You are not in the project root. Run `pwd` and `ls`, then navigate to the directory that contains `main.py`.

### `ModuleNotFoundError: No module named 'scanner'`

Run the command from the project root. Do not run `main.py` from inside the `scanner/` or `tests/` directory.

### Configuration loading or validation errors

Check that the configuration file exists, contains valid JSON, includes all six required keys, and uses JSON Boolean values (`true` or `false`) rather than quoted strings such as `"true"`.

The required keys are `debug`, `https_enabled`, `password_auth`, `public_access`, `encryption_enabled`, and `firewall_enabled`.

## 9. Optional Git commands

Git is not required to run CloudSentinel. These commands only work if Git is installed and configured.

Check the working tree:

```bash
git status
```

View recent commits:

```bash
git log --oneline -5
```

Never commit passwords, access tokens, private keys, or other secrets. Keep generated reports and local-only secrets out of public commits.

## Recommended verification sequence

Run these commands from the project root, using the Python command for your operating system:

```bash
python -m unittest discover -s tests -v
python main.py
python -m json.tool report.json
```

CloudSentinel v0.4 is an educational rule-based prototype. It does not connect to live cloud accounts. Only assess configurations and systems you own or are authorized to review.
