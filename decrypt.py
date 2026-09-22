import configparser
import base64
from pathlib import Path
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

config = configparser.ConfigParser()
config.read("config.txt")

key = base64.b64decode(config["ENCRYPTION"]["KEY"])
iv  = base64.b64decode(config["ENCRYPTION"]["iv"])

folder = Path(".")

for enc_path in folder.glob("*.enc"):
    #New decryptor for each file is necessary !
    decryptor = Cipher(algorithms.AES(key), modes.CTR(iv)).decryptor()

    with open(enc_path, "rb") as f:
        encrypted = f.read()

    decrypted = decryptor.update(encrypted) + decryptor.finalize()

    out_path = enc_path.with_suffix(".txt")

    with open(out_path, "wb") as f:
        f.write(decrypted)

    print(f"Decrypted: {enc_path.name} -> {out_path.name}")

print("Done.")
