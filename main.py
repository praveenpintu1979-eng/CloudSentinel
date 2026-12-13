"""CloudSentinel Mini v0.4 command-line entry point."""

from datetime import datetime
from pathlib import Path

from scanner.config_loader import (
    ConfigFileNotFoundError,
    ConfigLoadError,
    load_config as load_json_config,
)
from scanner.detection import detect_misconfigurations, validate_config


BASE_DIR = Path(__file__).resolve().parent
CONFIG_PATH = BASE_DIR / "config.json"
REPORT_PATH = BASE_DIR / "report.json"

# Used for local demonstration when config.json is not present.
DEFAULT_CONFIG = {
    "debug": True,
    "https_enabled": False,
    "password_auth": True,
    "public_access": True,
    "encryption_enabled": False,
    "firewall_enabled": True,
}


def load_config():
    """Load config.json, falling back to the built-in demo configuration."""
    try:
        return load_json_config(CONFIG_PATH)

    except ConfigFileNotFoundError:
        print("No config.json found. Using the default sample configuration.")
        return DEFAULT_CONFIG.copy()

    except ConfigLoadError as error:
        print(f"Configuration loading failed: {error}")
        return None


def generate_report(findings):
    """Print findings and return a severity summary."""
    counts = {"HIGH": 0, "MEDIUM": 0, "LOW": 0}

    print("\n========== FINDINGS ==========\n")

    if not findings:
        print("No configured security issues detected.")

    for number, finding in enumerate(findings, start=1):
        severity = finding["severity"]

        if severity in counts:
            counts[severity] += 1
            print(f"{number}. {finding['issue']}")
            print(f"   Risk: {severity}")
        else:
            print(f"{number}. {finding['issue']}")
            print(f"   Risk: UNKNOWN ({severity})")

        print(f"   Recommendation: {finding['recommendation']}\n")

    summary = {
        "high": counts["HIGH"],
        "medium": counts["MEDIUM"],
        "low": counts["LOW"],
        "total": len(findings),
    }

    print("========== SUMMARY ==========")
    print(f"HIGH:   {summary['high']}")
    print(f"MEDIUM: {summary['medium']}")
    print(f"LOW:    {summary['low']}")
    print(f"TOTAL:  {summary['total']}")
    return summary


def save_report(findings, summary):
    """Save scan results to report.json in the project directory."""
    report = {
        "project": "CloudSentinel Mini",
        "version": "0.4",
        "timestamp": datetime.now().astimezone().isoformat(),
        "findings": findings,
        "summary": summary,
    }

    try:
        with REPORT_PATH.open("w", encoding="utf-8") as file:
            import json
            json.dump(report, file, indent=4)

        print(f"\nReport saved as {REPORT_PATH.name}")
        return True

    except OSError as error:
        print(f"Could not save report: {error}")
        return False


def main():
    """Run the CloudSentinel configuration scanner."""
    print("=" * 40)
    print("       CLOUDSENTINEL MINI")
    print("        SECURITY SCANNER")
    print("=" * 40)

    print("\nLoading configuration...")
    config = load_config()

    if config is None:
        print("Scan stopped because configuration could not be loaded.")
        return

    print("\nValidating configuration...")
    errors = validate_config(config)

    if errors:
        print("\n========== CONFIGURATION ERRORS ==========")
        for error in errors:
            print(f"- {error}")
        print("\nScan stopped. Fix the configuration and try again.")
        return

    print("Configuration validation passed.")
    print("\nStarting configuration scan...")

    findings = detect_misconfigurations(config)
    summary = generate_report(findings)
    save_report(findings, summary)

    print("\n========== SCAN COMPLETE ==========")


if __name__ == "__main__":
    main()
