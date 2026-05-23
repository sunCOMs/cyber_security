import os
import argparse
import nmap
import csv
import sys

def scan_host(ip, ports):
    nm = nmap.PortScanner()
    nm.scan(ip, ports)
    host_infos = []

    for proto in nm[ip].all_protocols():
        Iport = nm[ip][proto].keys()
        for port in Iport:
            host_info = {
                "ip": ip,
                "os": nm[ip].get('osclass', {}).get('osfamily', 'Unknown'),
                "port": port,
                "name": nm[ip][proto][port]['product'],
                "version": nm[ip][proto][port]['version']
            }
            host_infos.append(host_info)

    return host_infos

def output_to_csv(output_file, host_info):
    fieldnames = ["ip", "os", "port", "name", "product", "version"]
    file_exists = os.path.isfile(output_file)
    
    with open(output_file, "a") as f:
        writer = csv.Dictwriter(f, fieldnames=fieldnames)
        if not file_exists():
            writer.writerheader()
        writer.writerow(host_info)

def main():
    parser = argparse.ArgumentParser(description="CORNIX SCANNER\nScan a single host for open ports and services")
    parser.add_argument("host", help="The host ip address")
    parser.add_argument("-p", "--ports", help="Ports to scan", type=str, required=True)