
import hashlib
import hmac
import secrets
import getpass

# Meminta password
password = getpass.getpass("Masukkan password: ")

# Membuat salt acak
salt = secrets.token_bytes(16)

# Membentuk kunci menggunakan PBKDF2
kunci = hashlib.pbkdf2_hmac(
    "sha256",
    password.encode("utf-8"),
    salt,
    600000,
    dklen=32
)

# Pesan asli
pesan_asli = "Dokumen akademik kampus"

# Membuat HMAC untuk pesan asli
hmac_asli = hmac.new(
    kunci,
    pesan_asli.encode("utf-8"),
    hashlib.sha256
).digest()

# Mengubah isi pesan
pesan_diubah = "Dokumen akademik palsu"

# Membuat HMAC dari pesan yang sudah diubah
hmac_perubahan = hmac.new(
    kunci,
    pesan_diubah.encode("utf-8"),
    hashlib.sha256
).digest()

# Memverifikasi kedua pesan menggunakan HMAC asli
verifikasi_asli = hmac.compare_digest(
    hmac_asli,
    hmac.new(kunci, pesan_asli.encode("utf-8"), hashlib.sha256).digest()
)

verifikasi_perubahan = hmac.compare_digest(
    hmac_asli,
    hmac.new(kunci, pesan_diubah.encode("utf-8"), hashlib.sha256).digest()
)

print("\n=== PENGUJIAN TAMPERING HMAC ===")
print("Pesan asli     :", pesan_asli)
print("Verifikasi asli:", "BERHASIL" if verifikasi_asli else "GAGAL")

print("\nPesan diubah     :", pesan_diubah)
print("Verifikasi pesan:", "BERHASIL" if verifikasi_perubahan else "GAGAL")

if verifikasi_asli and not verifikasi_perubahan:
    print("\nKesimpulan: Perubahan pesan berhasil dideteksi!")
