import socket

def server() :
    host = "127.0.0.1"
    port = 5000

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(host, port)

    server.listen(5)
    conn, addr = server.accept()

    print(f"Connected by {addr}")

    user = conn.recv(1024).decode()
    conn.send()

    conn.close()
    


        

        




