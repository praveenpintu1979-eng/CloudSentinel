# CloudSentinel Mini

A Python-based defensive configuration scanner for common security misconfigurations.

## Version 0.4

Version 0.4 improves configuration handling by using a dedicated loader module. It provides specific errors for missing files, malformed JSON, invalid JSON structure, and file-reading problems.

The scanner expects six Boolean configuration keys:

- `debug`
- `https_enabled`
- `password_auth`
- `public_access`
- `encryption_enabled`
- `firewall_enabled`

Missing keys and non-Boolean values stop the scan before detection begins.

## Checks

- Debug mode enabled
- HTTPS disabled
- Password authentication enabled
- Public access enabled
- Encryption disabled
- Firewall disabled

These are basic rule-based checks, not a complete cloud security assessment. Password authentication is not automatically insecure; its risk depends on the authentication design and controls.

## Configuration

The scanner looks for `config.json` in the project directory.

To use the supplied example, copy `sample_config.json` to `config.json`. If `config.json` is absent, the scanner uses its built-in demonstration configuration.

Example:

```bash
cp sample_config.json config.json
```

Every configuration value must be a JSON Boolean: `true` or `false`.

## Run

```bash
python main.py
```

The scan report is written to `report.json` in the project directory.

## Tests

Run all tests with:

```bash
python -m unittest discover -s tests -v
```

The test suite covers detection, validation, and configuration loading.

## Scope and safety

This version scans a local JSON configuration file. It does not connect to AWS, Azure, Google Cloud, or live infrastructure. Use it as a learning prototype and assess only configurations you are authorized to review.
