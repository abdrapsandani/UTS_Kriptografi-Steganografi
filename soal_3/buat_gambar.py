
from PIL import Image, ImageDraw

# Membuat gambar RGB berukuran 500 x 500 piksel
gambar = Image.new("RGB", (500, 500), color="white")
draw = ImageDraw.Draw(gambar)

# Membuat latar belakang berwarna
draw.rectangle((0, 0, 500, 500), fill=(135, 206, 235))

# Membuat bentuk matahari
draw.ellipse((350, 50, 430, 130), fill=(255, 220, 0))

# Membuat bentuk gunung
draw.polygon(
    [(0, 400), (150, 180), (300, 400)],
    fill=(40, 130, 60)
)

draw.polygon(
    [(180, 400), (350, 200), (500, 400)],
    fill=(30, 100, 50)
)

# Membuat tanah
draw.rectangle((0, 400, 500, 500), fill=(80, 160, 70))

# Menyimpan gambar
gambar.save("gambar_asli.png")

print("Gambar sampel berhasil dibuat!")
print("Nama file: gambar_asli.png")
print("Ukuran: 500 x 500 piksel")
