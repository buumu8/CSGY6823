#!/usr/bin/env python3
from scapy.all import *

ttl = 1  # Initial TTL set to 1
while True:
    a = IP(dst="8.8.8.8", ttl=ttl)
    b = ICMP()
    p = a / b

    # send and receive one packet every 3 seconds
    pkt = sr1(p, timeout=3, verbose=0)

    # exit when the received packet is ICMP echo reply
    if pkt and pkt.type == 0:
        print("Complete ", pkt[IP].src)
        break

    # print timeout if no packet within timeframe
    elif pkt is None:
        print("Request timeout.")

    # print source ip
    else:
        print("TTL: %d, Source: " % ttl, pkt[IP].src)

    ttl += 1  # Increases TTL each hop
