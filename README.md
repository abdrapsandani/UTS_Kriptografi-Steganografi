# UTS KRIPTOGRAFI DAN STEGANOGRAFI

## Identitas Mahasiswa

- Nama: Abdullah Rapsandani
- NIM: 240401010174
- Program Studi: Informatika
- Universitas: Universitas Siber Asia

## Judul Proyek

**Rancang Bangun Sistem Pengamanan Dokumen Digital Menggunakan Kriptografi dan Steganografi Berbasis Python**

## Deskripsi Proyek

Proyek ini merupakan simulasi pengamanan dokumen digital menggunakan beberapa teknik kriptografi dan steganografi dengan bahasa pemrograman Python.

Tujuannya adalah mempelajari penerapan enkripsi, pemeriksaan integritas pesan, pembentukan kunci, dan penyembunyian pesan dalam gambar.

Seluruh pengujian menggunakan data simulasi atau dummy dan tidak menggunakan dokumen rahasia sebenarnya.

## Struktur Folder

- `data/` : Penyimpanan data pendukung.
- `hasil_pengujian/` : Penyimpanan hasil pengujian.
- `screenshot/` : Bukti pelaksanaan pengujian.
- `soal_2/` : Program Vigenère, analisis frekuensi, dan AES-GCM.
- `soal_3/` : Program steganografi LSB, ekstraksi, PSNR, robustness, dan histogram.
- `soal_4/` : Program PBKDF2, HMAC, tampering, dan rotasi kunci.
- `main.py` : File utama proyek.
- `README.md` : Petunjuk penggunaan proyek.

## Teknologi yang Digunakan

- Python
- PyCryptodome
- Pillow
- Matplotlib
- hashlib
- hmac

## Instalasi Library

Jalankan perintah berikut melalui terminal:

```bash
python -m pip install pycryptodome Pillow matplotlib
```

## Cara Menjalankan Program

### Soal 2

Masuk ke folder `soal_2`, kemudian jalankan:

```bash
python vigenere.py
python analisis_frekuensi.py
python aes_gcm.py
python aes_gcm_tampering.py
```

### Soal 3

Masuk ke folder `soal_3`, kemudian jalankan secara berurutan:

```bash
python buat_gambar.py
python lsb_steganografi.py
python ekstraksi_lsb.py
python hitung_psnr.py
python uji_robustness.py
python analisis_histogram.py
```

### Soal 4

Masuk ke folder `soal_4`, kemudian jalankan:

```bash
python pbkdf2_hmac.py
python uji_tampering_hmac.py
python uji_rotasi_kunci.py
```

## Hasil Pengujian

1. Vigenère berhasil melakukan enkripsi dan dekripsi.
2. Analisis frekuensi berhasil menghitung distribusi huruf.
3. AES-128-GCM berhasil melakukan enkripsi dan dekripsi.
4. AES-GCM berhasil mendeteksi perubahan ciphertext.
5. LSB berhasil menyisipkan dan mengekstrak pesan.
6. Pengujian PSNR menghasilkan nilai sekitar 86,8814 dB.
7. Pesan LSB tidak dapat dibaca dengan benar setelah kompresi JPEG dan resize.
8. Histogram RGB berhasil dibuat.
9. PBKDF2 dan HMAC-SHA-256 berhasil dijalankan.
10. HMAC berhasil mendeteksi perubahan pesan.
11. Simulasi penyimpanan salt dan rotasi kunci berhasil.

## Catatan Keamanan

- Gunakan data dummy untuk pengujian.
- Jangan menyimpan password atau kunci rahasia dalam kode sumber.
- Salt bukan informasi rahasia dan boleh disimpan.
- Jangan menggunakan konfigurasi pengujian ini langsung untuk sistem produksi tanpa pengamanan dan evaluasi tambahan.

## Penyusun

Abdullah Rapsandani  
Universitas Siber Asia  
Program Studi Informatika
