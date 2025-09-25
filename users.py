import socket

host = "127.0.0.1"
port = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.connect((host, port))
while True:
    msg_users = input("My message: ")
    server.send(msg_users.encode())
    if msg_users.strip() == "":
        print("Users disconnected") 
        break
    msg  = server.recv(1024).decode()
    print(f"messege server: {msg}")
    

server.close()