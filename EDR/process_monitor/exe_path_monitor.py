"""Executable-location detection rules."""

from edr_core import make_alert


suspicious_paths = ("/tmp/", "/var/tmp/", "/dev/shm/", "/temp/", "/appdata/local/temp/")


def is_suspicious_path(exe_path):
    if not exe_path:
        return False
    path_lower = exe_path.lower().replace("\\", "/")
    return any(path in path_lower for path in suspicious_paths)


def detect_suspicious_path(process_data):
    if not is_suspicious_path(process_data["exe"]):
        return None
    return make_alert(
        "SUSPICIOUS_EXECUTABLE_PATH",
        "HIGH",
        "Process executing from a temporary directory",
        {"exe": process_data["exe"], "cmdline": " ".join(process_data["cmdline"])},
        process_data,
    )
