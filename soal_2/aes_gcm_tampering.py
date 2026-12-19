
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

# Membuat kunci AES 128-bit secara acak
key = get_random_bytes(16)

# Pesan asli
plaintext = "Dokumen akademik kampus"

# Membuat objek AES-GCM
cipher = AES.new(key, AES.MODE_GCM)

# Proses enkripsi
ciphertext, tag = cipher.encrypt_and_digest(
    plaintext.encode("utf-8")
)

print("=== PENGUJIAN TAMPERING AES-128-GCM ===")
print("Plaintext asli :", plaintext)
print("Ciphertext asli:", ciphertext.hex())

# Mengubah satu byte ciphertext
ciphertext_diubah = bytearray(ciphertext)
ciphertext_diubah[0] ^= 1

print("Ciphertext diubah:", bytes(ciphertext_diubah).hex())

# Mencoba dekripsi ciphertext yang telah diubah
decipher = AES.new(
    key,
    AES.MODE_GCM,
    nonce=cipher.nonce
)

try:
    hasil = decipher.decrypt_and_verify(
        bytes(ciphertext_diubah),
        tag
    )

    print("Hasil dekripsi:", hasil.decode("utf-8"))
    print("Status: Data berhasil diverifikasi")

except ValueError:
    print("Status: VERIFIKASI GAGAL!")
    print("Peringatan: Data terdeteksi telah diubah.")
