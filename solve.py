#!/usr/bin/env python3
"""
Решение challenge/output.txt.

Известная схема (из challenge/README.md): flag -> XOR(key) -> Base64 -> reverse(string).
Ключ неизвестен, но известен формат флага (FLAG{...}) — этого достаточно, чтобы
перебрать все 256 однобайтовых ключей и найти тот, который даёт печатаемый текст
с нужным префиксом (classic known-plaintext / crib-dragging приём).
"""

import base64

FLAG_PREFIX = "FLAG{"


def solve(ciphertext: str):
    reversed_b64 = ciphertext.strip()[::-1]
    raw = base64.b64decode(reversed_b64)

    for key in range(256):
        candidate = bytes(b ^ key for b in raw)
        try:
            text = candidate.decode("ascii")
        except UnicodeDecodeError:
            continue
        if text.startswith(FLAG_PREFIX):
            return key, text

    return None, None


if __name__ == "__main__":
    with open("challenge/output.txt", encoding="utf-8") as f:
        ciphertext = f.read()

    key, flag = solve(ciphertext)
    if flag:
        print(f"[+] Найден ключ: 0x{key:02x}")
        print(f"[+] Флаг: {flag}")
    else:
        print("[-] Флаг не найден — проверь схему шифрования.")
