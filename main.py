
import os
import subprocess
import sys

# Menentukan lokasi folder proyek
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MENU = {
    "1": ("Vigenere Cipher", "soal_2/vigenere.py"),
    "2": ("Analisis Frekuensi", "soal_2/analisis_frekuensi.py"),
    "3": ("AES-128-GCM", "soal_2/aes_gcm.py"),
    "4": ("Pengujian Tampering AES-GCM", "soal_2/aes_gcm_tampering.py"),
    "5": ("Penyisipan Pesan LSB", "soal_3/lsb_steganografi.py"),
    "6": ("Ekstraksi Pesan LSB", "soal_3/ekstraksi_lsb.py"),
    "7": ("Pengujian PSNR", "soal_3/hitung_psnr.py"),
    "8": ("Pengujian Robustness", "soal_3/uji_robustness.py"),
    "9": ("Analisis Histogram", "soal_3/analisis_histogram.py"),
    "10": ("PBKDF2 dan HMAC-SHA-256", "soal_4/pbkdf2_hmac.py"),
    "11": ("Pengujian Tampering HMAC", "soal_4/uji_tampering_hmac.py"),
    "12": ("Pengujian Rotasi Kunci", "soal_4/uji_rotasi_kunci.py")
}


def tampilkan_menu():
    print("\n==========================================")
    print(" SISTEM PENGAMANAN DOKUMEN DIGITAL")
    print(" KRIPTOGRAFI DAN STEGANOGRAFI - PYTHON")
    print("==========================================")

    for nomor, (nama, _) in MENU.items():
        print(f"{nomor}. {nama}")

    print("0. Keluar")
    print("==========================================")


def jalankan_program(nomor):
    nama, lokasi = MENU[nomor]
    path_program = os.path.join(BASE_DIR, lokasi)

    if not os.path.isfile(path_program):
        print("File program tidak ditemukan:", lokasi)
        return

    folder_program = os.path.dirname(path_program)

    print(f"\nMenjalankan: {nama}")
    print("------------------------------------------")

    hasil = subprocess.run(
        [sys.executable, os.path.basename(path_program)],
        cwd=folder_program
    )

    print("------------------------------------------")
    print("Program selesai dengan kode:", hasil.returncode)


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "0":
            print("Terima kasih telah menggunakan program.")
            break

        if pilihan in MENU:
            jalankan_program(pilihan)
            input("\nTekan Enter untuk kembali ke menu...")
        else:
            print("Pilihan tidak tersedia.")


if __name__ == "__main__":
    main()
