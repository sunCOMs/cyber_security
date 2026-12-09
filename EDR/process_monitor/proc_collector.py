"""Safe process inventory collection used by all process detectors."""

import psutil


process_fields = [
    "pid", "ppid", "name", "username", "cpu_percent", "memory_percent",
    "exe", "cmdline", "create_time",
]


def pidcollect():
    """Yield normalized process dictionaries, ignoring inaccessible processes."""
    for process in psutil.process_iter(process_fields):
        try:
            process_data = process.info
            process_data["name"] = process_data["name"] or "Unknown"
            process_data["exe"] = process_data["exe"] or ""
            process_data["cmdline"] = process_data["cmdline"] or []
            process_data["username"] = process_data["username"] or ""
            yield process_data
        except (psutil.AccessDenied, psutil.NoSuchProcess, psutil.ZombieProcess):
            continue


def collect_processes():
    """Return a PID-indexed process snapshot."""
    return {process_data["pid"]: process_data for process_data in pidcollect()}
