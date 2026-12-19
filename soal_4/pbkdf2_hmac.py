
import hashlib
import hmac
import secrets
import getpass

# Meminta password tanpa menampilkannya di terminal
password = getpass.getpass("Masukkan password: ")

# Membuat salt acak
salt = secrets.token_bytes(16)

# Menghasilkan kunci menggunakan PBKDF2-HMAC-SHA256
kunci = hashlib.pbkdf2_hmac(
    "sha256",
    password.encode("utf-8"),
    salt,
    600000,
    dklen=32
)

# Pesan yang akan diamankan
pesan = "Dokumen akademik kampus"

# Membuat HMAC-SHA-256
kode_hmac = hmac.new(
    kunci,
    pesan.encode("utf-8"),
    hashlib.sha256
).hexdigest()

# Memeriksa keaslian pesan
verifikasi = hmac.compare_digest(
    kode_hmac,
    hmac.new(
        kunci,
        pesan.encode("utf-8"),
        hashlib.sha256
    ).hexdigest()
)

print("\n=== PENGUJIAN PBKDF2 DAN HMAC-SHA-256 ===")
print("Pesan       :", pesan)
print("Salt        :", salt.hex())
print("Panjang kunci:", len(kunci) * 8, "bit")
print("HMAC        :", kode_hmac)
print("Verifikasi  :", "BERHASIL" if verifikasi else "GAGAL")
