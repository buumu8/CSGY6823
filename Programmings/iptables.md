# IPTABLES

## Tables

- Filter: for packet filtering
- Nat: to modify source/ destination addresses
- Mangle: for packet content modification

## Chains

- PREROUTING {nat, mangle}
- INPUT {all}
- FORWARD {filter, mangle}
- OUTPUT {all}
- POSTROUTING {nat, mangle}

## Format

`iptables [-t filter] -A INPUT <rule> -j <target>`

- -t specify a table
- -A specify a chain
- <rule> matching
- -j specify action

### layer 2

- -i interface (incoming)
- -o interface (outgoing)

### layer 3

- -s source IP (/mask)
- -d destination IP (/mask)

### layer 4

`-p protocol [protocol specific rule]`

- -p tcp --dport 22
- -p icmp --icmp-type echo-request

`iptables -p tcp -h`

- --tcp-flags mask comp
  match when TCP flags and mask == comp
- --syn
  match when only SYN flag set
- --source-port port[:port]
  match source port(s)
- --destination-port port[:port]
  match destination port(s)
- --tcp-option number
  match if TCP option set

### Match Extension

- -m match [module specific rule]
- -m owner --uid-ower bob

`iptables -m owner -h`

### Target

- ACCEPT
- REJECT
- DROP (without telling anything)
- LOG
- Target Extension (e.g. SNAT, TOS, TTL)
  `iptables -j SNAT -h`

## Block IP

`sudo iptables -A INPUT -s 192.168.30.6 -d 192.168.1.0/24 -j DROP`

## Open TCP ports 22 and 80

`sudo iptables -A INPUT -p tcp --dport 22 -j ACCEPT`

`sudo iptables -A INPUT -p tcp --dport 80 -j ACCEPT`

## Allow all outgoing TCP traffic

`sudo iptables -A OUTPUT -p tcp -j ACCEPT`

## List/Delete Rules with Numbers

`sudo iptables -t nat -L`

`sudo iptables -t nat -F`

## List/Delete Rules with Numbers

`sudo iptables -L --line-numers`

`sudo iptables -D INPUT 2`

## Network Address Translator (NAT)

### Source NAT (modify the source IP address)

- Modify Source IP: Source NAT (SNAT)

  - `sudo iptables -t nat -A POSTROUTING -o enp0s3 -j SNAT --to-source 10.0.2.7`
  - `sudo sysctl net.ipv4.ip_forward=1`

- IP Masquerading and NAT

  - `sudo iptables -t nat -A POSTROUTING -o enp0s3 -j MASQUERADE`

- Getting help
  - `iptables -j MASQUERADE -h`
  - `iptables -j SNAT -h`

### Destination NAT (modify the destination IP address)

- DNAT: Port Forwarding

  - `sudo iptables -t nat -A PREROUTING -p tcp --dport 8000 -j DNAT --to-destination 192.168.60.5:23`

- DNAT: Load Balancing

  - `sudo iptables -t nat -A PREROUTING -p tcp --dport 8000 -m statistic --mode random --probability .50 -j DNAT --to-destination 192.168.60.5:9001`

  - `sudo iptables -t nat -A PREROUTING -p tcp --dport 8000 -m statistic --mode random --probability .50 -j DNAT --to-destination 192.168.60.5:9002`

- Use a different policy

  - `sudo iptables -t nat -A PREROUTING -p tcp --dport 8000 -m statistic --mode nth --every 2 --packet 0 -j DNAT --to-destination 192.168.60.5:9001`
  - `sudo iptables -t nat -A PREROUTING -p tcp --dport 8000 -m statistic --mode nth --every 2 --packet 1 -j DNAT --to-destination 192.168.60.5:9002`

## Extensions

### Match Extensions

- The limit module
  - `sudo iptables -A INPUT -p icmp -m limit --limit 10/min --limit-burst 5 -j ACCEPT`
  - `sudo iptables -A INPUT -p icmp -j DROP`
  - `sudo iptables -m limit -h`
- The owner module
  - `sudo iptables -A OUTPUT -m owner --uid-owner bob -j DROP *`
  - `iptables -m owner -h`

### Target Extensions
