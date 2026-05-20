import socket
from encryption import decrypt

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("localhost", 9999))
server.listen(1)

print("Server started...")

client_socket, addr = server.accept()

print("Connected:", addr)

while True:
    encrypted_message = client_socket.recv(1024)

    if not encrypted_message:
        break

    print("Encrypted:", encrypted_message)

    decrypted_message = decrypt(encrypted_message)

    print("Decrypted:", decrypted_message)