import sys
from scapy.all import IP, ICMP, sr1

# # host = sys.argv[1]

# # response = sr1(IP(dst=str(host))/ICMP(), timeout= 0.5, verbose=1)

# # if response is not None:
# #     print(f"Host {host} is online")

# # else:
# #     print(f"Host {host} is not online")
#

base_ip = sys.argv[1]
start_range= sys.argv[2]
end_range = sys.argv[3]

live_hosts = []


for i in range (int(start_range), int(end_range)):
    ip = f"{base_ip}.{i}"
    print(ip)
    response = sr1(IP(dst=ip)/ICMP(), timeout=0.5, verbose=1)

    if response is not None:
        live_hosts.append(ip)
    
    else:
        pass
print(f"Total Host online: {len(live_hosts)}", end="\r\n")
print(live_hosts)
