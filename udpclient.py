import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

message = input("Enter message: ")
client_socket.sendto(message.encode(), ('localhost', 12346))
print("Message sent!")