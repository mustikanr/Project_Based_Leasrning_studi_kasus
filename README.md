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

1. Siapkan dataset **Retailrocket recommender system dataset** (sumber asli publik di Kaggle). Dataset
   disertakan di repositori ini:
   - `Retailrocket recommender system dataset/events.csv` dan `category_tree.csv` tersimpan apa adanya.
   - `item_properties_part1.csv` (484 MB) dan `item_properties_part2.csv` (409 MB) melebihi batas 100 MB
     per berkas GitHub, sehingga disimpan sebagai potongan terkompresi di `data_terkompres/`.
     Satukan kembali dengan menjalankan dari akar repositori: `python siapkan_dataset.py`
     (hasilnya diperiksa dengan SHA-256 dan identik dengan berkas asli).
2. Pasang pustaka: `pip install pandas numpy scipy matplotlib lightgbm jupyter`
3. Buka dan jalankan notebook **berurutan** (01 → 04) dari folder `coding/`. Setiap notebook memakai
   keluaran notebook sebelumnya di `coding/output/`.

## Catatan

- Seed acak yang dipakai: 42.
- Notebook 01 membutuhkan RAM sekitar 3 GB.

## Lisensi dan atribusi

- **Dataset:** Retailrocket recommender system dataset (Retail Rocket), tersedia di Kaggle:
  https://www.kaggle.com/datasets/retailrocket/ecommerce-dataset. Dataset dilisensikan di bawah
  **CC BY-NC-SA 4.0** (atribusi, nonkomersial, berbagi serupa). Salinan di repositori ini hanya untuk
  keperluan akademik dan nonkomersial, dan tetap berlisensi sama.
- **Kode dan notebook** dibuat oleh Nuralifa Rezky Mustika (Magister Sains Data, Universitas Hasanuddin)
  untuk tugas Project-Based Learning mata kuliah Sains Data Bisnis dan Keuangan.
- **Artikel:** `Artikel TEKNOSI Mustika.docx` (format jurnal TEKNOSI) dan `Daftar Pustaka Artikel TEKNOSI.ris`
  (untuk diimpor ke Mendeley) ada di folder `artikel/`.
- **Lampiran integrasi AI:** `lampiran/Lampiran Integrasi AI.md` (peran AI pada ide, dataset, dan penulisan).
