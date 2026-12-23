#!/usr/bin/env python3
"""
Application Health Checker Wiscow-4
Checks if an application is UP or DOWN using HTTP status codes.
"""

import requests
import datetime
import sys

# ====================== CONFIG ======================
URL = "https://www.google.com"   
TIMEOUT = 5                      # seconds
LOG_FILE = "app_health.log"
# ====================================================

def log_status(message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    full_message = f"[{timestamp}] {message}"
    print(full_message)
    
    with open(LOG_FILE, "a") as f:
        f.write(full_message + "\n")

def check_application_health(url):
    print("=" * 50)
    print("APPLICATION HEALTH CHECK")
    print("=" * 50)
    print(f"Target URL : {url}")

    try:
        response = requests.get(url, timeout=TIMEOUT)
        status_code = response.status_code

        if 200 <= status_code < 400:
            log_status(f"Application is UP | Status Code: {status_code}")
            return True
        else:
            log_status(f"Application is DOWN | Status Code: {status_code}")
            return False

    except requests.exceptions.RequestException as e:
        log_status(f"Application is DOWN | Error: {str(e)}")
        return False

if __name__ == "__main__":
    # You can pass URL as argument: python3 app_health.py https://example.com
    if len(sys.argv) > 1:
        URL = sys.argv[1]

    is_up = check_application_health(URL)
    print("=" * 50)
    
    # Exit with proper status code (useful for monitoring tools)
    sys.exit(0 if is_up else 1)
