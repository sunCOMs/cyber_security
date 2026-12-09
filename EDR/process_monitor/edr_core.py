"""Shared alert, display, and JSONL event-log helpers for the EDR."""

import json
from datetime import datetime, timezone
from pathlib import Path


alert_order = {"LOW": 1, "MEDIUM": 2, "HIGH": 3, "CRITICAL": 4}


def make_alert(alert_type, level, title, details, process_data=None):
    """Create one normalized, serializable EDR alert."""
    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "alert_type": alert_type,
        "level": level,
        "title": title,
        "details": details,
        "process": process_data or {},
    }


def write_alerts(alerts, log_path="edr_events.jsonl"):
    """Append alerts as newline-delimited JSON for later investigation."""
    if not alerts:
        return

    log_file = Path(log_path)
    with log_file.open("a", encoding="utf-8") as file_handle:
        for alert_data in alerts:
            file_handle.write(json.dumps(alert_data, sort_keys=True) + "\n")


def print_alerts(alerts):
    """Print alerts in descending severity without hiding their evidence."""
    for alert_data in sorted(alerts, key=lambda item: alert_order[item["level"]], reverse=True):
        process_data = alert_data["process"]
        process_name = process_data.get("name", "Unknown")
        process_id = process_data.get("pid", "Unknown")
        print(f"[{alert_data['level']}] {alert_data['alert_type']} | {alert_data['title']}")
        print(f"  process: {process_name} (PID {process_id})")
        for detail_name, detail_value in alert_data["details"].items():
            print(f"  {detail_name}: {detail_value}")

