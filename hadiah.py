"""Daftar gift TikTok dan reaksinya. Ubah ucapan di sini, lalu jalankan: python rekam.py
(id efek di panggung.js, nama Indonesia, nama lain/Inggris, koin, emoji, keterangan singkat, ucapan)
Harga koin: fortuneidn.com 29 Apr 2026 dan ttcalculator.net Jul 2026; hanya dipakai sebagai patokan, TikTok bisa mengubahnya."""

DAFTAR = [
 ('mawar', 'Mawar', ['rose'], 1, '🌹', 'Bolo salting', [('bolo', 'Mawar? Buat aku? Aduh, kacamataku langsung berembun.', 'girang')]),
 ('kopi', 'Kopi', ['coffee'], 1, '☕', 'Bolo melek', [('bolo', 'Kopi masuk! Mataku langsung seratus watt!', 'kaget')]),
 ('tiktok', 'TikTok', [], 1, '🎵', 'Goyang kilat', [('cewek', 'Musik! Ayo goyang, Bolo!', 'girang')]),
 ('eskrim', 'Kerucut Es Krim', ['ice cream cone', 'es krim'], 1, '🍦', 'Beku sebentar', [('bolo', 'Dingin! Otakku nge-lag sebentar.', 'kaget')]),
 ('jarihati', 'Jari Hati', ['finger heart'], 5, '💜', 'Banjir cinta', [('cewek', 'Sayang kamu juga! Tapi tugasnya tetap dikerjain, ya.', 'senang')]),
 ('padang', 'Nasi Padang', [], 5, '🍛', 'Makan dulu', [('bolo', 'Nasi Padang! Konsultasi ditunda, kita makan dulu!', 'girang'), ('cewek', 'Rendangnya punya aku!', 'jahil')]),
 ('sate', 'Sate', ['satay'], 10, '🍢', 'Pesta sate', [('bolo', 'Sate datang! Tusuknya buat nusuk deadline.', 'ketawa')]),
 ('rosa', 'Rosa', [], 10, '🌺', 'Hujan bunga', [('cewek', 'Cantik banget! Ini buat aku, kan? Bukan buat Bolo.', 'girang')]),
 ('donat', 'Donat', ['doughnut', 'donut'], 30, '🍩', 'Hujan donat', [('bolo', 'Donat! Bolong tengahnya, kayak dompetku.', 'ketawa')]),
 ('origami', 'Origami', ['paper crane', 'bangau kertas'], 99, '🕊️', 'Burung terbang', [('bolo', 'Indah banget. Ini pasti dari kertas skripsi yang ditolak.', 'mikir')]),
 ('konfeti', 'Konfeti', ['confetti'], 100, '🎉', 'Pesta wisuda', [('bolo', 'Pesta wisuda! Selamat, kamu lulus jadi sahabat Bolo!', 'girang')]),
 ('corgi', 'Corgi', [], 299, '🐶', 'Anjing lucu lewat', [('cewek', 'Ya ampun, gemes banget! Bolo, kita pelihara, ya?', 'girang'), ('bolo', 'Boleh. Asal dia bisa ngerjain laporan.', 'jahil')]),
 ('balon', 'Balon Joget', ['dancing balloon'], 300, '🎈', 'Joget bareng', [('bolo', 'Balon joget? Oke, siap-siap, pinggangku bunyi!', 'girang')]),
 ('uang', 'Senjata Uang', ['money gun'], 500, '💸', 'Hujan uang', [('bolo', 'Hujan uang! Akhir bulanku selamat!', 'girang'), ('cewek', 'Bagi dua, Bolo!', 'kaget')]),
 ('angsa', 'Angsa', ['swan'], 699, '🦢', 'Angsa terbang', [('cewek', 'Angsa! Anggun banget, nggak kayak Bolo.', 'jahil')]),
 ('galaksi', 'Galaksi', ['galaxy'], 1000, '✨', 'Masuk galaksi', [('bolo', 'Wah, kita di luar angkasa! Di sini nggak ada deadline!', 'kaget'), ('cewek', 'Sinyal juga nggak ada, Bolo!', 'kaget')]),
 ('kembangapi', 'Kembang Api', ['fireworks'], 1088, '🎆', 'Kembang api', [('bolo', 'Kembang api! Rasanya kayak tugas akhir di-acc!', 'girang')]),
 ('paus', 'Paus Menyelam', ['whale diving'], 2150, '🐳', 'Paus raksasa', [('bolo', 'Ada paus lewat! Tolong, ini kamar, bukan laut!', 'kaget'), ('cewek', 'Makasih banyak! Ini besar banget!', 'girang')]),
 ('singa', 'Singa', ['lion'], 29999, '🦁', 'Raja datang', [('bolo', 'Singa! Semua berdiri! Raja kita sudah datang!', 'kaget'), ('cewek', 'Makasih banyak, Kak! Aku sampai merinding!', 'girang')]),
 ('semesta', 'TikTok Universe', ['universe', 'tiktok universe'], 44999, '🚀', 'Semesta Bolo', [('bolo', 'Semesta! Aku nggak bisa ngomong apa-apa. Makasih banyak, beneran!', 'kaget'), ('cewek', 'Bolo nangis, guys! Aku juga!', 'girang')]),
]
# gift yang tidak ada di daftar: reaksi menurut jumlah koin
LAIN = [
 (1, 'lain1', '💝', [('bolo', 'Makasih hadiahnya! Kamu aku dahulukan, ya.', 'senang')]),
 (10, 'lain10', '🎁', [('bolo', 'Wah, dapat hadiah! Asisten, goyang dulu!', 'girang')]),
 (100, 'konfeti', '🎉', [('bolo', 'Hadiahnya besar! Makasih banyak, kita rayain!', 'girang')]),
 (1000, 'kembangapi', '🎆', [('bolo', 'Besar banget! Makasih, makasih, makasih!', 'kaget'), ('cewek', 'Ini beneran? Makasih banyak, Kak!', 'girang')]),
]
_cari = {n.lower(): g for g in DAFTAR for n in [g[1]] + g[2]}


def cari(nama, koin=0):
    """-> dict(efek, nama, koin, emoji, ucapan)"""
    g = _cari.get((nama or '').strip().lower())
    if g and not (koin and koin >= g[3] * 20):            # nama sama tetapi harganya jauh beda (misalnya Mawar 500 koin) = gift lain
        return dict(efek=g[0], nama=g[1], koin=koin or g[3], emoji=g[4], ucapan=g[6])
    koin = max(1, koin or 1); t = [x for x in LAIN if koin >= x[0]][-1]
    return dict(efek=t[1], nama=(nama or 'hadiah')[:24], koin=koin, emoji=t[2], ucapan=t[3])


def semua():
    for g in DAFTAR: yield from g[6]
    for x in LAIN: yield from x[3]
