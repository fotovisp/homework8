from socket import socket, AF_INET, SOCK_STREAM
from threading import  Thread

status = True

def start_server():
    server_socket = socket(AF_INET, SOCK_STREAM)
    server_socket.bind(('127.0.0.1', 9000))
    server_socket.listen(5)
    print("Server Start")
    while True:
        if status == True:
            client_socket, addr = server_socket.accept()
            print(f"Accepted connection from {addr}")
            request = client_socket.recv(1024).decode()
            print(f"client message:\n\t{request}")
            client_socket.close()
        elif status == False:
            break
    server_socket.close()


def client_thread():
    client = socket(AF_INET, SOCK_STREAM)
    while True:
        if status:
            client_message = input("Enter your message:\n")
            data = client_message.encode('utf-8')
            client.connect(('127.0.0.1', 9000))
            client.send(data)
        elif status == False:
            break
    client.close()


def main():
    thread_main = Thread(target=start_server)
    thread_main.start()

    client_thread()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        status = False
        print("Exiting...")