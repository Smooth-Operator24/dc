import socket

localIP = "127.0.0.1"
localPort = 20001
bufferSize = 1024

# Create a datagram socket
UDPServerSocket = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)

# Bind to address and IP
UDPServerSocket.bind((localIP, localPort))

print("UDP server up and listening")

# Listen for incoming datagrams
while True:
    bytesAddressPair = UDPServerSocket.recvfrom(bufferSize)

    message = bytesAddressPair[0]
    address = bytesAddressPair[1]

    m = message.decode()

    # Extract client ID (last character)
    if len(m) > 1:
        client_id = m[-1]
        actual_msg = m[:-1]
    else:
        client_id = "?"
        actual_msg = m

    clientMsg = f"Message from Client {client_id}: {actual_msg}"
    clientIP = "Client IP Address: {}".format(address)

    print(clientMsg)
    # print(clientIP)

    msgFromServer = input(f"Enter your message for client {client_id}: ")
    bytesToSend = msgFromServer.encode()

    # Send reply to client
    UDPServerSocket.sendto(bytesToSend, address)