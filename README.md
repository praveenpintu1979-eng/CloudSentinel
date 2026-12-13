# CloudSentinel Mini

A Python-based defensive configuration scanner for common security misconfigurations, with an optional local web dashboard.

## Version 0.4

Version 0.4 improves configuration handling by using a dedicated loader module. It provides specific errors for missing files, malformed JSON, invalid JSON structure, and file-reading problems.

The scanner expects six Boolean configuration keys:

- `debug`
- `https_enabled`
- `password_auth`
- `public_access`
- `encryption_enabled`
- `firewall_enabled`

Missing keys and non-Boolean values stop the scan before detection begins. Password authentication is required as a configuration field, but it is not automatically treated as a vulnerability. Its security depends on the authentication design and additional controls.

## Checks

- Debug mode enabled
- HTTPS disabled
- Public access enabled
- Encryption disabled
- Firewall disabled

These are basic rule-based checks, not a complete cloud security assessment.

## Configuration

The scanner looks for `config.json` in the project directory.

To use the supplied example, copy `sample_config.json` to `config.json`. If `config.json` is absent, the command-line scanner uses its built-in demonstration configuration.

```bash
cp sample_config.json config.json
```

Every configuration value must be a JSON Boolean: `true` or `false`.

## Run the command-line scanner

```bash
python main.py
```

The scan report is written to `report.json` in the project directory.

## Run the local web dashboard

Install the dashboard dependency:

```bash
python -m pip install -r requirements.txt
```

Start the dashboard:

```bash
python dashboard.py
```

Then open this address in a browser on the same device:

```text
http://127.0.0.1:5000
```

The dashboard displays the latest report, severity totals, findings, recommendations, and the latest 10 scans started from the dashboard. Select **Run new scan** to run the existing scanner and refresh the results.

The dashboard binds to localhost only. It is a local development prototype and is not configured for public hosting or multi-user access.

## Tests

Run all scanner tests with:

```bash
python -m unittest discover -s tests -v
```

## Scope and safety

This version scans a local JSON configuration file. It does not connect to AWS, Azure, Google Cloud, or live infrastructure. Use it as a learning prototype and assess only configurations you are authorized to review.
