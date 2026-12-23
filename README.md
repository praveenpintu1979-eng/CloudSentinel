# CloudSentinel

A Python-based defensive scanner for identifying common cloud-configuration security misconfigurations.

## Version 0.4: Configuration Engine

Version 0.4 introduces a configuration-loading component and validates configuration data before running the detection rules.

The scanner expects these six Boolean configuration keys:

- `debug`
- `https_enabled`
- `password_auth`
- `public_access`
- `encryption_enabled`
- `firewall_enabled`

Missing keys and non-Boolean values are reported as configuration errors. A configuration must pass validation before it is scanned.

## Detection rules

CloudSentinel currently checks for five conditions:

| Check | Finding severity |
| --- | --- |
| Debug mode enabled | MEDIUM |
| HTTPS disabled | HIGH |
| Public access enabled | HIGH |
| Encryption disabled | HIGH |
| Firewall disabled | HIGH |

The `password_auth` setting is validated as a Boolean, but is not automatically treated as a vulnerability. Password-based authentication can be appropriate when supported by suitable controls, so its risk needs context.

## Project structure

```text
CloudSentinel/
├── main.py
├── config.json
├── sample_config.json
├── scanner/
│   ├── config_loader.py
│   └── detection.py
├── tests/
│   ├── test_config_loader.py
│   └── test_detection.py
├── README.md
└── TERMINAL_COMMANDS.md
```

## Run CloudSentinel

Run commands from the project root, the directory containing `main.py`.

Check your Python installation:

```bash
python --version
```

Run the scanner:

```bash
python main.py
```

CloudSentinel reads its configuration from the project configuration file and produces a local JSON report named `report.json`.

The included `sample_config.json` provides an example of the expected configuration structure. Keep the required keys and Boolean value types when preparing a configuration.

## Run the tests

```bash
python -m unittest discover -s tests -v
```

Tests cover configuration loading, configuration validation, and detection behavior.

## Scope and safety

CloudSentinel is an educational, rule-based prototype. It does not connect to AWS, Azure, Google Cloud, or live infrastructure, and it does not perform a complete cloud security assessment.

Only scan configurations and systems you own or are explicitly authorized to assess. Review findings in context before making security changes.
