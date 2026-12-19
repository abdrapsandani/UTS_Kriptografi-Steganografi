
from collections import Counter

ciphertext = "UORUEMN BATPMA"

huruf = [
    karakter
    for karakter in ciphertext.upper()
    if karakter.isalpha()
]

total = len(huruf)
frekuensi = Counter(huruf)

print("=== ANALISIS FREKUENSI ===")
print("Ciphertext:", ciphertext)
print("Jumlah huruf:", total)
print("\nFrekuensi huruf:")

for karakter, jumlah in sorted(frekuensi.items()):
    persentase = jumlah / total * 100
    print(f"{karakter}: {jumlah} kali ({persentase:.2f}%)")
