"""Rule-based checks for common cloud configuration misconfigurations."""


def detect_misconfigurations(config):
    """Return security findings detected in a sample cloud configuration.

    Expected configuration shape:
    {
        "storage": {"public_access": bool, "encryption": bool},
        "network": {"https_enabled": bool},
        "debug_mode": bool
    }
    """
    findings = []

    storage = config.get("storage", {})
    network = config.get("network", {})

    if storage.get("public_access") is True:
        findings.append({
            "issue": "Public storage access",
            "severity": "HIGH",
            "recommendation": "Restrict storage access to authorized users and services.",
        })

    if storage.get("encryption") is False:
        findings.append({
            "issue": "Storage encryption disabled",
            "severity": "HIGH",
            "recommendation": "Enable encryption for stored data.",
        })

    if network.get("https_enabled") is False:
        findings.append({
            "issue": "HTTPS disabled",
            "severity": "HIGH",
            "recommendation": "Require HTTPS for network communication.",
        })

    if config.get("debug_mode") is True:
        findings.append({
            "issue": "Debug mode enabled",
            "severity": "MEDIUM",
            "recommendation": "Disable debug mode in production configurations.",
        })

    return findings
