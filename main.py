"""CloudSentinel command-line entry point."""

from scanner.detection import detect_misconfigurations


def main():
    # Safe sample configuration for local testing only.
    sample_config = {
        "storage": {
            "public_access": True,
            "encryption": False,
        },
        "network": {
            "https_enabled": False,
        },
        "debug_mode": True,
    }

    findings = detect_misconfigurations(sample_config)

    print("CloudSentinel Security Report")
    print("=" * 32)

    if not findings:
        print("No configured checks detected an issue.")
        return

    for number, finding in enumerate(findings, start=1):
        print(f"\n{number}. {finding['issue']}")
        print(f"   Severity: {finding['severity']}")
        print(f"   Recommendation: {finding['recommendation']}")


if __name__ == "__main__":
    main()
