import socket
import threading
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import base64


KEY = b'MySecretKey12345'  


def encrypt(msg):
    cipher = AES.new(KEY, AES.MODE_CBC)
    ct = cipher.encrypt(pad(msg.encode(), AES.block_size))
    return base64.b64encode(cipher.iv + ct).decode()

 
def decrypt(enc):
    raw = base64.b64decode(enc)
    iv = raw[:16]
    ct = raw[16:]
    cipher = AES.new(KEY, AES.MODE_CBC, iv)
    return unpad(cipher.decrypt(ct), AES.block_size).decode()

clients = []  
def handle_client(conn, addr):
    print(f" {addr} connected!")
    while True:
        try:
            data = conn.recv(1024).decode()
            if not data:
                break
            msg = decrypt(data)  
            print(f"h [{addr}] says: {msg}")
            for c in clients:
                if c != conn:
                    c.send(encrypt(msg).encode()) 
        except:
            break
    clients.remove(conn)
    conn.close()
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('0.0.0.0', 9998))
server.listen(5)
print("🚀 The server is running and listening on port 9999...")

while True:
    conn, addr = server.accept()
    clients.append(conn)
    threading.Thread(target=handle_client, args=(conn, addr)).start()