"""CloudSentinel Mini command-line entry point."""

import json
from datetime import datetime

from scanner.detection import detect_misconfigurations, validate_config


# Safe sample configuration for local testing only.
CONFIG = {
    "debug": True,
    "https_enabled": False,
    "password_auth": True,
    "public_access": True,
    "encryption_enabled": False,
    "firewall_enabled": True,
}


def generate_report(findings):
    """Print findings and return a severity summary."""
    counts = {"HIGH": 0, "MEDIUM": 0, "LOW": 0}

    print("\n========== FINDINGS ==========\n")
    if not findings:
        print("No configured security issues detected.")

    for number, finding in enumerate(findings, start=1):
        severity = finding["severity"]
        counts[severity] += 1
        print(f"{number}. {finding['issue']}")
        print(f"   Risk: {severity}")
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


def save_report(findings, summary, output_path="report.json"):
    """Save findings and summary as JSON."""
    report = {
        "project": "CloudSentinel Mini",
        "version": "0.3",
        "timestamp": datetime.now().isoformat(),
        "findings": findings,
        "summary": summary,
    }
    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)
    print(f"\nReport saved as {output_path}")


def main():
    print("=" * 40)
    print("       CLOUDSENTINEL MINI")
    print("        SECURITY SCANNER")
    print("=" * 40)

    print("\nValidating configuration...")
    errors = validate_config(CONFIG)
    if errors:
        print("\n========== CONFIGURATION ERRORS ==========")
        for error in errors:
            print(f"- {error}")
        print("\nScan stopped. Fix the configuration and try again.")
        return

    print("Configuration validation passed.")
    print("\nStarting configuration scan...")
    findings = detect_misconfigurations(CONFIG)
    summary = generate_report(findings)
    save_report(findings, summary)
    print("\n========== SCAN COMPLETE ==========")


if __name__ == "__main__":
    main()
