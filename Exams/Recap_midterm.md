# MIDTERM (L1-5)

## Lesson 1

- Risk: consists of something of value which may lose value if a negative event occurs.
- Threat: any potential occurence, malicious that can have an adverse effect on the assets and resources associated with the system
- Vulnerability: some characteristic that makes it possible for a threat to occur
- Exploit involves exploitation of some vulnerability in order to cause an existing threat to occur.

### Risk Assessment

- Asset Value
- SLE: Single Loss Expectancy: Asset Value x Exposure Factor
- ARO: Annualized Rate of Occurrence
- ALE: Annualized Loss Expectancy

### Risk Matrix (Likelihoood-Consequences)

## Lesson 2

### Cyber Kill Chain

1. Reconnaissance
2. Weaponsization
3. Delivery
4. Exploitation
5. Installation
6. Command & Control (C2)
7. Actions on objectives

### DNS Zone Transfer

a vulnerability that allow someone to get all the information of DNS Server

Used to use for backup of a DNS Server.

By default, this option is off.

use `dig` on Linux to find DNS

### Brute Force Forward DNS Attack

Attacker try brute force whether they havee DNS name or not.

### What we can do about it?

#### Split DNS

one internal DNS and one external DNS

### War Dialing

A host have over 65000 TCP ports and 65000 UDP ports

### TCP Control Bits

- SYN: Synchronize
- ACK: Acknowledgement
- FIN: End a connection
- RESET: Tear down a connection
- URG: Urgent data is included
- PUSH: Data should be pushed through the TCP stack

### NMAP

- TCP Port Scan

  - TCP SYN/ACK => Port is open
  - TCP RST = > Port is closed
  - ICMP destination unreachable:
    - Route is not found
    - Host does not exist
    - Rejected by firewall
  - No response => Reject vs. Drop
    - Route is not found
    - Host does not exist
    - Drop by a firewall

- Reject vs DROP

  - REJECT
    - Firewall is being nice, is sending a ICMP destination unreachable
  - DROP
    - The packet is being sent to the bit bucket
    - Firewall is not responding at all

- UDP Port Scan

  - Open: No response or Response
  - Closed: Unreachable
  - Filtered: No response (packet dropped)
    - Firewall is blocking port
    - Improperly formatted request

- TCP SYN Scan: Only send SYN (Nmap has elevated privilage, can write directly to the network)
- TCP Connect Scan: Full open and close connection (No admin right, must use OS API(sockets) to open/close ports)

  - SYN -> SYN/ACK -> ACK ==== FIN -> FIN/ACK -> ACK

- TCP FIN Scan: an unsolicited FIN packet
  - sends a FIN
- TCP NULL Scan:
  - no flag sent at all, suppose to get RST back
- TCP Xmas Scan:
  - FIN+URG+PSH at the same time
- TCP ACK Scan: only ACK flag can get through Firewall
  - only works on stateless firewalls
  - to find out what outgoing ports are open?
  - when server receives unsolicited ACK packet, it usually replies back with RST packet
  - to determine Firewall
  - RST => Open | Closed
  - Unreachable => Filtered

## Lesson 3

### Metasploit

- Vulnerability Scanner
  - Nessus Scan
- Exploitation Tools
  - Immunity Canvas: Metasploit w/ GUI
  - Metasploit
    - Framework: Directory Structure

#### Metasploit Terms

- Vulnerability: Weakness in a system which allows an attacker to reduce the systems security posture
- Exploit: Code which allows an attacker to take advantage of the vulnerability in the system
- Payload: A code that is delivereed by the exploit. This is the code which actually runs on the system. => **Meterpreter**
  - Inline: A payload that goes with the exploit. Typically small
  - Staged: More than one of code sending at the same time
  - Reverse\*: The payload purpose is to connect back to you.
  - Meterpreter: Powerful command line
- Encoders: Way to obfuscate the payload code so that antivirus and IDS won't detect
- Auxiliary Module: Other parts of Metasploit that aid in exploitation such as scannres

#### Metasploit Interfaces

- MSFCONSOLE
  - `show options`
  - `show payloads`
  - `SET payload windows/meterpreter`

## Lesson 4

## Lesson 5
