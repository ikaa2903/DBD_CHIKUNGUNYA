# ============================================================
# CERTAINTY FACTOR ENGINE
# ============================================================


def hitung_cf_dbd(jawaban, gejala_dbd, nilai_keyakinan):
    """
    Menghitung nilai Certainty Factor DBD.

    CF gejala = CF user x CF pakar

    CF kombinasi:
    CFcombine = CF1 + CF2 * (1 - CF1)
    """

    hasil_detail = []
    cf_kombinasi = 0.0

    for kode, data in gejala_dbd.items():

        pilihan = jawaban.get(kode, "Tidak")

        cf_user = nilai_keyakinan.get(pilihan, 0.0)
        cf_pakar = data["bobot"]

        cf_gejala = cf_user * cf_pakar

        if cf_gejala > 0:

            if not hasil_detail:
                cf_kombinasi = cf_gejala
            else:
                cf_kombinasi = cf_kombinasi + cf_gejala * (1 - cf_kombinasi)

        hasil_detail.append(
            {
                "kode": kode,
                "gejala": data["nama"],
                "keyakinan": pilihan,
                "cf_user": cf_user,
                "cf_pakar": cf_pakar,
                "cf_gejala": cf_gejala,
            }
        )

    persentase = cf_kombinasi * 100

    return {"nilai_cf": cf_kombinasi, "persentase": persentase, "detail": hasil_detail}


def analisis_chikungunya(jawaban, gejala_chikungunya):
    """
    Pemeriksaan pola gejala Chikungunya.

    Hasil berupa jumlah gejala yang dipilih dibandingkan
    jumlah gejala pada daftar edukasi.

    Ini bukan perhitungan CF dan bukan probabilitas diagnosis.
    """

    total = len(gejala_chikungunya)
    terpilih = []

    for kode, nama_gejala in gejala_chikungunya.items():

        if jawaban.get(kode, "Tidak") != "Tidak":
            terpilih.append(nama_gejala)

    jumlah = len(terpilih)

    if total > 0:
        kecocokan = (jumlah / total) * 100
    else:
        kecocokan = 0

    return {
        "jumlah_gejala": jumlah,
        "total_gejala": total,
        "kecocokan": kecocokan,
        "gejala_terpilih": terpilih,
    }
