import socket

HOST = '127.0.0.1'
PORT = 5353

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

domain = input("Enter domain name: ")
client_socket.send(domain.encode())

response = client_socket.recv(1024).decode()
print(response)

client_socket.close()