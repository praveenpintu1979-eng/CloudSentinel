# CloudSentinel Mini

A Python-based defensive configuration scanner for common security misconfigurations.

## Version 0.3

Adds configuration validation before scanning. The scanner requires six keys: debug, https_enabled, password_auth, public_access, encryption_enabled, and firewall_enabled. Every value must be a Boolean (True or False). Missing or invalid values stop the scan and are reported.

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

The scanner writes report.json in the current working directory.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Scope and safety

This version scans a local, hardcoded sample configuration. It does not connect to AWS, Azure, Google Cloud, or live infrastructure. Use it as a learning prototype and assess only configurations you are authorized to review.
