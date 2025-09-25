import socket

host = "127.0.0.1"
port = 5000

print("Hello this server")
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host, port))

server.listen(5)
print("Server waite connecting..")
conn, addr = server.accept()
print(f"Connected by {addr}")

while True:
    user_msg = conn.recv(1024).decode()
    print(f"Messege of user: {user_msg}")
    
    server_msg = input("Server message: ")
    if server_msg.strip() == "":
        print("Server disconnected")
        break

    conn.send(server_msg.encode())


    

conn.close()
server.close()


    


        

        




