"""Menyatukan kembali berkas item_properties yang dipotong dan dikompres.

GitHub menolak berkas di atas 100 MB, jadi item_properties_part1.csv dan
item_properties_part2.csv disimpan sebagai potongan .gz di folder data_terkompres/.
Jalankan dari akar repositori:  python siapkan_dataset.py
Hasilnya persis sama dengan berkas aslinya (diperiksa dengan SHA-256).
"""
import gzip
import hashlib
import shutil
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parent
TUJUAN = AKAR / "Retailrocket recommender system dataset"
SUMBER = AKAR / "data_terkompres"
SHA256 = {
    "item_properties_part1.csv": "30aad5aeca58b2dc27dcc73e1708565f5818e45adb3eb57401f91e87355b0b81",
    "item_properties_part2.csv": "d5e7d1a91dc40f522aeb596b267e6c87d8aed689a7192d12369cfb165eb987e5",
}

TUJUAN.mkdir(exist_ok=True)
for nama, sha_benar in SHA256.items():
    keluar = TUJUAN / nama
    bagian = sorted(SUMBER.glob(f"{nama}.gz.part-*"))
    if not bagian:
        sys.exit(f"Potongan {nama}.gz.part-* tidak ditemukan di {SUMBER}")
    gabungan = SUMBER / f"{nama}.gz.tmp"
    with open(gabungan, "wb") as w:
        for p in bagian:
            with open(p, "rb") as r:
                shutil.copyfileobj(r, w)
    h = hashlib.sha256()
    with gzip.open(gabungan, "rb") as r, open(keluar, "wb") as w:
        while blok := r.read(1 << 20):
            h.update(blok)
            w.write(blok)
    gabungan.unlink()
    if h.hexdigest() != sha_benar:
        keluar.unlink()
        sys.exit(f"Checksum {nama} tidak cocok; berkas dihapus. Unduh ulang potongannya.")
    print(f"OK  {nama}  ({keluar.stat().st_size:,} byte)")
print("Dataset siap di:", TUJUAN)
