
from PIL import Image

# Pesan yang akan disembunyikan
pesan = "Dokumen akademik kampus"

# Penanda akhir pesan
END_MARKER = "1111111111111110"


def teks_ke_biner(teks):
    return ''.join(format(ord(huruf), '08b') for huruf in teks)


def sisipkan_pesan(input_gambar, output_gambar, pesan):
    gambar = Image.open(input_gambar).convert("RGB")
    piksel = list(gambar.getdata())

    data_biner = teks_ke_biner(pesan)
    data_biner += END_MARKER

    kapasitas = len(piksel) * 3

    if len(data_biner) > kapasitas:
        raise ValueError("Pesan terlalu panjang untuk gambar.")

    hasil = []
    indeks = 0

    for r, g, b in piksel:
        warna = [r, g, b]

        for i in range(3):
            if indeks < len(data_biner):
                warna[i] = (warna[i] & 254) | int(data_biner[indeks])
                indeks += 1

        hasil.append(tuple(warna))

    gambar_hasil = Image.new("RGB", gambar.size)
    gambar_hasil.putdata(hasil)
    gambar_hasil.save(output_gambar, format="PNG")

    print("Pesan berhasil disisipkan!")
    print("Pesan rahasia:", pesan)
    print("Gambar hasil:", output_gambar)
    print("Jumlah bit pesan:", len(data_biner))


# Menjalankan proses penyisipan
sisipkan_pesan(
    "gambar_asli.png",
    "hasil_steganografi.png",
    pesan
)
