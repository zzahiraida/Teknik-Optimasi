# FLOWOPT — CEGA vs MFO Dashboard
Dashboard Streamlit bergaya professional pastel (baby blue, pink sky, teks hitam) untuk menampilkan hasil notebook penelitian CEGA vs MFO.
## 1. Siapkan file hasil dari notebook
Jalankan notebook sampai cell terakhir yang mengekspor CSV ke folder Google Drive `Project Teknik Optimasi/Hasil_Project`.
Unggah file CSV berikut pada sidebar dashboard:
- `Perbandingan_Artikel1.csv`
- `Perbandingan_Artikel2.csv`
- `Perbandingan_Taillard.csv`
- `Hasil_CEGA_Taillard.csv`
- `Hasil_MFO_Taillard.csv`
- `Hasil_Wilcoxon.csv`
- `Hasil_CEGA_Artikel1.csv`
- `Hasil_MFO_Artikel1.csv`
Alternatif: buat folder `data` di samping `app.py`, lalu letakkan CSV di dalamnya.
## 2. Instalasi
Disarankan menggunakan Python 3.10 atau lebih baru
```bash
python -m venv .venv
```
Windows:
```bash
.venv\Scripts\activate
```
Install dependensi:
```bash
pip install -r requirements.txt
```
## 3. Jalankan dashboard
```bash
streamlit run app.py
```
Dashboard akan terbuka di browser.

## Isi dashboard
- Overview: ringkasan penelitian, gap, dan pemenang per instance.
- Benchmark Taillard: makespan dan gap CEGA vs MFO per instance.
- Artikel 1 & 2: tabel dan grafik perbandingan.
- Uji Statistik: tabel Wilcoxon dan p-value.
- Data: peninjauan seluruh CSV yang diunggah.