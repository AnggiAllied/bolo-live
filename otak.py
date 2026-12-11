"""Otak LIVE Bolo: saring komentar, cocokkan topik, pilih jawaban. Tidak memakai internet.
jawab(nama, komentar) -> {'emosi','jawab','celetuk','topik'}   aman(teks) -> True/False"""
import random, re, ngelantur, layanan

# kata yang membuat komentar dilewati (kasar, seksual, SARA, judi, bahaya); dicek setelah huruf dinormalkan
KASAR = r'anj[iy]+ng|anjg|bangs[a]?t|bgst|babi|k[o]?nt[o]?l|m[e]?m[e]?k|ng[e]?nt[o]?t|jembut|pepek|titit|p[e]?l[a]?c[u]?r|lonte|perek|sange|bokep|porno|telanjang|bugil|colmek|coli|tolol|goblo[kg]|gblk|idiot|bajingan|kampret|keparat|jancu?k|asu|tai|cina|kafir|pki|negro|autis|cacat|slot|gacor|judol|judi|togel|maxwin|narkoba|sabu|ganja|bom|teroris|prabowo|jokowi|ganjar|anies|capres|partai|agama|islam|kristen|yahudi|israel|palestina|bunuh'
# curhatan berat: jangan dijadikan bahan lelucon
BERAT = r'bunuh diri|pengen mati|pengin mati|mau mati|ingin mati|mengakhiri hidup|nyilet|self ?harm|depresi|dilecehkan|diperkosa|kdrt'


def rapi(s, n=140):
    s = re.sub(r'https?://\S+|www\.\S+|\S+\.(com|id|net|xyz)\S*', '', s)
    s = re.sub(r'\+?\d[\d \-]{7,}', '', s)                       # nomor telepon
    s = re.sub(r'[^\w\s.,!?\'"%&()/-]', '', s); s = re.sub(r'_', ' ', s)
    s = re.sub(r'(.)\1{3,}', r'\1\1', s)
    return re.sub(r'\s+', ' ', s).strip()[:n]


def normal(s):
    s = s.lower()
    for a, b in zip('013457@$', 'oieastas'): s = s.replace(a, b) if re.search(r'[a-z]' + re.escape(a) + r'|' + re.escape(a) + r'[a-z]', s) else s
    return re.sub(r'[^a-z ]', '', re.sub(r'(.)\1{2,}', r'\1', s))


def berat(s): return bool(re.search(BERAT, s.lower()))


PENDEK = r'\b(asu|tai|coli|bom|babi|cina|pki|sabu|autis|agama|islam|tolol|sange)\b'     # harus kata utuh
PANJANG = '|'.join(x for x in KASAR.split('|') if x not in ('asu', 'tai', 'coli', 'bom', 'babi', 'cina', 'pki', 'sabu', 'autis', 'agama', 'islam', 'tolol', 'sange'))
RAPAT = r'anjing|bangsat|kontol|memek|ngentot|jembut|bajingan|jancuk|goblok|bokep|lonte'   # ditulis renggang: a n j i n g


def aman(s):
    n = normal(s); return not (re.search(PENDEK, n) or re.search(r'\b(' + PANJANG + r')', n) or re.search(RAPAT, n.replace(' ', '')))


def panggilan(nama):
    k = re.findall(r'[A-Za-z]{3,}', re.sub(r'[_\d.]+', ' ', nama)); return k[0].capitalize()[:12] if k and aman(k[0]) else 'Kak'


# topik: (pola, [(emosi, jawaban Bolo, celetuk cewek), ...])   {n} = nama
BANK = [
 ('skripsi', r'skripsi|tesis|\bta\b|tugas akhir|revisi|dosen|bimbing|sidang|\bbab\b|acc\b', [
  ('ketawa', 'Skripsi apa sinetron, {n}? Kok revisinya nggak tamat-tamat. Coba catat semua revisi dalam satu tabel, beresin satu-satu, terus tunjukin tabelnya ke dosenmu.', 'Besok tayang musim kedua, ya?'),
  ('jahil', 'Dosen itu kayak sinyal, {n}. Pas dicari hilang, pas nggak siap malah muncul. Kirim pesan singkat, sopan, dan langsung sebut kapan kamu bisa bimbingan.', 'Aku malah di-read doang, Bolo.'),
  ('semangat', 'Tenang, {n}, skripsi yang bagus itu skripsi yang selesai. Hari ini cukup satu halaman aja dulu. Satu halaman sehari, dua bulan kelar.', 'Kalau satu kata sehari, kapan?')]),
 ('laptop', r'laptop|komputer|\bpc\b|hang|lemot|\blag\b|ngelag|blue ?screen|\bmati\b|charger|wifi|internet|kuota|\bfile|\bilang\b|hilang|\bhp\b', [
  ('kaget', 'Aduh, {n}, laptopmu kayaknya lebih capek dari kamu. Copot charger, tahan tombol daya tiga puluh detik, terus colok lagi. Habis itu, simpan file di cloud, ya.', 'Laptopnya juga butuh liburan, Bolo.'),
  ('mikir', 'Nah, ini gejala penyakit namanya lupa nyimpen. Cek dulu folder sampah sama riwayat file, {n}. Sering kali masih ada di situ.', 'Kenangan mantan juga ada di situ.'),
  ('jahil', 'Laptopmu lemot, {n}? Itu tab browser-nya dua puluh, yang dibaca cuma satu. Tutup sisanya, dijamin dia napas lagi.', 'Yang sembilan belas itu buat nonton.')]),
 ('coding', r'coding|ngoding|koding|program|error|eror|\bbug\b|python|java|php|html|web|aplikasi|database|titik koma|script', [
  ('ketawa', 'Error itu bukan musuh, {n}. Dia cuma teman yang ngomongnya kasar. Baca baris pertama pesan error-nya pelan-pelan, biasanya jawabannya di situ.', 'Aku pernah nangis gara-gara titik koma.'),
  ('semangat', 'Semua programmer pernah bingung, {n}, bedanya cuma yang satu ngaku. Jelasin kodemu keras-keras ke bebek karet. Serius, sering ketemu salahnya.', 'Bebeknya tanda tangan kontrak dulu.'),
  ('jahil', 'Programku jalan tapi nggak tahu kenapa. Programmu nggak jalan, juga nggak tahu kenapa. Kita sama, {n}. Coba balikin ke versi terakhir yang jalan, lalu ubah satu hal aja.', 'Ini dokter apa pasien, sih?')]),
 ('deadline', r'deadline|besok|malam ini|nanti malam|telat|numpuk|belum (ngerjain|selesai|beres)|belom|mepet|tugas|\bpr\b|makalah|laporan|ppt|presentasi|ngumpul|dikumpul', [
  ('kaget', 'Besok, {n}? Santai banget, kayak tugasnya yang butuh kamu. Kerjain bagian paling gampang dua puluh menit dulu, nanti otakmu ikut panas.', 'Otaknya masih mode pesawat, Bolo.'),
  ('jahil', 'Tugas numpuk itu kayak cucian, {n}. Makin dilihatin, makin nambah. Pilih yang paling dekat deadline-nya, kerjain satu, coret, lanjut.', 'Cucianku juga belum, Bolo.'),
  ('semangat', 'Oke, {n}, tarik napas. Tulis semua tugasmu, kasih nomor, terus kerjain nomor satu aja dulu. Yang lain biarin antre, kayak kamu di sini.', 'Nomor satunya pasti rebahan.')]),
 ('kelompok', r'kelompok|teman sekelompok|beban|kerja sendiri|ditinggal|nggak ikut|numpang nama', [
  ('jahil', 'Kerja kelompok itu ilmu sulap, {n}. Anggotanya lima, yang kelihatan cuma satu. Bagi tugas tertulis di grup, kasih tenggat, biar kelihatan siapa yang ngilang.', 'Yang ngilang muncul pas foto.'),
  ('ketawa', 'Di setiap kelompok ada ketua, ada beban, ada yang kirim stiker doang. Kamu yang mana, {n}? Kalau kerja sendirian, bilang ke dosen baik-baik sebelum presentasi.', 'Aku tim stiker, maaf.')]),
 ('cinta', r'jomblo|pacar|mantan|gebetan|putus|\bcinta\b|sayang|naksir|crush|\bpdkt\b|selingkuh|nikah|jodoh|kangen|galau|ghosting|suka sama', [
  ('jahil', 'Tenang, {n}. Jodoh itu kayak update aplikasi, datangnya pas lagi nggak siap. Sekarang selesaiin tugasmu dulu, biar ada yang bisa dibanggain.', 'Yang update cuma mantannya, Bolo.'),
  ('sedih', 'Duh, {n}, sini duduk dulu. Nggak apa-apa sedih sebentar, asal jangan sambil stalking jam dua pagi. Minum air, tidur, besok kita move on bareng.', 'Aku stalking jam tiga, aman kan?'),
  ('ketawa', 'Kalau dia cuma nge-chat pas butuh tugas, itu bukan cinta, {n}. Itu klien. Minimal minta traktir, dong.', 'Klien aja bayar, Bolo.')]),
 ('uang', r'pinjam|pinjem|utang|hutang|duit|uang|bokek|miskin|kaya\b|gaji|jajan|akhir bulan|seratus|traktir|bayar|mahal|diskon', [
  ('kaget', 'Pinjam seratus, {n}? Dompetku aja isinya struk sama harapan. Coba catat pengeluaranmu seminggu, pasti ketemu kopi yang nggak perlu.', 'Kopi itu kebutuhan pokok, Bolo.'),
  ('jahil', 'Akhir bulan itu ujian hidup yang remedial tiap bulan, {n}. Masak mi pakai telur, udah mewah itu.', 'Telurnya setengah, buat besok.')]),
 ('kerja', r'kerja|lamar|loker|magang|\bhrd\b|interview|wawancara|\bcv\b|karyawan|lowongan|resign|bos\b|lulus|nganggur|pengalaman|jadi (pegawai|programmer|asisten)', [
  ('mikir', 'Mau kerja, {n}? Pengalaman rebahan tiga tahun nggak usah ditulis, ya. Taruh tiga hasil karya terbaikmu di halaman pertama, itu yang dilihat duluan.', 'Padahal aku ahli rebahan.'),
  ('jahil', 'Aku terima, {n}, jadi kepala bagian ngabisin gorengan. Tapi kalau lamaran yang asli, sebut angka. Bukan rajin, tapi pernah bikin apa.', 'Posisi itu sudah aku isi, Bolo.')]),
 ('ngantuk', r'ngantuk|tidur|begadang|capek|cape\b|lelah|males|malas|rebahan|bosan|bosen|mager|pusing|stres', [
  ('sedih', 'Kalau capek, istirahat, {n}, bukan buka video lain. Tidur dua puluh menit, pasang alarm, terus lanjut. Badanmu bukan server, nggak harus nyala terus.', 'Server aja kadang mati, Bolo.'),
  ('jahil', 'Males itu hobi paling murah, {n}. Coba aturan lima menit. Kerjain lima menit aja, kalau masih males, boleh berhenti. Biasanya malah keterusan.', 'Aku keterusan tidurnya.')]),
 ('ujian', r'ujian|\buts\b|\buas\b|nilai|remed|ipk|matematika|kuis|contek|belajar|hafal|sekolah|kuliah|kampus|jurusan', [
  ('semangat', 'Belajar semalam itu kayak nyiram tanaman pakai banjir, {n}. Baca sebentar, tutup bukunya, terus coba jelasin lagi. Yang nggak bisa dijelasin, itu yang diulang.', 'Semuanya nggak bisa dijelasin.'),
  ('ketawa', 'IPK itu kayak tinggi badan, {n}. Penting, tapi bukan segalanya. Fokus satu pelajaran yang paling gampang dinaikin dulu.', 'Tinggiku aja nggak naik-naik.')]),
 ('bolo', r'bolo|kepala|gendut|botak|kacamata|lucu|ganteng|cantik|asisten|namanya|robot|\bai\b|umur|rumah|siapa', [
  ('ketawa', 'Kepalaku gede karena isinya jawaban, {n}. Topinya aja harus pesan khusus. Iya, kami karakter AI, tapi niat bantunya beneran.', 'Isinya gorengan, jangan percaya.'),
  ('senang', 'Aduh, {n}, jangan muji gitu, nanti kacamataku berembun. Ada yang bisa aku bantu hari ini?', 'Dia langsung salah tingkah, tuh.')]),
 ('salam', r'\bhalo|\bhai\b|\bhi\b|assalam|pagi|siang|sore|malam|salam|hadir|absen|nyimak|permisi|sapa|notice', [
  ('senang', 'Halo, {n}! Selamat datang. Duduk dulu, kursinya gratis, masalahnya yang mahal. Mau curhat tugas apa hari ini?', 'Gorengannya nggak gratis, ya.'),
  ('semangat', 'Eh, ada yang datang! Akhirnya ada yang lebih rajin dari asistenku. Cerita dong, lagi pusing apa?', 'Aku dengar, lho, Bolo.')]),
]
UMUM = [
 ('mikir', 'Hmm, {n}, ini pertanyaan berat. Seberat tugas yang kamu tinggal buat nonton LIVE ini. Cerita sedikit lagi, biar aku bisa bantu yang pas.', 'Ketahuan, kan.'),
 ('jahil', 'Menarik, {n}. Aku nggak paham, tapi aku angguk-angguk biar kelihatan pintar. Coba jelasin pakai satu kalimat lagi, dong.', 'Dia selalu begitu, kok.'),
 ('ketawa', 'Haha, {n}, komentarmu bikin aku lupa mau ngomong apa. Tapi kalau soal tugas, tulis aja, aku siap dengerin.', 'Dia emang pelupa dari pabrik.'),
 ('semangat', 'Oke, {n}, aku catat. Kalau masalahnya besar, kita potong kecil-kecil. Yang pertama, kamu mau beresin yang mana dulu?', 'Potong kayak martabak, ya.')]
BERAT_JWB = ('sedih', 'Makasih udah berani cerita, {n}. Yang ini bukan buat bercandaan. Tolong hubungi orang yang kamu percaya sekarang, atau layanan darurat di nomor seratus sembilan belas. Kamu nggak harus sendirian.', 'Kami peduli sama kamu.')
IKLAN = ['Kalau masih bingung, konsultasi aja lewat DM akun ini. Ngobrol dulu, santai.', 'Yang malu nulis di komentar, langsung DM aja, ya. Bolo siap dengerin.', 'Baru gabung? Ini live Bolo Joki, tempat curhat tugas, coding, dan cita-cita. Tulis pertanyaanmu!']
NGOBROL = [  # saat antrean kosong
 [('cewek', 'Bolo, kok sepi, ya?'), ('bolo', 'Bukan sepi. Mereka lagi mikir, mau curhat tugas atau curhat mantan.')],
 [('bolo', 'Yang baru datang, tulis masalah tugasmu di komentar. Nanti aku jawab satu-satu.'), ('cewek', 'Jangan malu. Aku aja pernah salah kirim tugas ke grup keluarga.')],
 [('cewek', 'Bolo, kenapa sih topimu nggak pernah dilepas?'), ('bolo', 'Kalau dilepas, ide-ideku kabur semua.')],
 [('bolo', 'Tips hari ini. Simpan tugasmu di dua tempat.'), ('cewek', 'Di laptop, sama di doa.')],
 [('cewek', 'Bolo, aku udah belajar lima menit!'), ('bolo', 'Hebat. Istirahatnya jangan lima jam, ya.')],
 [('bolo', 'Ada yang deadline-nya besok? Ngaku, aku nggak marah.'), ('cewek', 'Dia nggak marah. Cuma kecewa.')],
 [('cewek', 'Kalau bingung harus mulai dari mana, gimana, Bolo?'), ('bolo', 'Mulai dari buka filenya. Serius, itu langkah yang paling sering dilupain.')],
]
_pakai = {}


def _pilih(kunci, daftar):
    """tidak mengulang sebelum semua pilihan terpakai"""
    sisa = _pakai.get(kunci) or random.sample(range(len(daftar)), len(daftar)); i = sisa.pop(); _pakai[kunci] = sisa; return daftar[i]


def tanpa(j): return j.replace(', {n}', '').replace('{n}', 'kamu')   # tanpa nama: kalimat tetap, suaranya bisa direkam dulu


def semua():
    """semua kalimat tetap, untuk direkam sebelum siaran"""
    for _, _, d in BANK:
        for _, j, c in d: yield 'bolo', tanpa(j); yield 'cewek', c
    for _, j, c in [BERAT_JWB]: yield 'bolo', tanpa(j); yield 'cewek', c
    for _, t in layanan.PENUTUP: yield 'bolo', t
    for g in NGOBROL + ngelantur.NGOBROL:
        for x in g: yield x[:2]
    for d in [t[4] for t in ngelantur.TOPIK] + [layanan.TIDAK_TAHU] + [t[2] for t in layanan.SEMUA]:
        for _, j, _, c in d: yield 'bolo', j; yield 'cewek', c


LEMAH = {'bolo': .4, 'salam': .4, 'halah': .4, 'toko': .6, 'cita': .7, 'baru_if': .8, 'wkwk': .5, 'ujian': .8, 'harga': 2.6, 'err_web': 2.2, 'biaya_kuliah': 1.6, 'legal': 1.5, 'smk': 2.2, 'curhat': .7, 'tipu_jasa': 1.3}   # kata umum: kalah dari topik yang lebih khusus


def _nilai(pola, k): return sum(map(len, {m.group(0) for m in re.finditer(pola, k)}))


def jawab(nama, komentar):
    n = panggilan(nama); k = komentar.lower().strip(); D = dict(panggil=n, efek='', reaksi=None, emosi2='jahil')
    if berat(komentar): e, j, c = BERAT_JWB; return dict(D, emosi=e, jawab=tanpa(j), celetuk=c, topik='berat', emosi2='sedih')
    C = [(_nilai(t[1], k) * 1.25 * LEMAH.get(t[0], 1), 3, t) for t in layanan.SEMUA] + [(_nilai(t[1], k) * LEMAH.get(t[0], 1), 2, t) for t in ngelantur.TOPIK] + [(_nilai(t[1], k) * LEMAH.get(t[0], 1), 1, t) for t in BANK]
    v, jenis, t = max(C, key=lambda x: x[0])
    if not v:
        t, jenis = ('admin', '', *ngelantur.REAKSI_ANEH, layanan.TIDAK_TAHU), 2
    D['topik'] = t[0]
    if jenis == 1: e, j, c = _pilih(t[0], t[2]); return dict(D, emosi=e, jawab=tanpa(j), celetuk=c)
    if jenis == 2: e, j, e2, c = _pilih(t[0], t[4]); return dict(D, emosi=e, jawab=j, celetuk=c, emosi2=e2, efek=t[2], reaksi=t[3])
    e, j, e2, c = _pilih('L' + t[0], t[2]); return dict(D, emosi=e, jawab=j, celetuk=c, emosi2=e2)


def penutup(): return _pilih('penutup', layanan.PENUTUP)
def ngobrol(): return _pilih('ngobrol', NGOBROL + ngelantur.NGOBROL)
def iklan(): return _pilih('iklan', IKLAN)
