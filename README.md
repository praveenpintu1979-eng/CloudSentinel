# CloudSentinel Mini

A Python-based defensive configuration scanner for common security misconfigurations.

## Version 0.3

Version 0.3 adds configuration validation before scanning. The scanner requires six keys: `debug`, `https_enabled`, `password_auth`, `public_access`, `encryption_enabled`, and `firewall_enabled`. Every value must be a Boolean (`true` or `false` in JSON). Missing or invalid values stop the scan and are reported.

## Checks

- Debug mode enabled
- HTTPS disabled
- Password authentication enabled
- Public access enabled
- Encryption disabled
- Firewall disabled

These are basic rule-based checks, not a complete cloud security assessment. Password authentication is not automatically insecure; its risk depends on the authentication design and controls.

## Run

```bash
python main.py
```

The scanner currently uses a hardcoded sample configuration in `main.py` and writes its generated report to `report.json`. The included `sample_config.json` documents the expected configuration shape; v0.3 does not yet load this file. Loading external configuration files is planned for a future version.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Scope and safety

This version scans only a local sample configuration. It does not connect to AWS, Azure, Google Cloud, or live infrastructure. Use it as a learning prototype and assess only configurations you are authorized to review.
