
from scapy.all import Ether, TCP, IP, ICMP, sendp

new_mac_address = '00:0c:29:08:bd:36'
source_ip_address = '192.168.109.130'
destination_ip_address = '192.168.109.132'
destination_mac = 'ff:ff:ff:ff:ff:ff'

ethernet_frame = Ether(src=new_mac_address, dst=destination_mac)

ip_packet = IP(src=source_ip_address, dst=destination_ip_address)

icmp_packet = ICMP()

packet = ethernet_frame / ip_packet / icmp_packet

sendp(packet)