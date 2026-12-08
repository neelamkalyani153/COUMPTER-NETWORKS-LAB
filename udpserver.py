import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind(('localhost', 12346))

print("UDP Server is waiting...")

while True:
    data, address = server_socket.recvfrom(1024)
    print(f"Client: {data.decode()}")
    print(f"Client Address: {address}")