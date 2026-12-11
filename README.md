# LIVE Bolo

[![Uji](https://github.com/AnggiAllied/bolo-live/actions/workflows/uji.yml/badge.svg)](https://github.com/AnggiAllied/bolo-live/actions/workflows/uji.yml)

Panggung 3D interaktif untuk TikTok LIVE. Bolo dan asistennya membaca komentar penonton, menjawab dengan suara, dan bereaksi terhadap gift secara langsung.

<p align="center"><img src="docs/pratinjau.png" alt="Asisten dan Bolo di panggung LIVE" width="420"></p>

## Fitur

- **Tanya jawab langsung** seputar jasa, kuliah, informatika, cita-cita, dan obrolan santai.
- **Karakter 3D berekspresi** dengan suara dan teks per kata.
- **20 reaksi gift**, ditambah reaksi cadangan untuk gift lain.
- **Avatar penanya** dipilih dari perkiraan nama.
- **Penyaring komentar** untuk kata kasar, tautan, dan nomor telepon.
- **Panel kendali** untuk memilih komentar, berbicara lewat Bolo, dan menjeda siaran.

## Cara kerja

```mermaid
flowchart LR
    A[Komentar dan gift TikTok] --> B[tiktok.py]
    P[Panel kendali] --> C
    B --> C[server.py: saring dan antre]
    C --> D[otak.py: pilih jawaban]
    D --> E[edge-tts: buat suara]
    E --> F[Panggung three.js]
    F --> G[TikTok LIVE Studio]
```

Jawaban berasal dari daftar yang ditulis sendiri, bukan model AI.

## Kebutuhan

- Windows 10 atau 11
- Python 3.12
- Google Chrome
- Koneksi internet
- TikTok LIVE Studio, untuk siaran

## Pemasangan

1. Pasang [Python 3.12](https://www.python.org/downloads/) dan centang **Add python.exe to PATH**.
2. Unduh repo ini lewat **Code > Download ZIP**, lalu ekstrak.
3. Klik dua kali `PASANG.bat` dan tunggu sampai selesai.

`PASANG.bat` membuat folder `lingkungan`, mengunduh pustaka, dan merekam suara jawaban. Cukup dijalankan sekali.

## Menjalankan

| Perintah | Kegunaan |
|---|---|
| `PASANG.bat` | Memasang kebutuhan, sekali saja |
| `MULAI.bat` | Mencoba di laptop |
| `SIARAN.bat` | Membuka layar siaran dan panel, tanpa memulai LIVE |

Petunjuk lengkap ada di [panduan](docs/PANDUAN.md).

## Struktur

```text
bolo-live/
|-- server.py        Server lokal, antrean, dan suara
|-- tiktok.py        Pembaca komentar dan gift LIVE
|-- otak.py          Penyaring dan pemilih jawaban
|-- layanan.py       Jawaban jasa, kuliah, informatika, cita-cita
|-- ngelantur.py     Jawaban obrolan santai
|-- hadiah.py        Reaksi gift
|-- penanya.py       Pemilih avatar penanya
|-- rekam.py         Perekam suara jawaban
|-- ekspor.py        Ekspor model Blender (perlu bolo-kit)
|-- atlas.py         Pembuat tekstur wajah (perlu bolo-kit)
|-- uji_otak.py      Uji jawaban
|-- web/             Panggung 3D dan panel
`-- docs/            Dokumentasi
```

## Pengujian

```powershell
python uji_otak.py
python penanya.py
```

## Privasi dan batasan

- Server hanya bisa dibuka dari laptop yang menjalankannya.
- Kata sandi TikTok tidak pernah diminta. Nama akun dikirim ke layanan penanda tangan TikTokLive.
- Teks yang diucapkan, termasuk komentar, dikirim ke layanan suara Microsoft Edge.
- Pembaca TikTok tidak resmi dan bisa berhenti bekerja kalau TikTok berubah.

## Dokumentasi

- [Panduan siaran](docs/PANDUAN.md)
- [Alat yang dipakai](docs/ALAT.md)
- [Komponen pihak ketiga](docs/PIHAK_KETIGA.md)

## Hak cipta

Karakter, model, dan isi Bolo adalah milik Bolo Joki. Belum ada lisensi penggunaan ulang. Komponen pihak ketiga mengikuti lisensinya masing-masing.
