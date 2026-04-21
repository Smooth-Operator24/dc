import socket


def get_ip_address(url):
    try:
        ip = socket.gethostbyname(url)
        print("URL:", url)
        print("IP:", ip)
    except Exception:
        print("Unable to get hostname and IP")


if __name__ == "__main__":
    get_ip_address("www.ltce.in")