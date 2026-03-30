from saran import saran_aman, saran_sedang, saran_tinggi

def evaluasi(jawaban):
    skor = sum(jawaban)

    if skor >= 4:
        return "Lingkungan Berisiko Tinggi", saran_tinggi()
    elif skor >= 2:
        return "Lingkungan Cukup Berisiko", saran_sedang()
    else:
        return "Lingkungan Aman", saran_aman()
