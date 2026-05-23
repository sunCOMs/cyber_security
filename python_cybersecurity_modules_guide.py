
# ============================================================
# PYTHON CYBERSECURITY MODULES GUIDE
# Everything in this file is written as comments for study.
# ============================================================

# ----------------------------
# os
# ----------------------------
# Used for interacting with the operating system.
#
# Example:
#
# import os
#
# os.system("ls")
# os.getcwd()
# os.listdir()

# ----------------------------
# socket
# ----------------------------
# Core networking module.
#
# Example:
#
# import socket
#
# s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# s.connect(("127.0.0.1", 80))
# s.send(b"Hello")
# response = s.recv(1024)

# ----------------------------
# threading
# ----------------------------
# Used for concurrency.
#
# Example:
#
# from threading import Thread
#
# def task():
#     print("Running")
#
# thread = Thread(target=task)
# thread.start()

# ============================================================
# SCAPY
# ============================================================

# Installation:
#
# pip install scapy
#
# Import:
#
# from scapy.all import *
#
# Important Layers:
#
# IP()
# TCP()
# UDP()
# ICMP()
# ARP()
# Ether()
# DNS()
# DNSQR()
# Raw()
#
# Packet Creation:
#
# packet = IP(dst="8.8.8.8")/ICMP()
#
# Sending:
#
# send(packet)
# sendp(packet)
#
# Receiving:
#
# response = sr1(packet, timeout=1)
#
# Sniffing:
#
# sniff(prn=lambda p: p.summary())

# ============================================================
# REQUESTS
# ============================================================

# Installation:
#
# pip install requests
#
# Example:
#
# import requests
#
# response = requests.get(
#     "https://example.com"
# )
#
# print(response.text)

# ============================================================
# BEAUTIFULSOUP
# ============================================================

# Installation:
#
# pip install beautifulsoup4
#
# Example:
#
# from bs4 import BeautifulSoup
#
# html = "<html><title>Hello</title></html>"
#
# soup = BeautifulSoup(
#     html,
#     "html.parser"
# )
#
# print(soup.title.text)

# ============================================================
# SELENIUM
# ============================================================

# Installation:
#
# pip install selenium
#
# Example:
#
# from selenium import webdriver
#
# browser = webdriver.Firefox()
# browser.get("https://google.com")

# ============================================================
# CRYPTOGRAPHY
# ============================================================

# Installation:
#
# pip install cryptography
#
# Example:
#
# from cryptography.fernet import Fernet
#
# key = Fernet.generate_key()
#
# f = Fernet(key)
#
# encrypted = f.encrypt(b"hello")

# ============================================================
# PWNTOOLS
# ============================================================

# Installation:
#
# pip install pwntools
#
# Example:
#
# from pwn import *
#
# p = process("./program")
#
# p.sendline(b"hello")
#
# print(p.recv())

# ============================================================
# YARA
# ============================================================

# Installation:
#
# pip install yara-python
#
# Example:
#
# import yara
#
# rule_source = "rule test { strings: $a = \"hello\" condition: $a }"

# ============================================================
# PYTHON-NMAP
# ============================================================

# Installation:
#
# pip install python-nmap
#
# Example:
#
# import nmap
#
# scanner = nmap.PortScanner()
#
# scanner.scan('127.0.0.1', '1-100')

# ============================================================
# IMPORTANT INSTALLATIONS
# ============================================================

# pip install scapy
# pip install requests
# pip install beautifulsoup4
# pip install selenium
# pip install cryptography
# pip install pycryptodome
# pip install pwntools
# pip install yara-python
# pip install python-nmap
# pip install pyshark
# pip install dnspython
# pip install paramiko
# pip install aiohttp
# pip install pandas
# pip install numpy
# pip install matplotlib
# pip install scikit-learn

# ============================================================
# PROJECT IDEAS
# ============================================================

# Beginner:
# - Port scanner
# - Ping sweeper
# - Packet sniffer
# - Hash cracker

# Intermediate:
# - ARP scanner
# - DNS enumerator
# - Web vulnerability scanner

# Advanced:
# - IDS/IPS system
# - Malware analyzer
# - Exploit development scripts

# ============================================================
# END
# ============================================================
