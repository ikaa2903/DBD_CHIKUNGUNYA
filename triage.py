# ============================================================
# TRIAGE / SARAN TINDAK LANJUT
# ============================================================


def proses_triase(jawaban_tanda_bahaya, daftar_tanda_bahaya):

    terpilih = [
        nama
        for kode, nama in daftar_tanda_bahaya.items()
        if jawaban_tanda_bahaya.get(kode, False)
    ]

    if terpilih:
        return {
            "status": "PERLU PEMERIKSAAN SEGERA",
            "warna": "danger",
            "pesan": (
                "Terdapat tanda bahaya. Segera cari pertolongan "
                "medis atau datang ke fasilitas kesehatan."
            ),
            "tanda": terpilih,
        }

    return {
        "status": "TIDAK ADA TANDA BAHAYA YANG DIPILIH",
        "warna": "success",
        "pesan": (
            "Tetap pantau kondisi. Jika gejala memburuk atau muncul "
            "tanda bahaya, segera cari pertolongan medis."
        ),
        "tanda": [],
    }
