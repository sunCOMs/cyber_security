import socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

s.connect(("127.0.0.1", 9111))

while True:
    msg = s.recv(1024).decode()
    if not msg:
        break
    print(f"Server:{msg}")
    data = input("Enter your messqage:")
    s.sendall(str.encode(data))
s.close()
print(f"Connection with server closed")