# constructing packets
a = IP(src="1.2.3.4", dst="10.20.30.40")
b = UDP(sport=1234, dport=1020)
c = "Hello World"
pkt = a / b / c  # construct the packet

pkt.show()

# spoofing icmp packet (doesn't have a data)
from scapy.all import *

print("SENDing SPOOFED ICMP PACKET......")
ip = IP(src="1.2.3.4", dst="93.184.216.34")
icmp = ICMP()
pkt = ip / icmp
pkt.show()
send(pkt, verbose=0)


# spoofing UDP packet
from scapy.all import *

print("SENDing SPOOFED UDP PACKET......")
ip = IP(src="1.2.3.4", dst="10.0.2.69")  # IP Layer
udp = UDP(sport=8888, dport=9090)  # UDP Layer
data = "HELLO UDP!\n"  # Payload
pkt = ip / udp / data
pkt.show()
send(pkt, verbose=0)

# Sniff Request and Spoof Reply
def sppf_pkt(ptk):
    if ICMP in pkt and pkt[ICMP].type == 8;
        print("Original Packet.............")
        print("Source IP: ", pkt[IP].src)
        print("Destination IP: ", pkt[IP].dst)

        ip = IP(src=pkt[IP].dst, dst=pkt[IP].src, ihl=pkt[IP].ihl)
        ip.ttl = 99
        icmp = ICMP(type=0, id=pkt[ICMP].id, seq=pkt[ICMP].seq)

        if pkt.haslayer(Raw):
            data = pkt[Raw].load
            newpkt = ip/icmp/data
        else:
            newpkt = ip/icmp
        
        print("Spoofed Packet............")
        print("Source IP: ", newpkt[IP].src)
        print("Destination IP: ", newpkt[IP].dst)

        send(newpkt, verbose=0)
        
sniff(filter="icmp and src host 10.0.2.7", prn=spoof_pkt)