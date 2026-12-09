"""Stateful process lifecycle monitoring."""

from edr_core import make_alert
from process_monitor.proc_collector import collect_processes


class ProcessMonitor:
    def __init__(self):
        self.previous_processes = {}

    def collect_snapshot(self):
        return collect_processes()

    def detect_changes(self, processes_data):
        alerts = []
        current_pids = set(processes_data)
        previous_pids = set(self.previous_processes)
        for pid in current_pids - previous_pids:
            alerts.append(make_alert(
                "PROCESS_STARTED", "LOW", "New process observed",
                {"ppid": processes_data[pid].get("ppid"), "cmdline": " ".join(processes_data[pid]["cmdline"])},
                processes_data[pid],
            ))
        for pid in previous_pids - current_pids:
            alerts.append(make_alert(
                "PROCESS_TERMINATED", "LOW", "Process terminated", {}, self.previous_processes[pid],
            ))
        self.previous_processes = processes_data
        return alerts
    
