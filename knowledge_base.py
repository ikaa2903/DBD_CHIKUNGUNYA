# ============================================================
# KNOWLEDGE BASE MEDISCAN
# ============================================================

NAMA_APLIKASI = "MEDISCAN"

# ------------------------------------------------------------
# SKALA KEYAKINAN PENGGUNA
# Nilai 0.6, 0.8, dan 1.0 mengikuti contoh pilihan pada
# Tabel 4 penelitian Ramadhan dkk. (2023).
# Nilai 0.4 merupakan pilihan tambahan untuk kebutuhan UI.
# ------------------------------------------------------------

NILAI_KEYAKINAN = {
    "Tidak": 0.0,
    "Mungkin": 0.4,
    "Kemungkinan Besar": 0.6,
    "Hampir Pasti": 0.8,
    "Pasti Ya": 1.0,
}


# ------------------------------------------------------------
# GEJALA DBD
# Bobot pakar mengikuti Tabel 5 penelitian Ramadhan dkk. (2023)
# ------------------------------------------------------------

GEJALA_DBD = {
    "G01": {"nama": "Demam", "bobot": 0.8},
    "G03": {"nama": "Menggigil", "bobot": 0.6},
    "G04": {"nama": "Penurunan nafsu makan", "bobot": 0.7},
    "G05": {"nama": "Mual", "bobot": 0.7},
    "G06": {"nama": "Lemas", "bobot": 0.8},
    "G07": {"nama": "Muntah-muntah", "bobot": 0.6},
    "G08": {"nama": "Nyeri kepala atau pusing", "bobot": 0.7},
    "G10": {"nama": "Nyeri otot atau persendian", "bobot": 0.7},
    "G18": {"nama": "Ruam merah pada kulit", "bobot": 0.6},
}


# ------------------------------------------------------------
# GEJALA CHIKUNGUNYA
# Daftar edukasi berdasarkan materi poster yang kamu berikan.
# Tidak diberi bobot CF karena bobot pakar khusus belum tersedia.
# ------------------------------------------------------------

GEJALA_CHIKUNGUNYA = {
    "C01": "Demam mendadak",
    "C02": "Nyeri sendi yang terasa berat",
    "C03": "Nyeri otot atau badan terasa pegal",
    "C04": "Sakit kepala",
    "C05": "Mual",
    "C06": "Tubuh terasa lemah",
    "C07": "Ruam pada kulit",
}


# ------------------------------------------------------------
# TANDA BAHAYA
# Tanda ini digunakan untuk menaikkan prioritas tindak lanjut.
# ------------------------------------------------------------

TANDA_BAHAYA = {
    "B01": "Nyeri perut hebat",
    "B02": "Muntah terus-menerus",
    "B03": "Perdarahan dari hidung atau gusi",
    "B04": "Muntah darah atau BAB berwarna hitam",
    "B05": "Tubuh sangat lemah atau gelisah",
    "B06": "Sesak napas atau napas terasa berat",
    "B07": "Tangan dan kaki terasa dingin",
    "B08": "Demam tinggi yang tidak membaik",
}


# ------------------------------------------------------------
# INFORMASI PENYAKIT
# ------------------------------------------------------------

INFORMASI_PENYAKIT = {
    "DBD": {
        "nama": "Demam Berdarah Dengue (DBD)",
        "penyebab": (
            "DBD disebabkan oleh virus dengue dan ditularkan "
            "melalui gigitan nyamuk Aedes yang terinfeksi."
        ),
        "gejala": [
            "Demam tinggi mendadak",
            "Sakit kepala",
            "Nyeri otot dan persendian",
            "Mual atau muntah",
            "Ruam atau bintik merah pada kulit",
        ],
        "pencegahan": [
            "Menguras tempat penampungan air",
            "Menutup tempat penampungan air",
            "Mendaur ulang atau mengelola barang bekas",
            "Menggunakan lotion antinyamuk",
            "Memasang kasa pada jendela",
            "Memeriksa tempat yang berpotensi menjadi sarang nyamuk",
        ],
    },
    "CHIKUNGUNYA": {
        "nama": "Chikungunya",
        "penyebab": (
            "Chikungunya disebabkan oleh virus chikungunya "
            "yang ditularkan melalui gigitan nyamuk Aedes."
        ),
        "gejala": [
            "Demam mendadak",
            "Nyeri sendi yang berat",
            "Nyeri otot atau badan pegal",
            "Sakit kepala",
            "Mual",
            "Tubuh lemah",
            "Ruam pada kulit",
        ],
        "pencegahan": [
            "Menguras tempat penampungan air",
            "Menutup tempat penampungan air",
            "Mengubur atau mengelola barang bekas",
            "Menggunakan perlindungan dari gigitan nyamuk",
            "Menjaga kebersihan lingkungan",
        ],
    },
}


# ------------------------------------------------------------
# INFORMASI PEMULIHAN PENDUKUNG CHIKUNGUNYA
# Mengikuti materi poster, bukan klaim obat penyembuh.
# ------------------------------------------------------------

DUKUNGAN_PEMULIHAN = [
    "Istirahat yang cukup.",
    "Minum air putih untuk menjaga kebutuhan cairan.",
    "Mengonsumsi makanan bergizi dan mudah dicerna.",
    "Kompres hangat pada sendi yang terasa nyeri.",
    "Membatasi aktivitas ketika nyeri sendi masih terasa.",
]

BAHAN_PENDUKUNG_POSTER = [
    "Air jahe hangat",
    "Kunyit",
    "Air kelapa",
    "Madu",
    "Daun kelor",
    "Buah kaya vitamin C seperti jeruk, jambu, kiwi, stroberi, dan pepaya",
    "Sup hangat",
]

CATATAN_MEDIS = (
    "Bahan alami yang disebutkan merupakan informasi pendukung dari poster, "
    "bukan obat yang terbukti menyembuhkan virus Chikungunya. "
    "Informasi ini tidak menggantikan pemeriksaan dan pengobatan dari tenaga kesehatan."
)
