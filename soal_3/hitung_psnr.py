
from PIL import Image
import math

# Membuka gambar asli dan gambar hasil steganografi
gambar_asli = Image.open("gambar_asli.png").convert("RGB")
gambar_hasil = Image.open("hasil_steganografi.png").convert("RGB")

# Memastikan ukuran gambar sama
if gambar_asli.size != gambar_hasil.size:
    raise ValueError("Ukuran kedua gambar harus sama.")

piksel_asli = list(gambar_asli.get_flattened_data())
piksel_hasil = list(gambar_hasil.get_flattened_data())

# Menghitung Mean Squared Error (MSE)
total = 0
jumlah = 0

for p1, p2 in zip(piksel_asli, piksel_hasil):
    for nilai1, nilai2 in zip(p1, p2):
        total += (nilai1 - nilai2) ** 2
        jumlah += 1

mse = total / jumlah

# Menghitung PSNR
if mse == 0:
    psnr = float("inf")
else:
    psnr = 10 * math.log10((255 ** 2) / mse)

print("=== PENGUJIAN KUALITAS GAMBAR ===")
print("Gambar asli  :", "gambar_asli.png")
print("Gambar hasil :", "hasil_steganografi.png")
print("Nilai MSE    :", mse)
print("Nilai PSNR   :", psnr, "dB")
