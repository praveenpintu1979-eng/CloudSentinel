"""Rule-based checks for common cloud configuration misconfigurations."""

REQUIRED_CONFIG_KEYS = (
    "debug", "https_enabled", "password_auth",
    "public_access", "encryption_enabled", "firewall_enabled",
)


def validate_config(config):
    """Return errors for missing keys or values that are not booleans."""
    if not isinstance(config, dict):
        return ["Configuration must be a dictionary."]

    errors = []
    for key in REQUIRED_CONFIG_KEYS:
        if key not in config:
            errors.append(f"Missing required configuration key: '{key}'.")
        elif type(config[key]) is not bool:
            errors.append(
                f"Configuration value for '{key}' must be True or False."
            )
    return errors


def detect_misconfigurations(config):
    """Return findings for a configuration that has passed validation."""
    checks = (
        ("debug", True, "Debug mode enabled", "MEDIUM",
         "Disable debug mode in production environments."),
        ("https_enabled", False, "HTTPS disabled", "HIGH",
         "Require HTTPS for network communication."),
        ("password_auth", True, "Password authentication enabled", "MEDIUM",
         "Review authentication policy and use strong, protected authentication."),
        ("public_access", True, "Public access enabled", "HIGH",
         "Restrict public access to authorized users and services."),
        ("encryption_enabled", False, "Encryption disabled", "HIGH",
         "Enable encryption for stored data."),
        ("firewall_enabled", False, "Firewall disabled", "HIGH",
         "Enable and configure appropriate firewall rules."),
    )

    findings = []
    for key, unsafe_value, issue, severity, recommendation in checks:
        if config[key] is unsafe_value:
            findings.append({
                "issue": issue,
                "severity": severity,
                "recommendation": recommendation,
            })
    return findings
