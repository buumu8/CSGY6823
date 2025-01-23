# Packet Sending
import socket

IP = "127.0.0.1"
PORT = 9090
data = b"Hello, World!"

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.sendto(data, (IP, PORT))

# nc -luv 9090


# Packet Receiving
import socket

IP = "0.0.0.0"
PORT = 9090

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((IP, PORT))

while True:
    data, (ip, port) = sock.recvfrom(1024)
    print("Sender: {} and Port {}".format(ip, port))
    print("Received message: {}".format(data))
