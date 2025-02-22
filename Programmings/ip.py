## IP Fragmentation

#!/usr/bin/python3
from scapy.all import *

ID = 1000
dst_ip = "10.0.2.7"

# Fragment No.2
udp = UDP(sport=7070, dport=9090, chksum=0)
udp.len = 8 + 32 + 40 + 20  # header + fragment#1 + fragment#2 + fragment#3

ip = IP(dst=dst.ip, id=ID, frag=0, flags=1)  # frag = offset
payload = "A" * 31 + "\n"
pkt = ip / udp / payload  # 32 + 8 bytes of UDP
send(pkt, verbose=0)

# Fragment No.3
ip = IP(dst=dst.ip, id=ID, frag=5, flags=1)  # fragment = 40/8 = 5
ip.proto = 17  # 17=udp
payload = "B" * 39 + "\n"
pkt = ip / payload  # no upd
send(pkt, verbose=0)

# Fragment No.3
ip = IP(
    dst=dst.ip, id=ID, frag=5, flags=0
)  # offset = 40 + 40 = 80/8 =10, flags=0 => there is no more
ip.proto = 17
payload = "C" * 19 + "\n"
pkt = ip / payload
send(pkt, verbose=0)


### Attack1: Create a Super Large Packet (larger thant 65,536 => The Ping of Death Attack)
### Attack2: Can you create some abnormal conditions using offset and payload size => Teardrop attacks
### Attack3: Can you use a small amount of bandwidth to tie up a target machine's significant amount of resources?
