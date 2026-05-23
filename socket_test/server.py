import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
ip = "127.0.0.1"
port = 9111
s.bind((ip, port))

s.listen()

client, addr = s.accept()

print(f"Connection with {addr} is successful")

while True:
    data = input("Enter a message: ")
    client.sendall(str.encode(data))
    msg = client.recv(1024).decode()
    if not msg:
        break
    print(f"CLIENT MESSAGE:{msg}")         
client.close()
print(f"Connection with addr {addr} closed")

