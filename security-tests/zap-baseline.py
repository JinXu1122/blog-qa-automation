#!/usr/bin/env python3
"""
OWASP ZAP Baseline Security Scan

Runs a basic security scan against the blog application.
"""

import subprocess
import sys
import os
import json
from datetime import datetime

ZAP_PATH = os.getenv("ZAP_PATH", "zap-baseline.py")  # Path to ZAP script
TARGET_URL = os.getenv("TARGET_URL", "http://localhost:3000")
REPORT_DIR = "zap-security/reports"

def run_baseline_scan():
    """Run OWASP ZAP baseline scan"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = f"{REPORT_DIR}/zap-report-{timestamp}.html"

    os.makedirs(REPORT_DIR, exist_ok=True)

    cmd = [
        sys.executable,
        ZAP_PATH,
        "-t", TARGET_URL,
        "-J", f"zap-report-{timestamp}.json",
        "-w", report_file,
        "-r", report_file.replace(".html", "-full.html"),
        "-m", "5",  # 5 minutes max scan
        "-d",  # Debug output
    ]

    print(f"[*] Starting ZAP baseline scan against {TARGET_URL}")
    print(f"[*] Report will be saved to {REPORT_DIR}/")

    try:
        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode == 0:
            print("[+] Scan completed successfully")
        else:
            print(f"[!] Scan completed with warnings (exit code: {result.returncode})")
            print(result.stderr)

        # Check for high/medium alerts
        json_report = f"{REPORT_DIR}/zap-report-{timestamp}.json"
        if os.path.exists(json_report):
            with open(json_report, 'r') as f:
                report_data = json.load(f)
                alerts = report_data.get('site', [{}])[0].get('alerts', [])

                high_count = sum(1 for a in alerts if a.get('risk') == 'High')
                medium_count = sum(1 for a in alerts if a.get('risk') == 'Medium')
                low_count = sum(1 for a in alerts if a.get('risk') == 'Low')

                print(f"\n[*] Security Scan Results:")
                print(f"    High alerts: {high_count}")
                print(f"    Medium alerts: {medium_count}")
                print(f"    Low alerts: {low_count}")

                if high_count > 0:
                    print(f"\n[!] HIGH RISK VULNERABILITIES FOUND!")
                    for alert in alerts:
                        if alert.get('risk') == 'High':
                            print(f"    - {alert.get('name')}: {alert.get('desc', '')[:100]}...")
                    return 1

        return 0

    except FileNotFoundError:
        print(f"[!] ZAP not found at {ZAP_PATH}")
        print("[*] Install OWASP ZAP: https://www.zaproxy.org/download/")
        return 2

if __name__ == "__main__":
    sys.exit(run_baseline_scan())
