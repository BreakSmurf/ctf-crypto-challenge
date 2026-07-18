#!/usr/bin/env python3
"""
Скрипт автора челленджа (не часть того, что получает решающий).
Генерирует challenge/output.txt из секретного FLAG и секретного однобайтового
XOR-ключа. Решающий видит только challenge/README.md (описание схемы шифрования
БЕЗ значения ключа) и challenge/output.txt.
"""

import base64

FLAG = "FLAG{x0r_bru73_f0rc3_1s_ea5y}"
SECRET_KEY = 0x7F  # известен только автору челленджа


def encrypt(plaintext: str, key: int) -> str:
    xored = bytes(b ^ key for b in plaintext.encode())
    b64 = base64.b64encode(xored).decode()
    return b64[::-1]  # доп. слой: разворот строки


if __name__ == "__main__":
    ciphertext = encrypt(FLAG, SECRET_KEY)
    with open("challenge/output.txt", "w", encoding="utf-8") as f:
        f.write(ciphertext)
    print(f"[*] Флаг зашифрован, записан в challenge/output.txt")
    print(f"[*] (только для автора) key=0x{SECRET_KEY:02x}, flag={FLAG}")
