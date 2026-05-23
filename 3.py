# NIMDA WORM FIREWALL
import os
import sys
import time
from collections import defaultdict
from scapy.all import sniff, IP, TCP, Raw

THRESHOLD = 40
print(f"THRESHOLD: {THRESHOLD}")

def read_ip_file(filename):
    if not os.path.exists(filename):
        return set()

    with open(filename, "r") as file:
        ips = [line.strip() for line in file if line.strip()]
    return set(ips)

def is_nimda_worm(packet):
    if packet.haslayer(TCP) and packet[TCP].dport == 80:
        if packet.haslayer(Raw):
            payload = bytes(packet[Raw].load)
            return b"GET /script/root.exe" in payload
    return False

def log_event(message):
    log_folder = "logs"
    os.makedirs(log_folder, exist_ok=True)

    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
    log_file = os.path.join(log_folder, f"log_{timestamp}.txt")

    with open(log_file, "a") as file:
        file.write(f"{message}\n")

def block_ip(ip):
    if ip in blocked_ips:
        return

    print(f"[!] Blocking IP: {ip}")

    os.system(f"iptables -A INPUT -s {ip} -j DROP")

    blocked_ips.add(ip)
    log_event(f"Blocked IP: {ip}")

def packet_callback(packet):
    if not packet.haslayer(IP):
        return

    src_ip = packet[IP].src

    if src_ip in whitelist_ips:
        return

    if src_ip in blacklist_ips:
        block_ip(src_ip)
        return

    if is_nimda_worm(packet):
        print(f"[!] Nimda signature detected from {src_ip}")
        block_ip(src_ip)
        return

    packet_count[src_ip] += 1

    current_time = time.time()
    time_interval = current_time - start_time[0]

    if time_interval >= 1:
        for ip, count in packet_count.items():
            packet_rate = count / time_interval

            print(f"IP: {ip}, Packet rate: {packet_rate:.2f}")

            if packet_rate > THRESHOLD:
                print(f"[!] Flood detected from {ip}")
                block_ip(ip)

        packet_count.clear()
        start_time[0] = current_time

if __name__ == "__main__":
    if os.geteuid() != 0:
        print("Run as root")
        sys.exit(1)

    whitelist_ips = read_ip_file("whitelist.txt")
    blacklist_ips = read_ip_file("blacklist.txt")

    packet_count = defaultdict(int)
    start_time = [time.time()]
    blocked_ips = set()

    print("[*] Monitoring network traffic...")

    sniff(filter="ip", prn=packet_callback, store=False)