import socket

HOST = '127.0.0.1'
PORT = 5353

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)

print("DNS Server is running...")
print("Waiting for client connection...")

while True:
    conn, addr = server_socket.accept()
    print(f"Connected by {addr}")
    data = conn.recv(1024).decode()
    print(f"Received domain: {data}")

    # Simple DNS Table
    dns_table = {
        "www.google.com": "142.250.190.4",
        "www.youtube.com": "142.250.190.14",
        "www.facebook.com": "157.240.1.35"
    }

    ip = dns_table.get(data, "Domain Not Found")
    conn.send(f"IP Address: {ip}".encode())
    print(f"Response sent: {ip}")
    conn.close()