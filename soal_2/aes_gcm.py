from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

# Membuat kunci AES 128-bit secara acak
key = get_random_bytes(16)

# Pesan asli
plaintext = "Dokumen akademik kampus"

# Membuat objek AES dengan mode GCM
cipher = AES.new(key, AES.MODE_GCM)

# Proses enkripsi
ciphertext, tag = cipher.encrypt_and_digest(
    plaintext.encode("utf-8")
)

print("=== PROGRAM AES-128-GCM ===")
print("Plaintext  :", plaintext)
print("Ciphertext :", ciphertext.hex())
print("Nonce      :", cipher.nonce.hex())
print("Tag        :", tag.hex())

# Proses dekripsi dan verifikasi
decipher = AES.new(
    key,
    AES.MODE_GCM,
    nonce=cipher.nonce
)

hasil_dekripsi = decipher.decrypt_and_verify(ciphertext, tag)

print("Dekripsi   :", hasil_dekripsi.decode("utf-8"))
print("Status     : Data berhasil diverifikasi")