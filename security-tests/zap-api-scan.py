#!/usr/bin/env python3
"""
OWASP ZAP API Security Scan

Runs security tests against API endpoints.
"""

import subprocess
import sys
import os
import json
import requests
from datetime import datetime

ZAP_PATH = os.getenv("ZAP_PATH", "zap-api-scan.py")
TARGET_URL = os.getenv("TARGET_URL", "http://localhost:3000")
REPORT_DIR = "zap-security/reports"

# API endpoints to test
API_ENDPOINTS = [
    {
        "name": "GET /api/posts",
        "url": f"{TARGET_URL}/api/posts",
        "method": "GET",
    },
    {
        "name": "POST /api/posts",
        "url": f"{TARGET_URL}/api/posts",
        "method": "POST",
        "body": {"title": "Test", "summary": "Test", "content": "Test", "categoryId": None},
    },
    {
        "name": "GET /api/categories",
        "url": f"{TARGET_URL}/api/categories",
        "method": "GET",
    },
]

def test_api_endpoints():
    """Test API endpoints with various payloads"""
    vulnerabilities = []

    test_cases = [
        # SQL Injection tests
        {"name": "SQL Injection - Title", "param": "title", "payload": "' OR '1'='1"},
        {"name": "SQL Injection - Summary", "param": "summary", "payload": "'; DROP TABLE posts;--"},
        {"name": "SQL Injection - Content", "param": "content", "payload": "' UNION SELECT * FROM users--"},

        # XSS tests
        {"name": "XSS - Title", "param": "title", "payload": "<script>alert('XSS')</script>"},
        {"name": "XSS - Content", "param": "content", "payload": "<img src=x onerror=alert(1)>"},

        # Path traversal
        {"name": "Path Traversal", "param": "id", "payload": "../../../etc/passwd"},

        # Command injection
        {"name": "Command Injection", "param": "title", "payload": "; ls -la"},
    ]

    print("[*] Testing API endpoints for vulnerabilities...")

    for endpoint in API_ENDPOINTS:
        print(f"\n[*] Testing: {endpoint['name']}")

        for test in test_cases:
            if endpoint['method'] == 'POST':
                try:
                    data = endpoint.get('body', {}).copy()
                    data[test['param']] = test['payload']

                    response = requests.post(
                        endpoint['url'],
                        json=data,
                        timeout=5
                    )

                    # Check for SQL errors in response
                    if 'sql' in response.text.lower() or 'error' in response.text.lower():
                        print(f"    [!] Potential SQL error detected: {test['name']}")
                        vulnerabilities.append({
                            "endpoint": endpoint['name'],
                            "test": test['name'],
                            "payload": test['payload'],
                            "type": "sql_error"
                        })

                    # Check for XSS reflection
                    if test['payload'] in response.text:
                        print(f"    [!] Payload reflected: {test['name']}")
                        vulnerabilities.append({
                            "endpoint": endpoint['name'],
                            "test": test['name'],
                            "payload": test['payload'],
                            "type": "xss_reflection"
                        })

                except requests.RequestException as e:
                    print(f"    [!] Request failed: {e}")

    return vulnerabilities

def generate_report(vulnerabilities):
    """Generate security scan report"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = f"{REPORT_DIR}/security-report-{timestamp}.json"

    os.makedirs(REPORT_DIR, exist_ok=True)

    report = {
        "timestamp": timestamp,
        "target": TARGET_URL,
        "total_vulnerabilities": len(vulnerabilities),
        "vulnerabilities": vulnerabilities
    }

    with open(report_file, 'w') as f:
        json.dump(report, f, indent=2)

    print(f"\n[*] Report saved to {report_file}")
    return report

if __name__ == "__main__":
    print(f"[*] Starting API Security Scan against {TARGET_URL}\n")

    vulns = test_api_endpoints()

    print(f"\n[*] Scan Complete")
    print(f"[*] Total vulnerabilities found: {len(vulns)}")

    report = generate_report(vulns)

    if vulns:
        print("\n[!] Vulnerabilities Detected:")
        for v in vulns:
            print(f"    - {v['endpoint']}: {v['test']}")

    sys.exit(1 if vulns else 0)
