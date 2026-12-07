# OSPAN WebGIS Laut Arafura

Ini adalah prototipe awal dashboard Streamlit dengan 8 bagian sesuai luaran OSPAN Kasus 20.

## Menjalankan di Windows

1. Buka Miniconda Prompt.
2. Aktifkan environment:
   `conda activate webgis_arafura`
3. Masuk ke folder proyek:
   `cd path\ke\OSPAN_WEBGIS_ARAFURA`
4. Pasang dependensi:
   `pip install -r requirements.txt`
5. Jalankan:
   `streamlit run app.py`

## Catatan penting

- Peta awal menampilkan peta dasar dan batas wilayah kajian 133–141 BT, 5–10 LS.
- Data batimetri, SST, klorofil-a, arus, angin, SLA, dan GLORYS belum dimasukkan.
- Semua tempat yang bertuliskan menunggu data adalah placeholder, bukan hasil penelitian.
- Jangan mengisi angka hasil analisis sebelum data asli diunduh, diproses, dan divalidasi.
- File data besar sebaiknya tidak langsung dimasukkan ke GitHub; gunakan data turunan/terkompresi seperlunya.
