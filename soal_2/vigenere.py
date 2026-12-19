def vigenere_encrypt(plaintext, key):
    hasil = ""
    key = key.upper()
    index_key = 0

    for huruf in plaintext:
        if huruf.isalpha():
            geser = ord(key[index_key % len(key)]) - ord('A')

            if huruf.isupper():
                hasil += chr((ord(huruf) - 65 + geser) % 26 + 65)
            else:
                hasil += chr((ord(huruf) - 97 + geser) % 26 + 97)

            index_key += 1
        else:
            hasil += huruf

    return hasil


def vigenere_decrypt(ciphertext, key):
    hasil = ""
    key = key.upper()
    index_key = 0

    for huruf in ciphertext:
        if huruf.isalpha():
            geser = ord(key[index_key % len(key)]) - ord('A')

            if huruf.isupper():
                hasil += chr((ord(huruf) - 65 - geser) % 26 + 65)
            else:
                hasil += chr((ord(huruf) - 97 - geser) % 26 + 97)

            index_key += 1
        else:
            hasil += huruf

    return hasil


pesan = "DOKUMEN KAMPUS"
kunci = "RAHASIA"

ciphertext = vigenere_encrypt(pesan, kunci)
plaintext = vigenere_decrypt(ciphertext, kunci)

print("=== PROGRAM VIGENERE CIPHER ===")
print("Plaintext  :", pesan)
print("Kunci      :", kunci)
print("Ciphertext :", ciphertext)
print("Dekripsi   :", plaintext)
