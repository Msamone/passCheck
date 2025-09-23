import socket

def server() :
    host = "127.0.0.1"
    port = 5000

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(host, port)

    server.listen(5)
    conn, addr = server.accept()
    print(f"Client connected on server: {addr}")
    Clients = []
    def send_msg():
        

        




