# Panduan LIVE Bolo

## Mencoba di laptop

1. Jalankan `MULAI.bat`. Panggung dan panel terbuka di browser.
2. Di panggung, klik **MULAI** supaya suara boleh menyala.
3. Kirim komentar atau gift uji dari panel.

## Menyambungkan ke TikTok

Buka **Panel > Sambungan TikTok**, isi nama akun, lalu klik **Sambungkan**. Tidak perlu kata sandi. Bolo menunggu dan tersambung sendiri saat akun LIVE.

Uji baca tanpa panggung:

```powershell
lingkungan\Scripts\python tiktok.py nama_akun 40
```

## Siaran dengan TikTok LIVE Studio

1. Jalankan `SIARAN.bat`. Layar siaran dan panel terbuka, tetapi LIVE belum dimulai.
2. Di LIVE Studio, pilih tampilan **Portrait**.
3. Klik **Add source > Window capture**, lalu pilih **chrome.exe LIVE Bolo**.
4. Potong bilah judul dan pinggir jendela, lalu penuhkan ke bingkai.
5. Pastikan audio speaker menyala. Mikrofon boleh dimatikan.
6. Di pengaturan LIVE, isi judul dan kategori yang sesuai. Aktifkan **Content disclosure > Own brand** kalau mempromosikan usaha sendiri.
7. Tekan **Go LIVE**.

Jangan mengecilkan jendela **LIVE Bolo** ke taskbar, karena gambarnya membeku.

## Mendampingi siaran

| Fitur panel | Kegunaan |
|---|---|
| Bicara lewat Bolo | Mengetik kalimat untuk diucapkan Bolo atau asisten |
| Pilih komentar | Menjawab duluan atau membuang komentar |
| Jeda, Lewati, Kosongkan | Mengendalikan siaran saat darurat |

Pedoman TikTok menyebut siaran otomatis tanpa kehadiran kreator dapat kehilangan monetisasi, jadi tetap dampingi siarannya. Suara AI dilaporkan dilarang di LIVE jualan TikTok Shop.

## Mengubah isi

| Yang diubah | Berkas |
|---|---|
| Jawaban umum | `otak.py` (`BANK`) |
| Jawaban jasa, kuliah, dan cita-cita | `layanan.py` |
| Obrolan ngelantur | `ngelantur.py` |
| Gift dan ucapannya | `hadiah.py` |

Setelah mengubah kalimat, jalankan `lingkungan\Scripts\python rekam.py`.
