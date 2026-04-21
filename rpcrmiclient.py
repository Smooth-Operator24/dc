import socket


def client_program():
    host = socket.gethostname()  # same PC
    port = 5000  # server port

    client_socket = socket.socket()  # create socket
    client_socket.connect((host, port))  # connect to server

    message = input(" -> ")

    while message.lower().strip() != 'bye':
        client_socket.send(message.encode())  # send message

        data = client_socket.recv(1024).decode()  # receive response
        print('Received from server:', data)

        message = input(" -> ")

    client_socket.close()  # close connection


if __name__ == "__main__":
    client_program()