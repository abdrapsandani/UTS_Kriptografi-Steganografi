
from PIL import Image

PESAN_ASLI = "Dokumen akademik kampus"
END_MARKER = "1111111111111110"


def ekstrak_pesan(nama_gambar):
    gambar = Image.open(nama_gambar).convert("RGB")
    bit_data = ""

    for r, g, b in gambar.get_flattened_data():
        bit_data += str(r & 1)
        bit_data += str(g & 1)
        bit_data += str(b & 1)

    posisi = bit_data.find(END_MARKER)

    if posisi == -1:
        return None

    bit_pesan = bit_data[:posisi]
    pesan = ""

    for i in range(0, len(bit_pesan), 8):
        byte = bit_pesan[i:i+8]

        if len(byte) == 8:
            pesan += chr(int(byte, 2))

    return pesan


# Membuat gambar JPEG
gambar = Image.open("hasil_steganografi.png").convert("RGB")
gambar.save("hasil_kompresi.jpg", quality=90)

# Membuat gambar hasil resize
gambar_resize = gambar.resize((250, 250))
gambar_resize.save("hasil_resize.png")


# Melakukan pengujian
daftar_gambar = [
    "hasil_steganografi.png",
    "hasil_kompresi.jpg",
    "hasil_resize.png"
]

print("=== PENGUJIAN KETAHANAN STEGANOGRAFI ===")

for nama in daftar_gambar:
    hasil = ekstrak_pesan(nama)

    print("\nGambar:", nama)

    if hasil == PESAN_ASLI:
        print("Status: Pesan berhasil dibaca dengan benar.")
    else:
        print("Status: Pesan tidak dapat dibaca dengan benar.")
        print("Hasil ekstraksi: Tidak sesuai dengan pesan asli.")
