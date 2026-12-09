"""Process-name and executable-path detection rules using the standard library."""

import math
from collections import Counter
from difflib import SequenceMatcher

from edr_core import make_alert
from process_monitor.exe_path_monitor import detect_suspicious_path
from process_monitor.proc_collector import collect_processes


legit_processes = {
    "svchost.exe", "lsass.exe", "winlogon.exe", "explorer.exe", "services.exe",
    "csrss.exe", "runtimebroker.exe", "searchindexer.exe", "systemd", "sshd",
    "cron", "dbus-daemon", "networkmanager", "bash",
}


def edit_distance(first_name, second_name):
    """Compute Levenshtein distance without a third-party dependency."""
    if len(first_name) < len(second_name):
        first_name, second_name = second_name, first_name
    previous_row = list(range(len(second_name) + 1))
    for first_index, first_char in enumerate(first_name, start=1):
        current_row = [first_index]
        for second_index, second_char in enumerate(second_name, start=1):
            current_row.append(min(
                current_row[-1] + 1,
                previous_row[second_index] + 1,
                previous_row[second_index - 1] + (first_char != second_char),
            ))
        previous_row = current_row
    return previous_row[-1]


def shannon_entropy(process_name):
    if not process_name:
        return 0.0
    name_counts = Counter(process_name)
    name_length = len(process_name)
    return -sum((count / name_length) * math.log2(count / name_length) for count in name_counts.values())


def check_name_similarity(process_name):
    process_name = process_name.lower()
    for legit_name in legit_processes:
        if process_name == legit_name:
            continue
        levenshtein_distance = edit_distance(process_name, legit_name)
        sequence_ratio = SequenceMatcher(None, process_name, legit_name).ratio()
        if levenshtein_distance <= 2 and sequence_ratio >= 0.75:
            return legit_name, levenshtein_distance, round(sequence_ratio, 3)
    return None, None, None


def scan_suspicious(processes_data=None):
    processes_data = processes_data or collect_processes()
    alerts = []
    for process_data in processes_data.values():
        suspicious_path_alert = detect_suspicious_path(process_data)
        if suspicious_path_alert:
            alerts.append(suspicious_path_alert)

        legit_name, levenshtein_distance, sequence_ratio = check_name_similarity(process_data["name"])
        if not legit_name:
            continue
        alerts.append(make_alert(
            "POSSIBLE_PROCESS_MASQUERADING", "HIGH", "Process name resembles a system process",
            {
                "observed_name": process_data["name"], "expected_name": legit_name,
                "levenshtein_distance": levenshtein_distance, "sequence_ratio": sequence_ratio,
            }, process_data,
        ))
    return alerts













