import threading
import time
import socket
clients = []
lock = threading.Lock()
def broadcast(message, sender_socket=None):
    with lock:
        for client in clients:
            if client != sender_socket: 
                try:
                    client.send(message)
                except:
                    if client in clients:
                        clients.remove(client)
def server(clients_socket, client_addr):
    print(f'подключился клиент {client_addr}')
    welcome = f"Добро пожаловать в чат, {client_addr}!".encode('utf-8')
    clients_socket.send(welcome)
    broadcast(f"Клиент {client_addr} присоединился к чату!".encode('utf-8'), clients_socket)
    while True:
        message = clients_socket.recv(1024)
        if not message:
            break
        message_decode = message.decode('utf-8')
        print(f'клиент {client_addr} отправил сообщение: {message_decode}')
        broadcast(message, clients_socket)
    with lock:
        if clients_socket in clients:
            clients.remove(clients_socket)
    clients_socket.close()
    print(f"Клиент {client_addr} отключился")
    broadcast(f"Клиент {client_addr} покинул чат!".encode('utf-8'))

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind(('127.0.0.1', 5001))
server_socket.listen()
print('Сервер ждет подключения') 
while True:
    client_socket, client_addr = server_socket.accept()
    with lock:
        clients.append(client_socket)
    t = threading.Thread(target=server, args=(client_socket, client_addr), daemon=True)
    t.start()