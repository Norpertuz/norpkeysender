import configparser
import base64
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

config = configparser.ConfigParser()
config.read("config.txt")

key = base64.b64decode(config["ENCRYPTION"]["KEY"])
iv  = base64.b64decode(config["ENCRYPTION"]["iv"])

decryptor = Cipher(algorithms.AES(key), modes.CTR(iv)).decryptor()

with open("klog.enc","rb") as f:
    encrypted = f.read()

decrypted = decryptor.update(encrypted) + decryptor.finalize()

with open("log.txt", "wb") as f:
    f.write(decrypted)

print("Ready. Encrypted file: klog.txt")
