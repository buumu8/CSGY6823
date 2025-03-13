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
    - Improperly formatted request (such as sent dns packet to snmp port)

    ICMP destination unreachable are limit

    - Windows: 2 times/sec
    - Linux: 1 time/sec
    - If you send two UDP packets to two closed ports at the same time, only the first one will response. The second response is dropped

    That's why UDP port is limit to 1 port per second (about 18h to scan all 65000 ports)
    You pick a high UDP port because, it has rarely been scanned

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

  - Stateless Firewall inspector
  - only works on stateless firewalls
  - to find out what outgoing ports are open?
  - when server receives unsolicited ACK packet, it usually replies back with RST packet
  - to determine Firewall
  - RST => Open | Closed
  - Unreachable => Filtered

- FTP Bounce Scan
  Scan by using another FTP server

- IDLE Scan
  Use instant bystander to scan other

### Firewalk

implement traceroute using any application protocaol to bypass firewall

### ZAP, Burp Proxie

to intercept web traffic and manipulate website

## Lesson 3 Exploitation

### Ingress Filtering

- to stop IP spoofing
- Filter when something enters a network

### Egress Filtering

- Filter when something leaves a network
- Almost nobody does this
- Upstream ISP use BGP to communicate which subnet they have
- Filter ingree all the subnet that BGP said belongs to them
- Only in backbone (tier1) ISP

### DoS

pretty much based on UDP

- Land: send spoofed packet with same source and destination address/port
- Ping of Death: oversized packet
- Jolt2: sends a stream of fragments but none of them are 0 (have offset of 0 => first packet)
- Teardrop/Newtear, Bonk, Syndrop
- Synflood
  - methods to mitigate
    - connection cache
    - SYN cookies
- DNS Amplification/Reflection attack
  - DNS Server can be used as a bot
  - Use txt Record (normally 60-80 bytes)
  - a large number of responses with size up to 512 bytes sent to a victim
  - response size is a lot bigger than that of request
- NTP Reflection attack
  - request size 48 bytes
  - response size upto 48,000 bytes

### DNS

Local Primary <> Root / TLD / Network Primary

#### DNS Cache poisoning

- Step 5 has larger impact than step 7
- Only accepts the first response
- The attacker must response back much faster than the real DNS server
- It must spoof the real DNS Server's IP Address
- It must use the same Transaction ID & port number from the DNS packet
- If the attacker in the same network, the process is really easy.
- It the attacker not in the same network, the process is really challenging. (Kaminsky)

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

## Lesson 4 Installation, Command+Control, Actions on objectives

- Trojan: NetBus
- Rootkits: a piece of software that tries to evade forencics
  - user mode
  - kernel mode: more control
- Steganography
  - Try to sneak deta out of the network
- Covert Channel
  - TLS: covert http inside https
  - Include tunneling protocol i.e. SSH, GRE (is blocked everywhere), IPSEC (VPN)
  - Cover_tcp: send hidden data inside TCP/IP
    - IP ID method - a random 16 bit number in the IP header, used for reassembling fragmented packets.
    - Sequence Number Method (32 bits)
    - ACK Number Method: sender send packet to innocent bystander, it then forward packet to the recipient.
  - Loki2: used to covert data in ICMP (has less space than TCP)
  - we can hide data in TCP flags, checksum, Source Port etc.

## Lesson 5 Cryptography

- is the process of converting plaintext into ciphertext.
- an algorithm (open) and a key (secret)
- cryptanalysis is a study of the process to break encryption algorithms

### Language of Cryptography

- m = plaintext
- K_A(m) is cipherteext encrypted with key K_A
- m = K_B(K_A(m))

### Ceasar's Cipher

-Cyberchef (ROT13)

Left Shift 3 (-3)

- A -> X
- B -> Y
- C -> Z

### Poly-alphabetic Encryption: Vigenère

- key changes everytime you encrypted it

### Vernam - Perfect Substitution Cipher

- never use it again

### Types of Cryptography

- Public Key Cryptography (2 keys)
- Symmetric key cryptography (same key)
  - challenge: how to exchange the key
  - Stream Ciphers
  - Block Ciphers e.g. AES (128 bits)
  - DES -> AES
- Hash functions (one time function)
  - result is 128 bits

### Confusion and Diffuction

- How hard it takes to decrypt the key
- confusion: Changes in the key should affect many parts in the ciphertext
- diffusion: changes one bit of the key, the whole ciphertext changes

### Block Ciphers

- Substitution table is not secret. It is kind of like a one way function
- you can have repetitive blocks
- to prevent: Cipher Block Chaining (CBC)
- so that even if input is the same the output is different
- Initialization Vector (IV)

### CBC

- CT1 = Encrypt(IV ^ PT) ; ^ is XOR
- CT2 = Encrypt(PT2 ^ CT1)
- CT3 = Encrypt(PT3 ^ CT2)

### Modular Arithmetic

- (a+b)%n = [(a%n) + (b%n)]%n
- (a-b)%n = [(a%n) - (b%n)]%n
- (a*b)%n = [(a%n) * (b%n)]%n
- (a*b*c)%n = [(a%n) * (b%n) * (c%n)]%n

### RSA

- two very large prime numbers p,q (1024 bits each)
- n = p\*q
- phi = (p-1)(q-1)
- 1 < e < phi and e and phi is relaytively prime
- d such that ed - 1 is divisible by phi (in other words: ed mod phi = 1)
- slow

### Session Keys (Diffie-Hellman)

- allows two entities to agree on shared key.
- But does not provide encryption
- n is a large prime
- g is a number less than n
- n and g are made public
-
