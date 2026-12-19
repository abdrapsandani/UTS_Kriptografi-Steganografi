
from PIL import Image
import matplotlib.pyplot as plt

# Membuka gambar
gambar_asli = Image.open("gambar_asli.png").convert("RGB")
gambar_stego = Image.open("hasil_steganografi.png").convert("RGB")

# Membuat grafik histogram
plt.figure(figsize=(12, 5))

warna = ["red", "green", "blue"]
nama_kanal = ["Merah (R)", "Hijau (G)", "Biru (B)"]

for i in range(3):
    plt.subplot(1, 3, i + 1)

    plt.hist(
        [p[i] for p in gambar_asli.get_flattened_data()],
        bins=256,
        range=(0, 256),
        alpha=0.5,
        label="Gambar Asli"
    )

    plt.hist(
        [p[i] for p in gambar_stego.get_flattened_data()],
        bins=256,
        range=(0, 256),
        alpha=0.5,
        label="Gambar Steganografi"
    )

    plt.title(nama_kanal[i])
    plt.xlabel("Nilai Piksel")
    plt.ylabel("Frekuensi")
    plt.legend()

plt.tight_layout()
plt.savefig("histogram_perbandingan.png")
plt.show()

print("Analisis histogram berhasil dibuat.")
print("File: histogram_perbandingan.png")
