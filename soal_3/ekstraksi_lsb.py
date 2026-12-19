
from PIL import Image

END_MARKER = "1111111111111110"


def ekstrak_pesan(nama_gambar):
    gambar = Image.open(nama_gambar).convert("RGB")

    bit_data = ""

    # Membaca bit terakhir setiap kanal RGB
    for r, g, b in gambar.get_flattened_data():
        bit_data += str(r & 1)
        bit_data += str(g & 1)
        bit_data += str(b & 1)

    # Mencari penanda akhir pesan
    posisi = bit_data.find(END_MARKER)

    if posisi == -1:
        print("Penanda akhir pesan tidak ditemukan.")
        return

    bit_pesan = bit_data[:posisi]

    # Mengubah biner menjadi teks
    pesan = ""

    for i in range(0, len(bit_pesan), 8):
        byte = bit_pesan[i:i+8]

        if len(byte) == 8:
            pesan += chr(int(byte, 2))

    print("=== EKSTRAKSI PESAN LSB ===")
    print("Gambar sumber :", nama_gambar)
    print("Pesan rahasia :", pesan)
    print("Status        : Pesan berhasil diekstrak")


ekstrak_pesan("hasil_steganografi.png")
