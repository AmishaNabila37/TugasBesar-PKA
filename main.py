from pertanyaan import pertanyaan
from inference import evaluasi

jawaban = []

print("=== Sistem Pakar Evaluasi Lingkungan Sosial ===\n")

for p in pertanyaan:
    while True:
        j = input(p + " (ya/tidak): ").lower()
        if j in ["ya", "tidak"]:
            jawaban.append(1 if j == "ya" else 0)
            break
        else:
            print("Masukkan hanya 'ya' atau 'tidak'.")

hasil, saran = evaluasi(jawaban)

print("\nHasil Evaluasi:", hasil)
print("Saran:")
for s in saran:
    print("-", s)
