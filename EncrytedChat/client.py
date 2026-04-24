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

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 9999))
print("Server is connected!")

def receive():
    while True:
        try:
            data = client.recv(1024).decode()
            print(f"\n Friend: {decrypt(data)}")
        except:
            break

threading.Thread(target=receive, daemon=True).start()

print("💬 start the chat\n")
while True:
    msg = input("You: ")
    encrypted = encrypt(msg)
    print(f" Encrypted (connected to the Network): {encrypted[:30]}...")
    client.send(encrypted.encode())