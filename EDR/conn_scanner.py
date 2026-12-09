"""A small host-based EDR sensor for newly observed network connections.

The sensor takes one baseline snapshot, then reports newly established TCP
connections to public IP addresses. It only observes; it does not block,
kill, or alter any process or connection.
"""

import ipaddress
import socket
import time

from process_monitor.edr_core import make_alert, print_alerts


try:
    import psutil
except ImportError as error:
    raise SystemExit("Missing dependency: run `python -m pip install psutil`.") from error


suspicious_ports = {4444, 5555, 6667, 6668, 6669, 8333, 9001, 9050, 9051}
suspicious_paths = ("/tmp/", "/var/tmp/", "/dev/shm/", "/temp/", "/appdata/local/temp/")
known_network_processes = {
    "chrome.exe", "firefox.exe", "msedge.exe", "python", "python3", "ssh",
    "systemd", "systemd-resolve", "networkmanager", "dockerd",
}


class NetworkMonitor:
    def __init__(self):
        self.previous_conn = set()

    def scan(self):
        current_conn = set()
        alerts = []
        for connection in psutil.net_connections(kind="inet"):
            if connection.type != socket.SOCK_STREAM or connection.status != psutil.CONN_ESTABLISHED:
                continue
            if not connection.raddr:
                continue

            local_ip = get_address(connection.laddr)
            remote_ip = getattr(connection.raddr, "ip", connection.raddr[0])
            remote_port = getattr(connection.raddr, "port", connection.raddr[1])
            connection_key = (connection.pid, local_ip, remote_ip, remote_port, connection.status)
            current_conn.add(connection_key)
            if connection_key in self.previous_conn or not is_public_ip(remote_ip):
                continue

            process_data = get_process_data(connection.pid)
            connection_data = {
                **process_data,
                "local_ip": local_ip,
                "remote_ip": remote_ip,
                "remote_port": remote_port,
            }
            risk_score, alert_reasons = score_connection(connection_data)
            alerts.append(make_alert(
                "NEW_EXTERNAL_CONNECTION", get_alert_level(risk_score),
                "New external TCP connection observed",
                {
                    "local_ip": local_ip, "remote_ip": remote_ip, "remote_port": remote_port,
                    "risk_score": risk_score,
                    "reasons": alert_reasons or ["new external connection"],
                }, process_data,
            ))
        self.previous_conn = current_conn
        return alerts


def get_address(address):
    """Return an address as ``ip:port`` without assuming a psutil address type."""
    if not address:
        return "No_Remote_ip"

    address_ip = getattr(address, "ip", address[0])
    address_port = getattr(address, "port", address[1])
    return f"{address_ip}:{address_port}"


def get_process_data(pid):
    """Safely collect process metadata for a connection owner."""
    process_data = {"pid": pid, "name": "Unknown", "exe": "", "username": ""}
    if pid is None:
        return process_data

    try:
        process = psutil.Process(pid)
        process_data.update({
            "name": process.name() or "Unknown",
            "exe": process.exe() or "",
            "username": process.username() or "",
        })
    except (psutil.AccessDenied, psutil.NoSuchProcess, psutil.ZombieProcess):
        pass
    return process_data


def is_public_ip(remote_ip):
    """Return True only for globally routable addresses."""
    try:
        return ipaddress.ip_address(remote_ip).is_global
    except ValueError:
        return False


def score_connection(connection_data):
    """Return a risk score and the reasons that produced it."""
    risk_score = 0
    alert_reasons = []
    remote_ip = connection_data["remote_ip"]
    remote_port = connection_data["remote_port"]
    process_name = connection_data["name"].lower()
    exe_path = connection_data["exe"].lower().replace("\\", "/")

    if remote_port in suspicious_ports:
        risk_score += 40
        alert_reasons.append(f"connection to high-risk port {remote_port}")

    if exe_path and any(path in exe_path for path in suspicious_paths):
        risk_score += 35
        alert_reasons.append("process running from a temporary directory")

    if process_name not in known_network_processes:
        risk_score += 10
        alert_reasons.append("uncommon process opened an external connection")

    if remote_port not in {80, 443, 53, 123}:
        risk_score += 10
        alert_reasons.append(f"uncommon destination port {remote_port}")

    if not is_public_ip(remote_ip):
        risk_score = 0
        alert_reasons = []

    return risk_score, alert_reasons


def get_alert_level(risk_score):
    if risk_score >= 70:
        return "CRITICAL"
    if risk_score >= 50:
        return "HIGH"
    if risk_score >= 25:
        return "MEDIUM"
    return "LOW"


def run_network_monitor(scan_interval=20):
    """Run the network sensor alone; the full EDR is started from ``edr.py``."""
    network_monitor = NetworkMonitor()
    network_monitor.scan()
    print(f"[EDR] Network baseline complete. Scanning every {scan_interval} seconds.")
    try:
        while True:
            print_alerts(network_monitor.scan())
            time.sleep(scan_interval)
    except KeyboardInterrupt:
        print("\n[EDR] Network monitor stopped.")


if __name__ == "__main__":
    run_network_monitor()
