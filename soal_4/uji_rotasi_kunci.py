
import hashlib
import hmac
import secrets
import json
import getpass
import os

NAMA_FILE = "konfigurasi_kunci.json"
ITERASI = 600000

# Meminta password dari pengguna
password = getpass.getpass("Masukkan password: ")

def buat_kunci(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        ITERASI,
        dklen=32
    )

def buat_hmac(kunci, pesan):
    return hmac.new(
        kunci,
        pesan.encode("utf-8"),
        hashlib.sha256
    ).hexdigest()


pesan = "Dokumen akademik kampus"

# Membuat salt pertama
salt_lama = secrets.token_bytes(16)
kunci_lama = buat_kunci(password, salt_lama)
hmac_lama = buat_hmac(kunci_lama, pesan)

# Menyimpan salt dan informasi algoritma, bukan password atau kunci
konfigurasi = {
    "algoritma": "PBKDF2-HMAC-SHA256",
    "iterasi": ITERASI,
    "salt": salt_lama.hex()
}

with open(NAMA_FILE, "w") as file:
    json.dump(konfigurasi, file, indent=4)

print("\n=== PENGUJIAN PENYIMPANAN DAN ROTASI KUNCI ===")

# Membaca kembali salt dari file
with open(NAMA_FILE, "r") as file:
    data = json.load(file)

salt_tersimpan = bytes.fromhex(data["salt"])

# Membentuk kembali kunci dengan password dan salt yang sama
kunci_lama_dibentuk_ulang = buat_kunci(password, salt_tersimpan)
hmac_dibentuk_ulang = buat_hmac(kunci_lama_dibentuk_ulang, pesan)

print("1. Pengujian penyimpanan salt")
print(
    "Verifikasi HMAC:",
    "BERHASIL" if hmac.compare_digest(
        hmac_lama, hmac_dibentuk_ulang
    ) else "GAGAL"
)

# Simulasi rotasi: membuat salt baru dan kunci baru
salt_baru = secrets.token_bytes(16)
kunci_baru = buat_kunci(password, salt_baru)
hmac_baru = buat_hmac(kunci_baru, pesan)

print("\n2. Pengujian rotasi kunci")
print(
    "Kunci baru berbeda:",
    "YA" if kunci_lama != kunci_baru else "TIDAK"
)
print(
    "HMAC setelah rotasi:",
    "BERHASIL DIPERBARUI" if hmac_baru != hmac_lama else "TIDAK BERUBAH"
)

# Memperbarui konfigurasi dengan salt baru
konfigurasi["salt"] = salt_baru.hex()

with open(NAMA_FILE, "w") as file:
    json.dump(konfigurasi, file, indent=4)

print("\n3. Penyimpanan konfigurasi baru")
print("File konfigurasi:", NAMA_FILE)
print("Password disimpan: TIDAK")
print("Kunci rahasia disimpan: TIDAK")
print("Status: ROTASI SELESAI")
