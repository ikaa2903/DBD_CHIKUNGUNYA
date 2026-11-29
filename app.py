import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

from knowledge_base import (
    NAMA_APLIKASI,
    NILAI_KEYAKINAN,
    GEJALA_DBD,
    GEJALA_CHIKUNGUNYA,
    TANDA_BAHAYA,
    INFORMASI_PENYAKIT,
    DUKUNGAN_PEMULIHAN,
    BAHAN_PENDUKUNG_POSTER,
    CATATAN_MEDIS,
)

from cf_engine import hitung_cf_dbd, analisis_chikungunya
from triage import proses_triase

# ============================================================
# KONFIGURASI HALAMAN
# ============================================================

st.set_page_config(
    page_title="MEDISCAN | Sistem Informasi Kesehatan",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# CSS / TAMPILAN
# ============================================================

st.markdown(
    """
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #F5F8FA;
    color: #20313D;
}

[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid #E7EEF1;
}

[data-testid="stSidebar"] * {
    color: #20313D;
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* HERO */

.hero {
    background: linear-gradient(120deg, #087F70, #19A58D);
    padding: 35px;
    border-radius: 22px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 35px;
    font-weight: 800;
    margin-bottom: 10px;
}

.hero p {
    color: #E8FFFA;
    font-size: 15px;
    line-height: 1.7;
}

/* JUDUL */

.section-title {
    font-size: 22px;
    font-weight: 800;
    color: #20313D;
    margin-top: 20px;
    margin-bottom: 12px;
}

.small-label {
    font-size: 12px;
    color: #6C818D;
    font-weight: 700;
    letter-spacing: 1px;
}

/* METRIC */

.metric-card {
    background: white;
    border: 1px solid #E7EEF1;
    padding: 22px;
    border-radius: 17px;
    min-height: 125px;
}

.metric-number {
    color: #087F70;
    font-size: 30px;
    font-weight: 800;
    margin-top: 8px;
}

.metric-caption {
    color: #71838D;
    font-size: 13px;
}

/* INFO CARD */

.info-card {
    background: white;
    border: 1px solid #E7EEF1;
    padding: 23px;
    border-radius: 17px;
    margin-bottom: 15px;
}

.info-card h3 {
    color: #087F70;
    font-size: 18px;
    font-weight: 800;
}

.info-card p {
    color: #526773;
    line-height: 1.7;
}

/* NOTICE */

.notice {
    background: #EAF7F4;
    border-left: 5px solid #159A83;
    padding: 17px;
    border-radius: 10px;
    color: #28564F;
    margin: 15px 0;
}

.warning {
    background: #FFF3E7;
    border-left: 5px solid #E69B42;
    padding: 17px;
    border-radius: 10px;
    color: #7A4B16;
    margin: 15px 0;
}

.danger {
    background: #FFF0F0;
    border-left: 5px solid #D94B4B;
    padding: 17px;
    border-radius: 10px;
    color: #842B2B;
    margin: 15px 0;
}

/* BUTTON */

.stButton > button {
    background: #108D7B;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 22px;
    font-weight: 700;
    min-height: 43px;
}

.stButton > button:hover {
    background: #087363;
    color: white;
    border: none;
}

/* RADIO */

div[data-testid="stRadio"] > label {
    font-weight: 600;
    color: #20313D;
}

div[data-testid="stRadio"] div[role="radiogroup"] {
    gap: 12px;
}

div[data-testid="stRadio"] div[role="radiogroup"] label {
    background: #FFFFFF;
    border: 1px solid #DFE8EB;
    padding: 8px 13px;
    border-radius: 10px;
}

div[data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) {
    background: #E7F6F2;
    border-color: #159A83;
}

/* CHECKBOX */

div[data-testid="stCheckbox"] label {
    background: #FFFFFF;
    border: 1px solid #E5ECEF;
    padding: 9px 12px;
    border-radius: 9px;
}

/* KARTU PENYAKIT */

.disease-card-dbd {
    background: linear-gradient(135deg, #FFF0F0, #FFFFFF);
    border: 1px solid #F3DADA;
    border-radius: 18px;
    padding: 20px;
    text-align: center;
    min-height: 230px;
}

.disease-card-chik {
    background: linear-gradient(135deg, #E5F7F2, #FFFFFF);
    border: 1px solid #D3EBE5;
    border-radius: 18px;
    padding: 20px;
    text-align: center;
    min-height: 230px;
}

.disease-icon {
    font-size: 58px;
    margin-bottom: 10px;
}

.disease-label {
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
}

.disease-card-title {
    font-size: 21px;
    font-weight: 800;
    margin-top: 10px;
}

.disease-description {
    font-size: 14px;
    line-height: 1.7;
    color: #526773;
}

/* HEADER DETAIL PENYAKIT */

.dbd-detail {
    background: linear-gradient(120deg, #A83232, #E36B6B);
    padding: 30px;
    border-radius: 20px;
    color: white;
}

.chik-detail {
    background: linear-gradient(120deg, #087F70, #19A58D);
    padding: 30px;
    border-radius: 20px;
    color: white;
}

.detail-title {
    color: white;
    font-size: 28px;
    font-weight: 800;
}

.detail-description {
    color: white;
    opacity: 0.9;
}

hr {
    border-color: #E7EEF1;
}

footer {
    visibility: hidden;
}

</style>
""",
    unsafe_allow_html=True,
)


# ============================================================
# SESSION STATE
# ============================================================

if "hasil_pemeriksaan" not in st.session_state:
    st.session_state.hasil_pemeriksaan = None

if "riwayat" not in st.session_state:
    st.session_state.riwayat = []

if "penyakit_dipilih" not in st.session_state:
    st.session_state.penyakit_dipilih = None


# ============================================================
# FUNGSI BANTUAN
# ============================================================


def header_halaman(label, judul, deskripsi):
    st.markdown(
        f"""
        <div style="margin-bottom:25px;">
            <div class="small-label">{label}</div>
            <h1 style="color:#20313D; font-size:30px; font-weight:800; margin:5px 0;">
                {judul}
            </h1>
            <p style="color:#71838D; font-size:15px;">
                {deskripsi}
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def kartu_metrik(judul, angka, keterangan):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-caption">{judul}</div>
            <div class="metric-number">{angka}</div>
            <div class="metric-caption">{keterangan}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def tampilkan_footer():
    st.markdown("---")
    st.markdown(
        """
        <div style="text-align:center; color:#8A9AA2; font-size:12px;">
            MEDISCAN — Sistem Informasi Pemeriksaan Awal DBD dan Chikungunya
            <br>
            Hasil sistem bukan diagnosis medis.
        </div>
        """,
        unsafe_allow_html=True,
    )


def simpan_hasil(hasil):
    st.session_state.hasil_pemeriksaan = hasil
    st.session_state.riwayat.append(hasil)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        """
        <div style="padding:10px 0 20px 0;">
            <div style="font-size:35px;">🩺</div>
            <div style="font-size:23px; font-weight:800; color:#087F70;">
                MEDISCAN
            </div>
            <div style="font-size:12px; color:#71838D;">
                Sistem Informasi Kesehatan
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")

    menu = st.radio(
        "MENU UTAMA",
        [
            "Beranda",
            "Pemeriksaan Gejala",
            "Hasil Pemeriksaan",
            "Informasi Penyakit",
            "Pencegahan",
        ],
        label_visibility="visible",
    )

    st.markdown("---")

    st.caption("MEDISCAN")
    st.caption("Versi 1.0")


# ============================================================
# HALAMAN BERANDA
# ============================================================

if menu == "Beranda":

    st.markdown(
        """
        <div class="hero">
            <div style="font-size:13px; font-weight:700; letter-spacing:2px;">
                WELCOME TO MEDISCAN
            </div>
            <h1>Kenali Gejala, Jaga Kesehatan.</h1>
            <p>
                Sistem informasi pemeriksaan awal yang membantu pengguna
                mengenali pola gejala Demam Berdarah Dengue (DBD) dan
                Chikungunya serta memperoleh informasi tindak lanjut.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="section-title">Ringkasan Sistem</div>',
        unsafe_allow_html=True,
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        kartu_metrik("Penyakit yang dibahas", "02", "DBD dan Chikungunya")

    with c2:
        kartu_metrik(
            "Gejala DBD",
            len(GEJALA_DBD),
            "Gejala dengan bobot CF",
        )

    with c3:
        kartu_metrik(
            "Gejala Chikungunya",
            len(GEJALA_CHIKUNGUNYA),
            "Daftar pola gejala edukasi",
        )

    st.markdown(
        '<div class="section-title">Tentang MEDISCAN</div>',
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            """
            <div class="info-card">
                <h3>🩸 Demam Berdarah Dengue</h3>
                <p>
                    Pemeriksaan awal menggunakan metode Certainty Factor
                    berdasarkan bobot gejala DBD yang tersedia pada
                    referensi penelitian.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="info-card">
                <h3>🩺 Chikungunya</h3>
                <p>
                    Sistem menampilkan kecocokan pola gejala berdasarkan
                    daftar gejala edukasi. Nilai kecocokan bukan probabilitas
                    dan bukan diagnosis medis.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        """
        <div class="notice">
            <b>Informasi penting</b><br>
            DBD dan Chikungunya dapat memiliki gejala yang mirip.
            Pemeriksaan sistem ini hanya merupakan informasi awal.
            Diagnosis memerlukan penilaian tenaga kesehatan dan pemeriksaan
            yang sesuai.
        </div>
        """,
        unsafe_allow_html=True,
    )

    tampilkan_footer()


# ============================================================
# HALAMAN PEMERIKSAAN GEJALA
# ============================================================

elif menu == "Pemeriksaan Gejala":

    header_halaman(
        "PEMERIKSAAN",
        "Pemeriksaan Gejala",
        "Isi identitas singkat dan pilih tingkat keyakinan terhadap gejala.",
    )

    st.markdown(
        """
        <div class="notice">
            Pilih jawaban sesuai kondisi yang sedang atau baru saja dialami.
            Jika tidak mengalami gejala, pilih <b>Tidak</b>.
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form("form_pemeriksaan"):

        st.markdown("### 1. Data Pengguna")

        col1, col2 = st.columns(2)

        with col1:
            nama = st.text_input(
                "Nama pengguna",
                placeholder="Masukkan nama",
            )

        with col2:
            usia = st.number_input(
                "Usia",
                min_value=1,
                max_value=120,
                value=20,
            )

        st.markdown("---")
        st.markdown("### 2. Gejala DBD")

        jawaban_dbd = {}
        pilihan = list(NILAI_KEYAKINAN.keys())

        for kode, data in GEJALA_DBD.items():

            st.markdown(f"**{data['nama']}**")

            jawaban_dbd[kode] = st.radio(
                f"Keyakinan terhadap gejala {kode}",
                pilihan,
                index=0,
                horizontal=True,
                key=f"dbd_{kode}",
                label_visibility="collapsed",
            )

        st.markdown("---")
        st.markdown("### 3. Gejala Chikungunya")

        jawaban_chikungunya = {}

        for kode, nama_gejala in GEJALA_CHIKUNGUNYA.items():

            st.markdown(f"**{nama_gejala}**")

            jawaban_chikungunya[kode] = st.radio(
                f"Keyakinan terhadap gejala {kode}",
                pilihan,
                index=0,
                horizontal=True,
                key=f"chik_{kode}",
                label_visibility="collapsed",
            )

        st.markdown("---")
        st.markdown("### 4. Pemeriksaan Tanda Bahaya")

        st.warning(
            "Centang tanda yang sedang dialami. Jika ada tanda bahaya, "
            "segera cari pertolongan medis."
        )

        jawaban_bahaya = {}

        col1, col2 = st.columns(2)
        daftar_bahaya = list(TANDA_BAHAYA.items())

        for index, (kode, nama_tanda) in enumerate(daftar_bahaya):

            with col1 if index % 2 == 0 else col2:
                jawaban_bahaya[kode] = st.checkbox(
                    nama_tanda,
                    key=f"bahaya_{kode}",
                )

        st.markdown("---")

        persetujuan = st.checkbox(
            "Saya memahami bahwa hasil pemeriksaan ini bukan diagnosis medis."
        )

        tombol_periksa = st.form_submit_button(
            "🔍 PROSES PEMERIKSAAN",
            use_container_width=True,
        )

    if tombol_periksa:

        if not nama.strip():
            st.error("Nama pengguna harus diisi.")

        elif not persetujuan:
            st.error("Silakan centang persetujuan terlebih dahulu.")

        else:

            hasil_dbd = hitung_cf_dbd(
                jawaban_dbd,
                GEJALA_DBD,
                NILAI_KEYAKINAN,
            )

            hasil_chikungunya = analisis_chikungunya(
                jawaban_chikungunya,
                GEJALA_CHIKUNGUNYA,
            )

            hasil_triase = proses_triase(
                jawaban_bahaya,
                TANDA_BAHAYA,
            )

            hasil = {
                "nama": nama.strip(),
                "usia": usia,
                "tanggal": datetime.now().strftime("%d-%m-%Y %H:%M"),
                "dbd": hasil_dbd,
                "chikungunya": hasil_chikungunya,
                "triase": hasil_triase,
                "jawaban_dbd": jawaban_dbd,
                "jawaban_chikungunya": jawaban_chikungunya,
            }

            simpan_hasil(hasil)

            st.success("Pemeriksaan berhasil diproses.")

            st.info(
                "Silakan buka menu Hasil Pemeriksaan untuk melihat " "ringkasan hasil."
            )


# ============================================================
# HALAMAN HASIL PEMERIKSAAN
# ============================================================

elif menu == "Hasil Pemeriksaan":

    header_halaman(
        "HASIL",
        "Hasil Pemeriksaan",
        "Ringkasan hasil berdasarkan jawaban yang telah dimasukkan.",
    )

    hasil = st.session_state.hasil_pemeriksaan

    if hasil is None:

        st.info(
            "Belum ada hasil pemeriksaan. Silakan lakukan pemeriksaan "
            "melalui menu Pemeriksaan Gejala terlebih dahulu."
        )

    else:

        st.markdown(
            f"""
            <div class="info-card">
                <div class="small-label">DATA PENGGUNA</div>
                <h3>{hasil['nama']}</h3>
                <p>Usia: {hasil['usia']} tahun</p>
                <p>Waktu pemeriksaan: {hasil['tanggal']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # KESIMPULAN PEMERIKSAAN

        st.markdown("---")
        st.markdown("## Kesimpulan Pemeriksaan")

        jawaban_dbd = hasil["jawaban_dbd"]
        jawaban_chik = hasil["jawaban_chikungunya"]

        def gejala_diyakini(jawaban):
            return NILAI_KEYAKINAN.get(jawaban, 0) >= 0.6

        demam_dbd = gejala_diyakini(jawaban_dbd.get("G01", "Tidak"))

        gejala_pendukung_dbd = ["G03", "G04", "G05", "G06", "G07", "G08", "G10", "G18"]

        jumlah_gejala_dbd = sum(
            1
            for kode in gejala_pendukung_dbd
            if gejala_diyakini(jawaban_dbd.get(kode, "Tidak"))
        )

        indikasi_dbd = demam_dbd and jumlah_gejala_dbd >= 2

        demam_chik = gejala_diyakini(jawaban_chik.get("C01", "Tidak"))

        nyeri_sendi_berat = gejala_diyakini(jawaban_chik.get("C02", "Tidak"))

        indikasi_chik = demam_chik and nyeri_sendi_berat

        if indikasi_dbd and indikasi_chik:

            judul_kesimpulan = "Pola Gejala DBD dan Chikungunya"
            status_kesimpulan = "INDIKASI GEJALA TUMPANG TINDIH"

            deskripsi_kesimpulan = (
                "Jawaban menunjukkan pola gejala yang dapat ditemukan "
                "pada DBD maupun Chikungunya. Sistem belum dapat "
                "membedakan kedua penyakit tersebut hanya berdasarkan "
                "gejala yang dimasukkan."
            )

            saran_kesimpulan = (
                "Disarankan melakukan pemeriksaan langsung ke fasilitas "
                "kesehatan untuk mendapatkan penilaian dan pemeriksaan "
                "lebih lanjut."
            )

            jenis_kesimpulan = "warning"

        elif indikasi_dbd:

            judul_kesimpulan = "Demam Berdarah Dengue (DBD)"
            status_kesimpulan = "POLA GEJALA LEBIH MENGARAH KE DBD"

            deskripsi_kesimpulan = (
                "Jawaban menunjukkan pola gejala yang sesuai dengan "
                "sebagian gejala DBD dalam basis pengetahuan MEDISCAN."
            )

            saran_kesimpulan = (
                "Pengguna disarankan berkonsultasi dengan tenaga "
                "kesehatan untuk pemeriksaan lebih lanjut."
            )

            jenis_kesimpulan = "error"

        elif indikasi_chik:

            judul_kesimpulan = "Chikungunya"
            status_kesimpulan = "POLA GEJALA LEBIH MENGARAH KE CHIKUNGUNYA"

            deskripsi_kesimpulan = (
                "Jawaban menunjukkan pola gejala yang sesuai dengan "
                "sebagian gejala Chikungunya dalam daftar edukasi MEDISCAN."
            )

            saran_kesimpulan = (
                "Pengguna disarankan berkonsultasi dengan tenaga "
                "kesehatan untuk memastikan penyebab gejala."
            )

            jenis_kesimpulan = "success"

        else:

            judul_kesimpulan = "Belum Ada Pola Gejala Dominan"
            status_kesimpulan = "BELUM DAPAT DITENTUKAN"

            deskripsi_kesimpulan = (
                "Jawaban yang dimasukkan belum memenuhi pola gejala "
                "sederhana yang digunakan untuk menampilkan indikasi DBD "
                "atau Chikungunya."
            )

            saran_kesimpulan = (
                "Tetap pantau kondisi kesehatan. Jika gejala berlanjut "
                "atau memburuk, segera konsultasikan kepada tenaga kesehatan."
            )

            jenis_kesimpulan = "info"

        with st.container(border=True):

            st.caption(status_kesimpulan)
            st.subheader(judul_kesimpulan)
            st.write(deskripsi_kesimpulan)
            st.markdown(f"**Saran:** {saran_kesimpulan}")

            if jenis_kesimpulan == "warning":
                st.warning(
                    "Pola gejala tumpang tindih. Perlu pemeriksaan lebih lanjut."
                )

            elif jenis_kesimpulan == "error":
                st.error("Pola gejala lebih mengarah ke DBD berdasarkan aturan sistem.")

            elif jenis_kesimpulan == "success":
                st.success(
                    "Pola gejala lebih mengarah ke Chikungunya berdasarkan aturan sistem."
                )

            else:
                st.info(
                    "Belum ditemukan pola gejala dominan berdasarkan aturan sistem."
                )

        st.caption(
            "Catatan: Kesimpulan ini merupakan aturan pola gejala sederhana "
            "untuk kebutuhan informasi awal, bukan hasil diagnosis medis. "
            "Aturan ini belum divalidasi sebagai alat diagnosis oleh tenaga "
            "kesehatan. Nilai CF DBD dan kecocokan gejala Chikungunya juga "
            "tidak dapat dibandingkan secara langsung."
        )

        # HASIL DBD

        st.markdown("## Hasil Perhitungan DBD")

        cf_dbd = hasil["dbd"]["persentase"]

        c1, c2 = st.columns([1, 2])

        with c1:
            st.metric("Nilai CF DBD", f"{cf_dbd:.2f}%")

        with c2:
            st.progress(min(max(hasil["dbd"]["nilai_cf"], 0.0), 1.0))

            st.caption(
                "Nilai ini merupakan hasil perhitungan CF berdasarkan "
                "bobot gejala pada basis pengetahuan, bukan probabilitas "
                "diagnosis klinis."
            )

        if cf_dbd > 0:

            st.markdown(
                """
                <div class="warning">
                    <b>Interpretasi:</b><br>
                    Sistem menemukan gejala yang memiliki nilai keyakinan
                    pada basis pengetahuan DBD. Hasil ini perlu ditafsirkan
                    sebagai dukungan informasi awal, bukan kepastian bahwa
                    pengguna mengalami DBD.
                </div>
                """,
                unsafe_allow_html=True,
            )

        else:
            st.info("Tidak ada gejala DBD yang dipilih sebagai gejala yang dialami.")

        detail_dbd = pd.DataFrame(hasil["dbd"]["detail"])

        st.markdown("### Rincian Perhitungan")

        detail_tampil = detail_dbd[detail_dbd["cf_gejala"] > 0].copy()

        if not detail_tampil.empty:

            detail_tampil["cf_user"] = detail_tampil["cf_user"].round(2)

            detail_tampil["cf_pakar"] = detail_tampil["cf_pakar"].round(2)

            detail_tampil["cf_gejala"] = detail_tampil["cf_gejala"].round(4)

            st.dataframe(
                detail_tampil[
                    [
                        "kode",
                        "gejala",
                        "keyakinan",
                        "cf_user",
                        "cf_pakar",
                        "cf_gejala",
                    ]
                ],
                use_container_width=True,
                hide_index=True,
            )

        else:
            st.caption("Belum ada gejala DBD yang dipilih.")

        # HASIL CHIKUNGUNYA

        st.markdown("---")
        st.markdown("## Kecocokan Pola Gejala Chikungunya")

        chik = hasil["chikungunya"]

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Gejala yang dipilih",
                f"{chik['jumlah_gejala']} / {chik['total_gejala']}",
            )

        with col2:
            st.metric(
                "Kecocokan daftar gejala",
                f"{chik['kecocokan']:.1f}%",
            )

        st.progress(min(max(chik["kecocokan"] / 100, 0.0), 1.0))

        st.markdown(
            """
            <div class="warning">
                Angka kecocokan hanya menunjukkan jumlah gejala yang dipilih
                dibandingkan jumlah gejala dalam daftar edukasi Chikungunya.
                Angka ini bukan nilai CF, bukan probabilitas, dan tidak dapat
                digunakan untuk memastikan diagnosis Chikungunya.
            </div>
            """,
            unsafe_allow_html=True,
        )

        if chik["gejala_terpilih"]:

            st.markdown("**Gejala yang dipilih:**")

            for item in chik["gejala_terpilih"]:
                st.write(f"• {item}")

        else:
            st.caption(
                "Tidak ada gejala Chikungunya yang dipilih sebagai "
                "gejala yang dialami."
            )

        # HASIL TRIASE

        st.markdown("---")
        st.markdown("## Saran Tindak Lanjut")

        triase = hasil["triase"]

        if triase["warna"] == "danger":

            st.error(f"**{triase['status']}**\n\n{triase['pesan']}")

            st.markdown("**Tanda bahaya yang dipilih:**")

            for tanda in triase["tanda"]:
                st.write(f"• {tanda}")

        else:

            st.success(f"**{triase['status']}**\n\n{triase['pesan']}")

        # SARAN UMUM

        st.markdown("---")
        st.markdown("## Saran Umum")

        st.write("• Istirahat yang cukup dan jaga kebutuhan cairan tubuh.")

        st.write("• Jangan mengonsumsi obat tanpa mengikuti petunjuk tenaga kesehatan.")

        st.write(
            "• Segera konsultasikan kondisi kepada tenaga kesehatan "
            "jika demam atau gejala berlanjut."
        )

        st.write("• Jika muncul tanda bahaya, jangan menunda pemeriksaan medis.")

        # EXPORT

        st.markdown("---")

        csv_data = detail_dbd.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇️ Unduh Rincian Pemeriksaan DBD",
            data=csv_data,
            file_name="hasil_pemeriksaan_mediscan.csv",
            mime="text/csv",
        )

        if st.button("Hapus Hasil Pemeriksaan"):

            st.session_state.hasil_pemeriksaan = None
            st.rerun()


# ============================================================
# HALAMAN INFORMASI PENYAKIT
# ============================================================

elif menu == "Informasi Penyakit":

    header_halaman(
        "PUSAT INFORMASI",
        "Informasi Penyakit",
        "Pilih salah satu penyakit untuk melihat informasi lengkap.",
    )

    # ========================================================
    # PILIHAN KARTU PENYAKIT
    # ========================================================

    if st.session_state.penyakit_dipilih is None:

        st.info(
            "Kenali karakteristik penyakit, gejala umum, penyebab, "
            "dan langkah pencegahannya dengan memilih salah satu kartu."
        )

        col1, col2 = st.columns(2, gap="large")

        # KARTU DBD

        with col1:

            with st.container(border=True):

                st.markdown(
                    """
                    <div class="disease-card-dbd">
                        <div class="disease-icon">🩸</div>
                        <div class="disease-label" style="color:#A83232;">
                            DENGUE INFORMATION
                        </div>
                        <div class="disease-card-title" style="color:#A83232;">
                            Demam Berdarah Dengue
                        </div>
                        <p class="disease-description">
                            Kenali penyebab, gejala umum, karakteristik,
                            dan langkah pencegahan penyakit DBD.
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                st.write("")

                if st.button(
                    "Jelajahi Informasi DBD →",
                    key="pilih_dbd",
                    use_container_width=True,
                ):

                    st.session_state.penyakit_dipilih = "DBD"
                    st.rerun()

        # KARTU CHIKUNGUNYA

        with col2:

            with st.container(border=True):

                st.markdown(
                    """
                    <div class="disease-card-chik">
                        <div class="disease-icon">🩺</div>
                        <div class="disease-label" style="color:#087F70;">
                            CHIKUNGUNYA INFORMATION
                        </div>
                        <div class="disease-card-title" style="color:#087F70;">
                            Chikungunya
                        </div>
                        <p class="disease-description">
                            Pelajari penyebab, gejala, karakteristik,
                            dan informasi pendukung pemulihan Chikungunya.
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                st.write("")

                if st.button(
                    "Jelajahi Informasi Chikungunya →",
                    key="pilih_chik",
                    use_container_width=True,
                ):

                    st.session_state.penyakit_dipilih = "CHIKUNGUNYA"
                    st.rerun()

    # ========================================================
    # DETAIL PENYAKIT
    # ========================================================

    else:

        penyakit = st.session_state.penyakit_dipilih

        if st.button("← Kembali ke Pilihan Penyakit"):

            st.session_state.penyakit_dipilih = None
            st.rerun()

        st.markdown("---")

        # DETAIL DBD

        if penyakit == "DBD":

            data = INFORMASI_PENYAKIT["DBD"]

            st.markdown(
                """
                <div class="dbd-detail">
                    <div style="font-size:45px;">🩸</div>
                    <div class="detail-title">
                        Demam Berdarah Dengue
                    </div>
                    <p class="detail-description">
                        Informasi umum mengenai penyakit Demam Berdarah Dengue.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        # DETAIL CHIKUNGUNYA

        else:

            data = INFORMASI_PENYAKIT["CHIKUNGUNYA"]

            st.markdown(
                """
                <div class="chik-detail">
                    <div style="font-size:45px;">🩺</div>
                    <div class="detail-title">
                        Chikungunya
                    </div>
                    <p class="detail-description">
                        Informasi umum mengenai penyakit Chikungunya.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        # PENYEBAB

        st.markdown("## Tentang Penyakit")

        with st.container(border=True):
            st.write(data["penyebab"])

        st.markdown("---")

        # GEJALA

        st.markdown("## Gejala Umum")

        for item in data["gejala"]:

            st.markdown(
                f"""
                <div style="
                    background:white;
                    border:1px solid #E7EEF1;
                    padding:12px 16px;
                    border-radius:10px;
                    margin-bottom:8px;
                ">
                    <span style="color:#087F70;">●</span>
                    &nbsp; {item}
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("---")

        # PENCEGAHAN

        st.markdown("## Langkah Pencegahan")

        for item in data["pencegahan"]:

            st.markdown(
                f"""
                <div style="
                    background:white;
                    border:1px solid #E7EEF1;
                    padding:12px 16px;
                    border-radius:10px;
                    margin-bottom:8px;
                ">
                    <span style="color:#087F70;">✓</span>
                    &nbsp; {item}
                </div>
                """,
                unsafe_allow_html=True,
            )

        # DUKUNGAN PEMULIHAN CHIKUNGUNYA

        if penyakit == "CHIKUNGUNYA":

            st.markdown("---")
            st.markdown("## Dukungan Pemulihan")

            for item in DUKUNGAN_PEMULIHAN:
                st.markdown(f"- {item}")

        # INFORMASI PENTING

        st.markdown(
            """
            <div class="notice">
                <b>Informasi penting</b><br>
                Informasi ini bersifat edukasi dan bukan pengganti
                pemeriksaan atau diagnosis tenaga kesehatan.
                Jika mengalami gejala atau kondisi memburuk,
                segera konsultasikan ke fasilitas kesehatan.
            </div>
            """,
            unsafe_allow_html=True,
        )

    tampilkan_footer()


# ============================================================
# HALAMAN PENCEGAHAN
# ============================================================

elif menu == "Pencegahan":

    header_halaman(
        "EDUKASI KESEHATAN",
        "Pencegahan dan Pemulihan",
        "Lindungi diri dan keluarga dari DBD serta Chikungunya "
        "melalui langkah pencegahan yang tepat.",
    )

    # ========================================================
    # BANNER PEMBUKA
    # ========================================================

    st.markdown(
        """
        <div style="
            background:linear-gradient(120deg,#087F70,#19A58D);
            padding:30px;
            border-radius:20px;
            color:white;
            margin-bottom:25px;
        ">
            <div style="font-size:42px;">🛡️</div>
            <h2 style="
                color:white;
                font-size:27px;
                font-weight:800;
                margin-bottom:8px;
            ">
                Cegah Sebelum Terlambat
            </h2>
            <p style="
                color:#E8FFFA;
                font-size:15px;
                line-height:1.7;
                margin-bottom:0;
            ">
                DBD dan Chikungunya sama-sama dapat ditularkan
                melalui gigitan nyamuk Aedes. Menjaga kebersihan
                lingkungan dan mencegah gigitan nyamuk merupakan
                langkah penting untuk mengurangi risiko penularan.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ========================================================
    # BAGIAN 3M PLUS
    # ========================================================

    st.markdown("## 🌿 Gerakan 3M Plus")

    st.write(
        "Lakukan langkah 3M Plus secara rutin untuk membantu "
        "mengurangi tempat perkembangbiakan nyamuk."
    )

    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:

        with st.container(border=True):

            st.markdown(
                "<div style='font-size:38px;text-align:center;'>🪣</div>",
                unsafe_allow_html=True,
            )

            st.subheader("1. Menguras")

            st.write(
                "Bersihkan dan kuras tempat penampungan air secara "
                "rutin, seperti bak mandi dan wadah air."
            )

            st.caption("Fokus: Menghilangkan jentik nyamuk.")

    with col2:

        with st.container(border=True):

            st.markdown(
                "<div style='font-size:38px;text-align:center;'>🛢️</div>",
                unsafe_allow_html=True,
            )

            st.subheader("2. Menutup")

            st.write(
                "Tutup rapat tempat penampungan air agar nyamuk "
                "tidak dapat masuk dan berkembang biak."
            )

            st.caption("Fokus: Mencegah nyamuk bertelur.")

    with col3:

        with st.container(border=True):

            st.markdown(
                "<div style='font-size:38px;text-align:center;'>♻️</div>",
                unsafe_allow_html=True,
            )

            st.subheader("3. Mendaur Ulang")

            st.write(
                "Manfaatkan kembali atau singkirkan barang bekas "
                "yang berpotensi menampung air hujan."
            )

            st.caption("Fokus: Mengurangi tempat sarang nyamuk.")

    # ========================================================
    # LANGKAH PLUS
    # ========================================================

    st.markdown("---")
    st.markdown("## ✨ Langkah Plus Perlindungan Diri")

    st.write(
        "Selain 3M, lakukan beberapa tindakan berikut untuk "
        "mengurangi risiko gigitan nyamuk."
    )

    plus = [
        (
            "🧴",
            "Gunakan losion antinyamuk",
            "Gunakan produk antinyamuk sesuai petunjuk pemakaian.",
        ),
        (
            "🪟",
            "Pasang kasa pada jendela",
            "Kasa dapat membantu mencegah nyamuk masuk ke dalam rumah.",
        ),
        (
            "🛏️",
            "Gunakan kelambu",
            "Gunakan kelambu saat tidur, terutama jika diperlukan.",
        ),
        (
            "👕",
            "Gunakan pakaian tertutup",
            "Pilih pakaian yang membantu melindungi kulit dari gigitan nyamuk.",
        ),
        (
            "🏡",
            "Periksa lingkungan rumah",
            "Periksa pot, wadah, talang, dan tempat lain yang dapat menampung air.",
        ),
        (
            "🧹",
            "Jaga kebersihan lingkungan",
            "Bersihkan halaman dan singkirkan barang yang tidak digunakan.",
        ),
    ]

    for i in range(0, len(plus), 2):

        col1, col2 = st.columns(2, gap="medium")

        for col, item in zip([col1, col2], plus[i : i + 2]):

            with col:

                with st.container(border=True):

                    st.markdown(f"### {item[0]} {item[1]}")

                    st.write(item[2])

    # ========================================================
    # TIPS BERDASARKAN PENYAKIT
    # ========================================================

    st.markdown("---")
    st.markdown("## 🦠 Edukasi Berdasarkan Penyakit")

    tab_dbd, tab_chik = st.tabs(
        [
            "🩸 Pencegahan DBD",
            "🩺 Pencegahan Chikungunya",
        ]
    )

    with tab_dbd:

        st.markdown("### Kenali dan Cegah DBD")

        st.write(
            "Demam Berdarah Dengue disebabkan oleh virus dengue "
            "yang ditularkan melalui gigitan nyamuk Aedes yang terinfeksi."
        )

        st.markdown("#### Langkah yang dapat dilakukan")

        langkah_dbd = [
            "Melakukan pemeriksaan jentik secara rutin di lingkungan rumah.",
            "Menguras dan menutup tempat penampungan air.",
            "Mengelola barang bekas yang dapat menampung air.",
            "Melindungi diri dari gigitan nyamuk.",
            "Segera mencari pertolongan medis jika mengalami gejala atau tanda bahaya.",
        ]

        for item in langkah_dbd:
            st.markdown(f"- {item}")

        st.warning(
            "Waspadai tanda bahaya seperti nyeri perut hebat, muntah "
            "terus-menerus, perdarahan, sesak napas, atau tubuh sangat lemah."
        )

    with tab_chik:

        st.markdown("### Kenali dan Cegah Chikungunya")

        st.write(
            "Chikungunya disebabkan oleh virus Chikungunya yang "
            "ditularkan melalui gigitan nyamuk Aedes yang terinfeksi."
        )

        st.markdown("#### Langkah yang dapat dilakukan")

        langkah_chik = [
            "Menghilangkan tempat perkembangbiakan nyamuk di sekitar rumah.",
            "Menggunakan pelindung dari gigitan nyamuk.",
            "Menjaga kebersihan lingkungan dan tempat penampungan air.",
            "Menggunakan pakaian yang membantu melindungi kulit.",
            "Berkonsultasi dengan tenaga kesehatan jika mengalami gejala.",
        ]

        for item in langkah_chik:
            st.markdown(f"- {item}")

        st.info(
            "Penderita yang sedang mengalami Chikungunya juga perlu "
            "menghindari gigitan nyamuk agar nyamuk tidak mengambil virus "
            "dari penderita dan menularkannya kepada orang lain."
        )

    # ========================================================
    # DUKUNGAN PEMULIHAN CHIKUNGUNYA
    # ========================================================

    st.markdown("---")
    st.markdown("## 💚 Dukungan Pemulihan Chikungunya")

    st.write(
        "Pemulihan Chikungunya dapat membutuhkan waktu, terutama "
        "jika nyeri sendi berlangsung cukup lama. Berikut beberapa "
        "dukungan pemulihan yang dapat diperhatikan."
    )

    with st.container(border=True):

        for item in DUKUNGAN_PEMULIHAN:
            st.markdown(f"- {item}")

    st.info(
        "Informasi di atas merupakan dukungan pemulihan, bukan pengganti "
        "pengobatan. Konsultasikan penggunaan obat atau bahan alami "
        "kepada tenaga kesehatan."
    )

    # ========================================================
    # BAHAN ALAMI DARI MATERI POSTER
    # ========================================================

    with st.expander("🌱 Lihat bahan alami yang disebutkan dalam poster"):

        st.write(
            "Berikut bahan yang tercantum dalam materi poster "
            "yang digunakan pada aplikasi:"
        )

        for item in BAHAN_PENDUKUNG_POSTER:
            st.markdown(f"- {item}")

        st.warning(CATATAN_MEDIS)

    # ========================================================
    # TANDA BAHAYA
    # ========================================================

    st.markdown("---")
    st.markdown("## 🚨 Kapan Harus Segera ke Fasilitas Kesehatan?")

    st.write(
        "Jangan menunda pemeriksaan apabila mengalami salah satu " "kondisi berikut."
    )

    tanda_bahaya = [
        "Nyeri perut hebat.",
        "Muntah terus-menerus.",
        "Perdarahan dari hidung atau gusi.",
        "Muntah darah atau BAB berwarna hitam.",
        "Tubuh sangat lemah atau gelisah.",
        "Sesak napas.",
        "Tangan dan kaki terasa dingin.",
        "Kondisi semakin memburuk.",
    ]

    with st.container(border=True):

        for i in range(0, len(tanda_bahaya), 2):

            col1, col2 = st.columns(2)

            with col1:
                st.error(f"⚠️ {tanda_bahaya[i]}")

            if i + 1 < len(tanda_bahaya):

                with col2:
                    st.error(f"⚠️ {tanda_bahaya[i + 1]}")

    st.markdown(
        """
        <div class="danger">
            <b>Perhatian!</b><br>
            Jika muncul tanda bahaya, segera cari pertolongan medis
            atau datang ke fasilitas kesehatan terdekat.
            Jangan hanya mengandalkan hasil pemeriksaan aplikasi.
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ========================================================
    # FOOTER
    # ========================================================

    tampilkan_footer()
