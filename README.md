# Sistem Rekomendasi Hybrid pada Data Retailrocket

Tugas Studi Kasus Bisnis dan Keuangan (Project-Based Learning), topik B: sistem rekomendasi hybrid
(collaborative filtering + content-based) dengan fokus pada masalah *cold start*.

## Isi repositori

| Notebook | Isi |
|---|---|
| `coding/01_pembersihan_analisis_data.ipynb` | Pembersihan data, EDA, pembagian latih/uji menurut waktu, analisis cold start, fitur item |
| `coding/02_protokol_evaluasi_eda_lanjutan.ipynb` | Protokol evaluasi: target relevan bertingkat, item sudah dilihat, skenario stok, batas atas, afinitas kategori, pengunjung ekstrem |
| `coding/03_model_dasar_hybrid.ipynb` | Popularitas, CF (item-kNN), CBF (afinitas kategori), hybrid dengan alpha per kelompok riwayat |
| `coding/04_reranker_shap_dampak_bisnis.ipynb` | Re-ranker LightGBM, penjelasan SHAP, ketahanan, dampak bisnis |

Hasil ringkas (CSV/JSON kecil) dan grafik ada di `coding/output/` dan `coding/output/grafik/`.
Keluaran besar (`*.csv.gz`) tidak disimpan di sini; notebook membuatnya kembali.

## Cara menjalankan ulang

1. Siapkan dataset **Retailrocket recommender system dataset** (tersedia publik di Kaggle). Dataset ini
   tidak disertakan di repositori karena ukurannya sekitar 1 GB (berkas terbesar 484 MB, melebihi batas
   100 MB per berkas GitHub). Penulis memakai salinan lokal di folder proyek. Letakkan folder
   `Retailrocket recommender system dataset/` (berisi `events.csv`, `category_tree.csv`,
   `item_properties_part1.csv`, `item_properties_part2.csv`) di akar repositori, sejajar dengan folder `coding/`.
2. Pasang pustaka: `pip install pandas numpy scipy matplotlib lightgbm jupyter`
3. Buka dan jalankan notebook **berurutan** (01 → 04) dari folder `coding/`. Setiap notebook memakai
   keluaran notebook sebelumnya di `coding/output/`.

## Catatan

- Seed acak yang dipakai: 42.
- Notebook 01 membutuhkan RAM sekitar 3 GB.
