import streamlit as st
import folium
from streamlit_folium import st_folium
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from pathlib import Path

# ============================================================
# OSPAN WEBGIS - LAUT ARAFURA
# Template awal. Hasil ilmiah belum diisi sampai data asli
# diunduh, diproses, dan divalidasi.
# ============================================================

st.set_page_config(
    page_title="Arafura Ocean Dashboard | OSPAN",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Warna dan gaya
st.markdown("""
<style>
.block-container {padding-top: 1.5rem; padding-bottom: 2rem;}
.hero {
  padding: 1.4rem 1.6rem; border-radius: 16px;
  background: linear-gradient(115deg, #073B4C 0%, #087E8B 55%, #18A6A6 100%);
  color: white; margin-bottom: 1.2rem;
}
.hero h1 {color:white; margin:0; font-size:2rem;}
.hero p {color:#E4F4F5; margin:.45rem 0 0 0;}
.small-note {color:#687782; font-size:.85rem;}
.metric-card {
  border:1px solid rgba(120,140,150,.25); border-radius:12px;
  padding:14px 16px; min-height:100px;
}
.section-note {
  background:rgba(8,126,139,.08); border-left:4px solid #087E8B;
  padding:12px 14px; border-radius:7px; margin:8px 0 16px 0;
}
</style>
""", unsafe_allow_html=True)

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"

# Navigasi
pages = [
    "01 · Ringkasan",
    "02 · Peta interaktif",
    "03 · Stasiun & deret waktu",
    "04 · Prediksi vs hasil",
    "05 · Uji klaim",
    "06 · Kalkulator bagaimana-jika",
    "07 · Skenario H8",
    "08 · Metode & data",
]
with st.sidebar:
    st.markdown("## 🌊 ARAFURA OCEAN")
    st.caption("OSPAN · KASUS 20")
    page = st.radio("NAVIGASI", pages, label_visibility="collapsed")
    st.divider()
    st.markdown("**Wilayah kajian**")
    st.write("133–141° BT")
    st.write("5–10° LS")
    st.caption("Paparan Arafura dan tepi paparan selatan Papua")
    st.divider()
    st.caption("Versi prototipe — data penelitian belum dimasukkan.")

st.markdown("""
<div class="hero">
  <h1>ARAFURA OCEAN DASHBOARD</h1>
  <p>Analisis tidal mixing, upwelling, dan distribusi klorofil-a di Laut Arafura</p>
</div>
""", unsafe_allow_html=True)

def section(title, subtitle=None):
    st.header(title)
    if subtitle:
        st.markdown(f'<div class="small-note">{subtitle}</div>', unsafe_allow_html=True)

def data_status(filename):
    p = DATA / filename
    return p.exists(), p

def empty_notice(message):
    st.info(message)

def placeholder_chart(title, message="Grafik akan muncul setelah data asli dimasukkan."):
    st.subheader(title)
    st.info(message)

def make_map():
    m = folium.Map(
        location=[-7.5, 137],
        zoom_start=6,
        tiles=None,
        control_scale=True
    )
    folium.TileLayer(
        tiles="CartoDB positron",
        name="Peta dasar",
        control=True
    ).add_to(m)
    folium.TileLayer(
        tiles="OpenStreetMap",
        name="OpenStreetMap",
        control=True
    ).add_to(m)
    folium.Rectangle(
        bounds=[[-10, 133], [-5, 141]],
        color="#E4572E",
        weight=2,
        fill=True,
        fill_opacity=0.04,
        tooltip="Batas wilayah kajian OSPAN Kasus 20"
    ).add_to(m)
    folium.Marker(
        [-7.5, 137],
        tooltip="Wilayah kajian Laut Arafura",
        popup="Paparan Arafura dan tepi paparan selatan Papua"
    ).add_to(m)
    folium.LayerControl(collapsed=False).add_to(m)
    return m

# 01 RINGKASAN
if page == pages[0]:
    section("Ringkasan penelitian", "Halaman pembuka untuk menjelaskan tujuan, ruang lingkup, dan hasil utama penelitian.")
    st.markdown("""
    <div class="section-note">
    <b>Pertanyaan utama:</b> Apakah tingginya klorofil-a di Laut Arafura pada musim timur
    lebih berkaitan dengan upwelling, pengadukan pasut, atau kombinasi keduanya?
    </div>
    """, unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    c1.metric("Wilayah kajian", "Laut Arafura")
    c2.metric("Batas longitude", "133–141° BT")
    c3.metric("Batas latitude", "5–10° LS")
    st.subheader("Tujuan analisis")
    st.write(
        "Mengidentifikasi pola spasial dan musiman klorofil-a, lalu menguji keterkaitannya "
        "dengan tidal mixing dan proses upwelling menggunakan data oseanografi."
    )
    st.subheader("Status hasil penelitian")
    empty_notice("Kesimpulan ilmiah belum ditampilkan. Masukkan dan olah dataset asli terlebih dahulu agar tidak ada angka atau klaim yang dibuat-buat.")
    st.subheader("Komponen analisis")
    cols = st.columns(4)
    for col, name in zip(cols, ["Tidal mixing", "Upwelling / Ekman", "Stratifikasi (φ)", "Muka laut & monsun"]):
        with col:
            st.markdown(f'<div class="metric-card"><b>{name}</b><p class="small-note">Menunggu hasil pengolahan data</p></div>', unsafe_allow_html=True)

# 02 PETA
elif page == pages[1]:
    section("Peta interaktif", "Peta dasar wilayah kajian. Layer ilmiah akan diaktifkan setelah raster atau data spasial hasil olahan tersedia.")
    left, right = st.columns([3, 1])
    with right:
        st.subheader("Layer data")
        layer_choices = st.multiselect(
            "Pilih layer yang ingin ditampilkan",
            ["Batimetri GEBCO", "Arus pasut TPXO/FES", "Suhu permukaan laut", "Klorofil-a", "Angin ERA5", "Transport Ekman", "Tidal front (h/U³)", "Ekman pumping (wE)"],
            default=[]
        )
        date_choice = st.selectbox("Periode tampilan", ["Pilih setelah periode data ditetapkan", "Musim barat", "Musim timur", "Perbandingan musiman"])
        st.caption("Pilihan layer ini merupakan rancangan antarmuka. Layer belum terhubung ke data.")
    with left:
        st_folium(make_map(), use_container_width=True, height=620, returned_objects=[])
    st.caption("Batas wilayah: 133–141° BT dan 5–10° LS. Peta dasar memerlukan koneksi internet.")
    if layer_choices:
        empty_notice("Layer dipilih: " + ", ".join(layer_choices) + ". File data terkait belum tersedia/terhubung.")

# 03 STASIUN & DERET WAKTU
elif page == pages[2]:
    section("Stasiun dan deret waktu", "Tempat menampilkan perubahan parameter terhadap waktu serta hasil analisis deret waktu.")
    st.markdown("**Jenis analisis yang direncanakan**")
    topics = st.tabs(["Muka laut & pasut", "SST & klorofil-a", "Angin & arus", "Spektrum & korelasi"])
    with topics[0]:
        placeholder_chart("Elevasi muka laut", "Tampilkan data mentah, hasil filter, residu, dan hasil analisis harmonik setelah data stasiun/model tersedia.")
    with topics[1]:
        placeholder_chart("SST dan klorofil-a bulanan", "Tampilkan klimatologi bulanan, anomali, dan variasi antar-tahun.")
    with topics[2]:
        placeholder_chart("Angin dan arus", "Tampilkan komponen u/v, kecepatan, arah, serta transport Ekman.")
    with topics[3]:
        placeholder_chart("Spektrum, harmonik, dan lag-korelasi", "Hasil dihitung dari data aktual; jangan menggunakan angka contoh sebagai hasil penelitian.")

# 04 PREDIKSI VS HASIL
elif page == pages[3]:
    section("Prediksi vs hasil", "Membandingkan prediksi kuantitatif yang ditetapkan pada proposal H3 dengan hasil pengolahan.")
    st.subheader("Format perbandingan")
    st.dataframe(pd.DataFrame({
        "Prediksi H3": ["Akan diisi dari proposal kelompok", "Akan diisi dari proposal kelompok", "Akan diisi dari proposal kelompok"],
        "Hasil data": ["Menunggu pengolahan", "Menunggu pengolahan", "Menunggu pengolahan"],
        "Selisih": ["—", "—", "—"],
        "Penjelasan": ["Belum tersedia", "Belum tersedia", "Belum tersedia"]
    }), use_container_width=True, hide_index=True)
    empty_notice("Isi prediksi H3 terlebih dahulu. Setelah pengolahan selesai, masukkan hasil aktual dan jelaskan kesesuaiannya.")

# 05 UJI KLAIM
elif page == pages[4]:
    section("Uji klaim", "Menguji pernyataan: klorofil-a tinggi pada musim timur disebabkan upwelling, bukan pasut.")
    st.markdown("""
    <div class="section-note">
    <b>Klaim yang diuji</b><br>
    “Klorofil-a tinggi di Laut Arafura pada musim timur disebabkan upwelling, bukan pasut.”
    </div>
    """, unsafe_allow_html=True)
    st.subheader("Bukti yang perlu dibandingkan")
    st.write("1. Pola klorofil-a dengan suhu permukaan laut dan indikator upwelling.")
    st.write("2. Pola klorofil-a dengan parameter tidal mixing (h/U³) dan lokasi front.")
    st.write("3. Konsistensi pola spasial dan musiman antar-tahun.")
    decision = st.selectbox("Keputusan akhir (isi setelah analisis)", ["Belum diputuskan", "Benar", "Salah", "Benar sebagian"])
    st.caption("Jangan memilih keputusan sebelum bukti dari data dan perhitungan tersedia.")
    placeholder_chart("Bukti 1–3", "Peta dan grafik pendukung akan ditautkan di sini setelah hasil analisis tersedia.")

# 06 KALKULATOR
elif page == pages[5]:
    section("Kalkulator bagaimana-jika", "Simulasi sensitivitas sederhana. Nilai awal harus diambil dari data lokal hasil pengolahan, bukan angka tebakan.")
    st.warning("Versi ini belum terhubung ke parameter lokal. Gunakan sebagai rancangan antarmuka, bukan hasil ilmiah.")
    wind = st.slider("Perubahan kecepatan angin (%)", -50, 50, 0, 5)
    current = st.slider("Perubahan kecepatan arus pasut (%)", -50, 50, 0, 5)
    st.write(f"Perubahan angin yang dipilih: **{wind}%**")
    st.write(f"Perubahan arus pasut yang dipilih: **{current}%**")
    st.info("Setelah data dasar dan persamaan model ditentukan, slider ini akan dihubungkan ke perhitungan transport Ekman dan parameter h/U³.")

# 07 SKENARIO H8
elif page == pages[6]:
    section("Skenario tambahan H8", "Halaman untuk menjawab kondisi tambahan yang diberikan pada hari H8.")
    st.subheader("Skenario dari dosen")
    scenario = st.text_area("Masukkan teks skenario H8 di sini", placeholder="Tempelkan pertanyaan atau kondisi tambahan dari dosen...")
    st.subheader("Kerangka jawaban")
    st.write("- Kondisi awal dan data acuan")
    st.write("- Perubahan kondisi yang diberikan")
    st.write("- Perhitungan ulang menggunakan kerangka analisis yang sama")
    st.write("- Dampak terhadap mixing, upwelling, dan klorofil-a")
    st.caption("Belum ada jawaban kuantitatif sampai skenario resmi dan data acuan tersedia.")

# 08 METODE & DATA
elif page == pages[7]:
    section("Metode dan data", "Dokumentasi sumber data, pemrosesan, rumus, keterbatasan, dan pembagian kerja.")
    data_table = pd.DataFrame([
        ["Batimetri", "GEBCO", "Belum diunduh", "Kedalaman dan h/U³"],
        ["Pasut/arus pasut", "TPXO / FES", "Belum diunduh", "Kecepatan arus dan front pasut"],
        ["SLA", "CMEMS", "Belum diunduh", "Variasi muka laut"],
        ["SST", "OSTIA / MUR", "Belum diunduh", "Front suhu dan indikasi upwelling"],
        ["Klorofil-a", "CMEMS / NASA", "Belum diunduh", "Distribusi produktivitas"],
        ["Suhu/salinitas 3D", "GLORYS12", "Belum diunduh", "Densitas dan φ"],
        ["Angin", "ERA5", "Belum diunduh", "Wind stress dan Ekman"],
    ], columns=["Parameter", "Sumber", "Status", "Kegunaan"])
    st.dataframe(data_table, use_container_width=True, hide_index=True)
    st.subheader("Catatan metodologi")
    st.write("Cantumkan produk, ID dataset, versi, resolusi, domain, periode, tanggal unduh, langkah QC, satuan, dan referensi.")
    st.subheader("Pembagian kerja")
    st.write("Masukkan nama anggota dan tanggung jawab setelah pembagian kelompok disepakati.")
    st.subheader("Keterbatasan")
    st.write("Catat keterbatasan cakupan data, resolusi spasial-temporal, data hilang, asumsi, serta ketidakpastian.")

st.divider()
st.caption("ARAFURA OCEAN DASHBOARD · Prototipe awal. Seluruh hasil ilmiah wajib berasal dari data yang diunduh, diolah, dan dapat ditelusuri.")
