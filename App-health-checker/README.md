# Application Health Checker  
**Assignment:** Application Health Checker

---

## Description

This script checks the health of an application by sending an HTTP request and analyzing the response status code.

- If the status code is between **200 and 399** → the application is considered **UP**
- If the status code is outside that range, or if there is a connection or timeout error → the application is considered **DOWN**

The result is printed to the console and also written to a log file (`app_health.log`).  
The script returns a proper exit code:
- `0` → Application is UP
- `1` → Application is DOWN

This makes it easy to integrate with monitoring tools, cron jobs, or CI/CD pipelines.

---

## Features

- Checks application availability using HTTP status codes
- Handles connection errors and timeouts gracefully
- Logs every check with timestamp
- Supports custom URL via command-line argument
- Clean configuration section at the top of the script
- Proper exit codes for automation

---

## How to Run

### 1. Install dependency
```bash
pip install requests
