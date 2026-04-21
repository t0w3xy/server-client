import socket
import threading
import sys 
def send_messages(client_socket):
    while True:
        try:
            message = input('Введите сообщение: ')
            if message.lower() == '/quit': 
                print("Отключение от чата...")
                client_socket.close()
                break
            client_socket.send(message.encode('utf-8'))
        except:
            print("Ошибка отправки, соединение потеряно")
            break
def receive_messages(client_socket):
    while True:
        try:
            data = client_socket.recv(1024)
            if not data:
                print('\nСоединение с сервером потеряно')
                break
            print(f'\n{data.decode("utf-8")}')
            print('Введите сообщение: ', end='', flush=True) 
        except:
            print('\nОшибка приема сообщения')
            break
    print("Завершение работы клиента...")
    sys.exit(0)
try:
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('127.0.0.1', 5001))
    print("Подключено к чату! Для выхода введите /quit")
except ConnectionRefusedError:
    print("Ошибка: сервер не запущен")
    sys.exit(1)
receive_thread = threading.Thread(target=receive_messages, args=(client_socket,))
receive_thread.daemon = True 
receive_thread.start()
send_messages(client_socket) 