# Norpkeysender
Educational keylogger with automatic log uploading to a remote server and AES-256-CTR data encryption.

## Features
- Captures keyboard input in real time
- Encrypts keystrokes with AES-256-CTR before sending
- Streams encrypted data to a remote server via SSH (`cat >> file`)
- No local files written — everything goes straight to the remote host
- Press **F12** to stop
- Each session creates a new encrypted file on the server

## Legal notice
This tool is for **educational and personal use only**.
Using it to monitor others without their consent is **illegal** and the author takes **no responsibility** for any misuse.

## Requirements
- Python 3.8+
- SSH access to a remote server with credentials stored in the `config.txt` file.
- Key and IV generated once (also stored in the `config.txt` file.

## Python requirements
- paramiko>=3.0.0
- pynput>=1.7.0
- cryptography>=41.0.0
- pyfiglet>=0.8.0

## Configuration
This program does **not** include a `config.txt` file.
You must create it yourself in the same directory as `norpkey.py`.

Create a file named `config.txt` with the following content:

```ini
[SSH]
remote_file = /home/user/logs/klog.enc
host = 1.2.3.4
username = user
password = your_password

[ENCRYPTION]
KEY = <base64 key>
iv  = <base64 iv>


