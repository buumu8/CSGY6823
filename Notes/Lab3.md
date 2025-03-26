# Lab 3: ARP Cache Poisoning

- ARP is a protocol: goal to learn about mac address of the defined destination.
- Gratuitious = Broadcast = Send to everyone
- Gratuitious ARP Reply to tell who you are and let other update their cache table => this doesn't work anymore.
- 4 types of ARP packets
  - Gratuitous ARP Request - normal
  - Gratuitous ARP Reply - doesn't work on modern OS
  - Unicast ARP Request - not normal
  - Unicast ARP Reply - normal
- Works on Switch Layer 2
- On Switch Layer 3 (router and a switch on the same device), ??
- On DNS Cache Poisoning, a mapping between IP and domain name (FQDN),
- MAC Table/ CAM Table
  - Interface Number and MAC address
  - a layer 1 to layer 2 mapping
- ARP Table
  - a layer 2 to layer 3 mapping
  - between mac address and ip address
- DNS and ARP have no protection from cybersecurity attacks

## Task 1

- Try all three types of ARP Cache Poisoning
- ARP Request
  - Ehternet Header (L2)
    - Dst. MAC: ff:ff:ff:ff:ff:ff
    - Src. MAC: aa:aa:aa:aa:aa:aa
  - ARP Header (between L2 and L3)
    - Target MAC: ff:ff:ff:ff:ff:ff
    - Sender MAC: aa:aa:aa:aa:aa:aa
    - Target IP: <the ip we are looking for>
  - Dst./Src. MAC on both Ethernet header and ARP header should be the same; hence, you could exploit them.
- ARP Reply
  - Ehternet Header (L2)
    - Dst. MAC: aa:aa:aa:aa:aa:aa
      <if gratuitous: ff:ff:ff:ff:ff:ff>
    - Src. MAC: bb:bb:bb:bb:bb:bb
  - ARP Header (between L2 and L3)
    - Target MAC: aa:aa:aa:aa:aa:aa
      <if gratuitous: ff:ff:ff:ff:ff:ff>
    - Sender MAC: bb:bb:bb:bb:bb:bb
    - Target IP: <the ip we are looking for which is A's ip>

## ARP Attack Tools

- ettercap

## Task 2 (Telnet)

## Task 3 (Netcat)
