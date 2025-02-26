### A UDP Client Program
#!/usr/bin/python3

import socket

IP = "10.0.2.7"
PORT = 9090
data = b"Hello, World!"

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.sendto(data, (IP, PORT))
## A UDP Server Program
#!/usr/bin/python3

import socket

IP = "0.0.0.0"
PORT = 9090

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((IP, PORT))

while True:
    data, (ip, port) = sock.recvfrom(1024)  # read one packet at a time
    print("Sender: {} and Port: {}".format(ip, port))
    print("Received message: {}".format(data))
