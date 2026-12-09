"""Python-only host EDR runner. Run with: python3 edr.py"""

import argparse
import os
import platform
import time

from process_monitor.edr_core import print_alerts, write_alerts
from conn_scanner import NetworkMonitor
from process_monitor.cpu_monitor import cpu_detect
from process_monitor.memory_monitor import memory_detect
from process_monitor.name_monitor import scan_suspicious
from process_monitor.snap_and_detect import ProcessMonitor


def need_root():
    if platform.system() == "Windows":
        import ctypes
        return not ctypes.windll.shell32.IsUserAnAdmin()
    return os.geteuid() != 0


def scan_once(process_monitor, network_monitor):
    """Run every detector once and return normalized alerts."""
    process_data = process_monitor.collect_snapshot()
    alerts = []
    alerts.extend(process_monitor.detect_changes(process_data))
    alerts.extend(cpu_detect(process_data))
    alerts.extend(memory_detect(process_data))
    alerts.extend(scan_suspicious(process_data))
    alerts.extend(network_monitor.scan())
    return alerts


def run_edr(scan_interval=20, log_path="edr_events.jsonl"):
    process_monitor = ProcessMonitor()
    network_monitor = NetworkMonitor()
    process_monitor.detect_changes(process_monitor.collect_snapshot())
    network_monitor.scan()
    print(f"[EDR] Baseline complete. Scanning every {scan_interval} seconds.")

    try:
        while True:
            alerts = scan_once(process_monitor, network_monitor)
            if alerts:
                print_alerts(alerts)
                write_alerts(alerts, log_path)
            time.sleep(scan_interval)
    except KeyboardInterrupt:
        print("\n[EDR] Stopped.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the host-based EDR sensor.")
    parser.add_argument("--interval", type=int, default=20, help="scan interval in seconds")
    parser.add_argument("--log", default="edr_events.jsonl", help="JSONL alert log path")
    arguments = parser.parse_args()
    if arguments.interval < 1:
        parser.error("--interval must be at least 1")
    if need_root():
        print("[EDR] Warning: run as root/Administrator for complete visibility.")
    run_edr(arguments.interval, arguments.log)
