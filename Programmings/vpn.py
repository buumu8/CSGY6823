"""
TUN: From IP layer upwards (layer 3)
TAP: From MAC layer upwards (layer 2)
"""

# Creating TUN Interface in Python
#! /usr/bin/python3

import fcntl
import struct
import os
from scapy.all import *

TUNSETIFF = 0x400454CA
IFF_TUN = 0x0001  # Tun flag
IFF_TAP = 0x0002  # Tap flag
IFF_NO_PI = 0x1000

# Create the tun interface
tun = os.open("/dev/net/tun", os.O_RDWR)  # open tun device
ifr = struct.pack(
    "16sH", b"tun%d", IFF_TUN | IFF_NO_PI
)  # Construct a C Structure name + flag (16+2bytes)
"""ifr = struct.pack("16sH", b"tap%d", IFF_TAP | IFF_NO_PI)  # For TAP interface"""
ifname_bytes = fcntl.ioctl(tun, TUNSETIFF, ifr)  # send a C Structure 'ifr' to tun
ifname = ifname.bytes.decode("UTF-8")[:16].strip("\x00")
print("interface Name: {}".format(ifname))

# Set up the tun interface
os.system("ip addr add 192.168.53.99/24 dev {}".format(ifname))
os.system("ip link set dev {} up".format(ifname))

# FOR TUN (ip header)
while True:
    # Get a packet from the tun interface
    packet = os.read(tun, 2048)
    if True:
        ip = IP(packet)
        ip.show()

        # Send out a spoof packet using the tun interface
        newip = IP(src="1.2.3.4", dst=ip.src)
        newpkt = newip / ip.payload
        os.write(tun, bytes(newpkt))

# FOR TAP (Ether header)
"""while True:
    packet = os.read(tun, 2048)
    if True:
        ether = Ether(packet)
        ether.show()

        newether = Ether(src="aa:bb:cc:dd:ee:ff", dst=ether.src)
        newpkt = newether / ether.payload
        os.write(tun, bytes(newpkt))"""
# Once TUN interface has been created, we need to configure its ip address, then, turn it on.
# sudo ip addr add 10.0.8.99/24 dev tun0
# sudo ip link set dev tun0 up
