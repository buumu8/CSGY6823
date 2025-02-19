#!/usr/bin/env python3
# Jettapol Tuetrakul

from scapy.all import *


def sniff_and_spoof(packet):

    if ICMP in packet:

        src = packet[IP].src
        dst = packet[IP].dst
        id = packet[ICMP].id
        seq = packet[ICMP].seq
        ttl = packet[IP].ttl
        load = packet[ICMP].load
        curr_time = packet.time

        # Create IP header by swapping source and destination ip address from sniffed packet
        ip = IP(src=dst, dst=src)

        # Create ICMP header with same id and seq but type = 0 (ICMP Echo Reply)
        icmp = ICMP(type=0, id=id, seq=seq)
        raw_data = load

        # Construct newpacket and send it
        newpacket = ip / icmp / raw_data
        send(newpacket, verbose=0)

        print(
            "send {} bytes to {}: icmp_seq={} ttl={}".format(len(load), dst, seq, ttl)
        )


# Sniff only ICMP request packets
pkt = sniff(filter="icmp and not icmp[0] == 0", prn=sniff_and_spoof)
