# Packet Sending
import socket

IP = "127.0.0.1"
PORT = 9090
data = b"Hello, World!"

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.sendto(data, (IP, PORT))

# nc -luv 9090


# Packet Receiving
import socket

IP = "0.0.0.0"
PORT = 9090

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((IP, PORT))

while True:
    data, (ip, port) = sock.recvfrom(1024)
    print("Sender: {} and Port {}".format(ip, port))
    print("Received message: {}".format(data))


# Packet Sniffing
from scapy.all import *

pkt = sniff(iface="enp0s3", filter="icmp or udp", count=10)
pkt.summary()

# Invoke a Callback Function

from scapy.all import *


def process_packet(pkt):
    # hexdump(pkt)
    pkt.show()
    print("----------------------------")


f = "udp and dst portrange 50-55 or icmp"

sniff(iface="enp0s3", filter=f, prn=process_packet)

# Packet Sniffer

from scapy.all import *


def process_packet(pkt):  # pkt = ethernet object
    if pkt.haslayer(IP):  # get IP object
        ip = pkt[IP]
        print("IP: {} --> {}".format(ip.src, ip.dst))

    if pkt.haslayer(tcp):  # get TCP object
        tcp = pkt[TCP]
        print("     TCP port: {} --> {}".format(tcp.sport, tcp.dport))

    elif pkt.haslayer(udp):  # get UDP object
        udp = pkt[UDP]
        print("     UDP port: {} --> {}".format(udp.sport, udp.dport))

    elif pkt.haslayer(icmp):  # get ICMP object
        icmp = pkt[ICMP]
        print("     ICMP type: {} --> {}".format(icmp.type))

    else:
        print("     Other protocol")

    raw = pkt[RAW]  # get load from RAW object
    print("     load: {}".format(raw.load))


sniff(iface="enp0s3", filter="ip", prn=process_packet)
