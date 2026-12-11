# LIVE Bolo

Panggung 3D interaktif untuk TikTok LIVE. Bolo dan asistennya membaca komentar, menjawab dengan suara, dan bereaksi terhadap gift.

## Memasang (Windows, Python 3.12)

```powershell
python -m venv lingkungan
lingkungan\Scripts\python -m pip install -r requirements.txt
lingkungan\Scripts\python rekam.py
```

Perintah terakhir merekam suara untuk jawaban tetap (perlu internet).

## Menjalankan

- `MULAI.bat`: mencoba di laptop.
- `SIARAN.bat`: membuka layar siaran tegak dan panel kendali. Tidak memulai LIVE.

Cara lengkap ada di [PANDUAN.md](PANDUAN.md). Alat yang dipakai ada di [ALAT.md](ALAT.md).

## Isi

| Berkas | Fungsi |
|---|---|
| `server.py` | Server lokal, antrean, dan suara |
| `otak.py`, `layanan.py`, `ngelantur.py` | Jawaban Bolo dan penyaring komentar |
| `hadiah.py` | Reaksi gift |
| `penanya.py` | Memilih avatar penanya dari nama |
| `tiktok.py` | Membaca komentar LIVE (pustaka tidak resmi, tanpa kata sandi) |
| `web/` | Panggung 3D dan panel |
| `uji_otak.py` | Uji jawaban |

`ekspor.py` membutuhkan proyek `bolo-kit`, yang tidak ada di repo ini.
