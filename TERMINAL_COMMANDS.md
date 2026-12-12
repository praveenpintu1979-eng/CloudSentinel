# CloudSentinel Mini: Terminal Commands

This guide explains how to operate the CloudSentinel Mini v0.3 project from a terminal.

## 1. Open the project folder

### Android (Pydroid 3)

If you extracted the GitHub ZIP into the Android Downloads folder, run:

```bash
cd /storage/emulated/0/Download/CloudSentinel_v0.3/CloudSentinel
```

If your extracted folder has a different name, adjust the path to match it.

### Confirm that you are in the project root

```bash
pwd
ls
```

The project root should contain:

- `main.py`
- `README.md`
- `scanner/`
- `tests/`

If you only see a folder named `CloudSentinel`, enter it with:

```bash
cd CloudSentinel
```

Run `ls` again to confirm.

## 2. Run the unit tests

From the project root:

```bash
python -m unittest discover -s tests -v
```

A successful run should end with output similar to:

```text
Ran 6 tests
OK
```

The exact runtime may differ. If a test fails, read the failure details before changing code.

## 3. Run the scanner

From the project root:

```bash
python main.py
```

The program validates its built-in sample configuration, runs the configured checks, prints findings and writes a report to:

```text
report.json
```

## 4. Validate the JSON report

After running the scanner:

```bash
python -m json.tool report.json
```

If the JSON is valid, Python prints a formatted version. If it is invalid, Python reports a parsing error.

To display the report without formatting:

```bash
cat report.json
```

## 5. Useful navigation commands

| Command | Purpose |
| --- | --- |
| `pwd` | Show the current folder |
| `ls` | List files and folders |
| `cd folder_name` | Enter a folder |
| `cd ..` | Move up one folder |
| `cat filename` | Print a text file |
| `clear` | Clear the terminal screen, if supported |

## 6. Optional Git commands

These commands are for a computer or Android environment where Git is installed and configured. They are not required to run the scanner.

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

Push your commit to the GitHub remote only after checking the branch and remote configuration:

```bash
git branch --show-current
git remote -v
git push
```

If Git is not installed or configured, use GitHub's website to edit or upload files instead. Never paste a GitHub password or access token into a public repository or shared chat.

## 7. Common problems

### `python: command not found`

Your environment may use a different Python command. Check:

```bash
python --version
python3 --version
```

Use the command that works consistently in your environment.

### `No such file or directory: main.py`

You are probably not in the project root. Run:

```bash
pwd
ls
```

Then navigate to the folder containing `main.py`.

### `ModuleNotFoundError: No module named 'scanner'`

Run the program from the project root, not from inside the `scanner/` or `tests/` folder.

### Tests cannot be discovered

Confirm that the `tests/` folder exists and run the test command from the project root:

```bash
python -m unittest discover -s tests -v
```

## 8. Scope of v0.3

CloudSentinel Mini v0.3 is an early-stage, rule-based learning prototype. It checks a sample configuration defined in `main.py`. The `sample_config.json` file is an example and is not loaded by this version.

This version does not connect to AWS, Azure, Google Cloud, or live cloud accounts. Its findings are not a substitute for a professional security assessment.

## Recommended verification sequence

Run these commands in order whenever you want to check the project:

```bash
python -m unittest discover -s tests -v
python main.py
python -m json.tool report.json
```
