"""Memory utilization detection rule."""

from edr_core import make_alert
from process_monitor.proc_collector import collect_processes


def memory_detect(processes_data=None):
    processes_data = processes_data or collect_processes()
    alerts = []
    for process_data in processes_data.values():
        memory_percent = process_data["memory_percent"] or 0.0
        if memory_percent < 80:
            continue
        level = "CRITICAL" if memory_percent >= 95 else "HIGH"
        alerts.append(make_alert(
            "HIGH_MEMORY_USAGE", level, "Process memory usage exceeds threshold",
            {"memory_percent": round(memory_percent, 2), "threshold": 80}, process_data,
        ))
    return alerts


