from scapy.all import TCP,IP,send,Raw

myIP = "192.168.109.132"
### THIS Source port was formed 
ip_layer = IP(src="192.168.109.99", dst=myIP)

tcp_layer = TCP(sport=8000,dport=80, flags="S")
payload="Subscribe RedBlueLabs"

packet = ip_layer / tcp_layer / Raw(load=payload)

send(packet)