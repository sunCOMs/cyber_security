"""CPU utilization detection rule."""

from edr_core import make_alert
from process_monitor.proc_collector import collect_processes


def cpu_detect(processes_data=None):
    processes_data = processes_data or collect_processes()
    alerts = []
    for process_data in processes_data.values():
        cpu_percent = process_data["cpu_percent"] or 0.0
        if cpu_percent < 80:
            continue
        level = "CRITICAL" if cpu_percent >= 95 else "HIGH"
        alerts.append(make_alert(
            "HIGH_CPU_USAGE", level, "Process CPU usage exceeds threshold",
            {"cpu_percent": round(cpu_percent, 2), "threshold": 80}, process_data,
        ))
    return alerts


