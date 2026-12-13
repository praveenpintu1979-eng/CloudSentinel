"""Local web dashboard for CloudSentinel Mini.

Run with: python dashboard.py
The development server binds to localhost only.
"""

import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

from flask import Flask, jsonify, render_template

BASE_DIR = Path(__file__).resolve().parent
REPORT_PATH = BASE_DIR / "report.json"
MAIN_PATH = BASE_DIR / "main.py"
HISTORY_DIR = BASE_DIR / "scan_history"

app = Flask(__name__)


def read_report():
    """Return the latest report, or a safe empty state if none exists."""
    if not REPORT_PATH.exists():
        return None

    try:
        with REPORT_PATH.open("r", encoding="utf-8") as file:
            report = json.load(file)
        if not isinstance(report, dict):
            raise ValueError("Report must be a JSON object.")
        return report
    except (OSError, json.JSONDecodeError, ValueError) as error:
        raise ValueError(f"Could not read scan report: {error}") from error


def save_history(report):
    """Save a timestamped copy of a successful report."""
    HISTORY_DIR.mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    history_path = HISTORY_DIR / f"scan-{timestamp}.json"
    with history_path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=2)


def read_history(limit=10):
    """Return the most recent dashboard-triggered scans."""
    if not HISTORY_DIR.exists():
        return []

    reports = []
    for path in sorted(HISTORY_DIR.glob("scan-*.json"), reverse=True)[:limit]:
        try:
            with path.open("r", encoding="utf-8") as file:
                reports.append(json.load(file))
        except (OSError, json.JSONDecodeError):
            continue
    return reports


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/api/report")
def api_report():
    try:
        report = read_report()
        return jsonify({"available": report is not None, "report": report})
    except ValueError as error:
        return jsonify({"error": str(error)}), 500


@app.get("/api/history")
def api_history():
    return jsonify({"history": read_history()})


@app.post("/api/scan")
def api_scan():
    """Run the existing local scanner without accepting arbitrary commands."""
    try:
        result = subprocess.run(
            [sys.executable, str(MAIN_PATH)],
            cwd=str(BASE_DIR),
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return jsonify({"error": "The scan timed out after 30 seconds."}), 504
    except OSError as error:
        return jsonify({"error": f"Could not start scanner: {error}"}), 500

    if result.returncode != 0:
        return jsonify({
            "error": "Scanner exited with an error.",
            "output": result.stdout[-4000:],
            "details": result.stderr[-4000:],
        }), 500

    try:
        report = read_report()
        if report is None:
            return jsonify({"error": "Scanner finished but report.json was not created."}), 500
        save_history(report)
    except (OSError, ValueError) as error:
        return jsonify({"error": str(error)}), 500

    return jsonify({
        "message": "Scan completed.",
        "report": report,
        "output": result.stdout[-4000:],
    })


if __name__ == "__main__":
    # Local-only: do not change this to 0.0.0.0 for an unauthenticated prototype.
    app.run(host="127.0.0.1", port=5000, debug=False)
