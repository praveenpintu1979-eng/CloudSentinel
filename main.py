"""CloudSentinel Mini command-line entry point (v0.4)."""

import argparse
import json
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

# Used only when the default config.json is absent.
DEFAULT_CONFIG = {
    "debug": True,
    "https_enabled": False,
    "password_auth": True,
    "public_access": True,
    "encryption_enabled": False,
    "firewall_enabled": True,
}


def parse_args(argv=None):
    """Parse command-line options."""
    parser = argparse.ArgumentParser(
        description="Scan a JSON configuration for common security issues."
    )
    parser.add_argument(
        "--config",
        default="config.json",
        help="Configuration JSON file (default: config.json).",
    )
    return parser.parse_args(argv)


def resolve_config_path(config_argument):
    """Resolve relative configuration paths from the project directory."""
    path = Path(config_argument)
    if not path.is_absolute():
        path = BASE_DIR / path
    return path


def load_configuration(config_path, use_default_if_missing=False):
    """Load a configuration, optionally using the built-in demo if absent."""
    try:
        return load_json_config(config_path)

    except ConfigFileNotFoundError as error:
        if use_default_if_missing:
            print(
                "No config.json found. "
                "Using the built-in demonstration configuration."
            )
            return DEFAULT_CONFIG.copy()

        print(f"Configuration loading failed: {error}")
        return None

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
            json.dump(report, file, indent=4)

        print(f"\nReport saved as {REPORT_PATH.name}")
        return True

    except OSError as error:
        print(f"Could not save report: {error}")
        return False


def main(argv=None):
    """Run the CloudSentinel configuration scanner."""
    args = parse_args(argv)
    config_path = resolve_config_path(args.config)
    use_default = args.config == "config.json"

    print("=" * 40)
    print("       CLOUDSENTINEL MINI")
    print("        SECURITY SCANNER")
    print("             v0.4")
    print("=" * 40)

    print(f"\nLoading configuration: {config_path.name}")
    config = load_configuration(config_path, use_default_if_missing=use_default)

    if config is None:
        print("Scan stopped because configuration could not be loaded.")
        return 1

    print("\nValidating configuration...")
    errors = validate_config(config)

    if errors:
        print("\n========== CONFIGURATION ERRORS ==========")
        for error in errors:
            print(f"- {error}")
        print("\nScan stopped. Fix the configuration and try again.")
        return 1

    print("Configuration validation passed.")
    print("\nStarting configuration scan...")

    findings = detect_misconfigurations(config)
    summary = generate_report(findings)
    report_saved = save_report(findings, summary)

    print("\n========== SCAN COMPLETE ==========")
    return 0 if report_saved else 1


if __name__ == "__main__":
    raise SystemExit(main())
