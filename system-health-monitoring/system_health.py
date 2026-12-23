#!/usr/bin/env python3
"""
System Health Monitoring Script
Monitors CPU, Memory, Disk, and Process count.
Alerts when thresholds are exceeded.
"""

import psutil
import datetime
import os

# ====================== CONFIG ======================
CPU_THRESHOLD = 80          # %
MEMORY_THRESHOLD = 80       # %
DISK_THRESHOLD = 85         # %
PROCESS_THRESHOLD = 300     # number of processes
LOG_FILE = "system_health.log"
# ====================================================

def log_alert(message):
    """Write alert to console and log file"""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    full_message = f"[{timestamp}] ALERT: {message}"
    print(full_message)
    
    with open(LOG_FILE, "a") as f:
        f.write(full_message + "\n")

def check_system_health():
    print("=" * 50)
    print("SYSTEM HEALTH CHECK")
    print("=" * 50)

    # ----- CPU -----
    cpu_usage = psutil.cpu_percent(interval=1)
    print(f"CPU Usage      : {cpu_usage}%")
    if cpu_usage > CPU_THRESHOLD:
        log_alert(f"High CPU usage detected: {cpu_usage}% (Threshold: {CPU_THRESHOLD}%)")

    # ----- Memory -----
    memory = psutil.virtual_memory()
    memory_usage = memory.percent
    print(f"Memory Usage   : {memory_usage}%")
    if memory_usage > MEMORY_THRESHOLD:
        log_alert(f"High Memory usage detected: {memory_usage}% (Threshold: {MEMORY_THRESHOLD}%)")

    # ----- Disk -----
    disk = psutil.disk_usage('/')
    disk_usage = disk.percent
    print(f"Disk Usage     : {disk_usage}%")
    if disk_usage > DISK_THRESHOLD:
        log_alert(f"High Disk usage detected: {disk_usage}% (Threshold: {DISK_THRESHOLD}%)")

    # ----- Processes -----
    process_count = len(psutil.pids())
    print(f"Running Processes: {process_count}")
    if process_count > PROCESS_THRESHOLD:
        log_alert(f"Too many processes: {process_count} (Threshold: {PROCESS_THRESHOLD})")

    print("=" * 50)
    print("Check completed.\n")

if __name__ == "__main__":
    check_system_health()
