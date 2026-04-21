import itertools


class LoadBalancer:
    def __init__(self, servers):   # properly indented
        self.servers = itertools.cycle(servers)

    def get_server(self):
        return next(self.servers)


if __name__ == "__main__":
    servers = ['server1', 'server2', 'server3']
    lb = LoadBalancer(servers)

    # simulate 10 requests
    for i in range(10):
        server = lb.get_server()
        print(f"Request {i} handled by {server}")