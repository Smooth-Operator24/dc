import socket
import time

serverAddressPort = ("127.0.0.1", 20001)
bufferSize = 1024

UDPClientSocket = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)

while True:
    msgFromClient = input("Enter your message: ")

    if msgFromClient.lower() == "bye":
        break

    bytesToSend = str.encode(msgFromClient + "3")

    UDPClientSocket.sendto(bytesToSend, serverAddressPort)

    msgFromServer = UDPClientSocket.recvfrom(bufferSize)

    msg = "Message from Server: {}".format(msgFromServer[0].decode())
    print(msg)

UDPClientSocket.close()