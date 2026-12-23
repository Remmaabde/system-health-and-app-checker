# AccuKnox Assignment-2
---

## Objectives Completed

1. **System Health Monitoring Script**
2. **Application Health Checker**

---

## 1. System Health Monitoring Script

**File:** `system_health.py`

### Features
- Monitors CPU usage
- Monitors Memory usage
- Monitors Disk usage
- Counts running processes
- Alerts when thresholds are exceeded
- Logs all alerts to `system_health.log`

### Thresholds
| Metric          | Threshold |
|-----------------|-----------|
| CPU             | 80%       |
| Memory          | 80%       |
| Disk            | 85%       |
| Process Count   | 300       |

### How to Run
```bash
pip install psutil
python3 system_health.py
