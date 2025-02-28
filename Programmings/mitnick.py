# TCP FLAGS
# "U": URG bit
# "A": ACK bit
# "P": PSH bit
# "R": RST bit
# "S": SYN bit
# "F": FIN bit

tcp = TCP()

# Set the SYN and ACK bits
tcp.flags = "SA"

# Check whether the SYN and ACK are the only bits set
if tcp.flags == "SA":
    pass

# Check wheter the SYN and ACK bits are set
if "S" in tcp.flags and "A" in tcp.flags:
    pass


# SNIFF-AND-SPOOF
x_ip = "10.0.2.6"  # X-Terminal
x_port = 514  # Port Number used by X-terminal

srv_ip = "10.0.2.7"  # The trusted server
srv_port = 1023  # Port number used by the trusted server

# Add 1 t0 the sequence number used in the spoofed SYN
seq_num = 0x1000 + 1


def spoof(pkt):
    global seq_num  # we well update this global variable in the function

    old_ip = pkt[IP]
    old_tcp = pkt[TCP]

    # Print out debugging information
    tcp_len = old_ip.len - old_ip.ihl + 4 - old_tcp.dataofs * 4  # TCP data length
    print(
        f"{old_ip.src}:{old_tcp.sport} => {old_ip.dst}:{old_tcp.dport} Flags={old_tcp.flags} Len={tcp_len}"
    )

    # Construct the IP header of the response
    ip = IP(src=srv_ip, dst=x_ip)

    # Check whether it is a SYN+ACK packet or not;
    # if it is, spoof an ACK packet

    # ... Add code here ...


myFilter = "tcp"  # You need to make the filter more specific
sniff(filter=myFilter, prn=spoof)
