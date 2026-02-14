def vigenere_encrypt(text, key):
    text = text.upper()
    key = key.upper()
    encrypted = ""
    key_index = 0
    for char in text:
        if char.isalpha():
            shift = ord(key[key_index]) - ord('A')
            encrypted += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            key_index = (key_index + 1) % len(key)
        else:
            encrypted += char
    return encrypted

def vigenere_decrypt(ciphertext, key):
    key = key.upper()
    decrypted = ""
    key_index = 0
    for char in ciphertext:
        if char.isalpha():
            shift = ord(key[key_index]) - ord('A')
            decrypted += chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
            key_index = (key_index + 1) % len(key)
        else:
            decrypted += char
    return decrypted

# Приклад використання
text = "THE ARTIST IS THE CREATOR OF BEAUTIFUL THINGS."
key = "CRYPTOGRAPHY"
ciphertext = vigenere_encrypt(text, key)
print("Encrypted:", ciphertext)
print("Decrypted:", vigenere_decrypt(ciphertext, key))


def simple_permutation_encrypt(text, key):
    key_order = sorted(range(len(key)), key=lambda k: key[k])
    encrypted = ""
    for i in range(0, len(text), len(key)):
        block = list(text[i:i+len(key)])
        block_encrypted = [''] * len(block)
        for j, k in enumerate(key_order):
            if j < len(block):
                block_encrypted[k] = block[j]
        encrypted += ''.join(block_encrypted)
    return encrypted

def simple_permutation_decrypt(ciphertext, key):
    key_order = sorted(range(len(key)), key=lambda k: key[k])
    decrypted = ""
    for i in range(0, len(ciphertext), len(key)):
        block = list(ciphertext[i:i+len(key)])
        block_decrypted = [''] * len(block)
        for j, k in enumerate(key_order):
            if j < len(block):
                block_decrypted[j] = block[k]
        decrypted += ''.join(block_decrypted)
    return decrypted

text = "HELLO WORLD"
key = "SECRET"
ciphertext = simple_permutation_encrypt(text, key)
print("Encrypted:", ciphertext)
print("Decrypted:", simple_permutation_decrypt(ciphertext, key))


def table_cipher_encrypt(text, key):
    key_order = sorted(range(len(key)), key=lambda k: key[k])
    rows = [text[i:i+len(key)] for i in range(0, len(text), len(key))]
    for i in range(len(rows[-1]), len(key)):
        rows[-1] += "X"  # Заповнення останнього рядка
    ciphertext = ""
    for k in key_order:
        for row in rows:
            ciphertext += row[k]
    return ciphertext

def table_cipher_decrypt(ciphertext, key):
    key_order = sorted(range(len(key)), key=lambda k: key[k])
    n_cols = len(key)
    n_rows = len(ciphertext) // n_cols
    cols = [''] * n_cols
    index = 0
    for k in key_order:
        cols[k] = ciphertext[index:index+n_rows]
        index += n_rows
    decrypted = ""
    for i in range(n_rows):
        for col in cols:
            decrypted += col[i]
    return decrypted

text = "HELLO WORLD"
key = "MATRIX"
ciphertext = table_cipher_encrypt(text, key)
print("Encrypted:", ciphertext)
print("Decrypted:", table_cipher_decrypt(ciphertext, key))
