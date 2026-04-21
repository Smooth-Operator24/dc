import socket


def server_program():
    # get the hostname
    host = socket.gethostname()
    port = 5000  # port above 1024

    server_socket = socket.socket()  # create socket
    server_socket.bind((host, port))  # bind host and port
    server_socket.listen(2)  # allow 2 clients

    print("Waiting for connection...")
    conn, address = server_socket.accept()  # accept connection
    print("Connection from:", address)

    while True:
        # receive data (max 1024 bytes)
        data = conn.recv(1024).decode()

        if not data:
            break

        print("From connected user:", data)

        response = input(" -> ")
        conn.send(response.encode())

    conn.close()  # close connection after loop


if __name__ == "__main__":
    server_program()