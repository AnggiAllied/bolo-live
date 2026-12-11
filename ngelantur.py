"""Jawaban untuk komentar ngelantur. Boleh ditambah sendiri, lalu jalankan: python rekam.py
(topik, pola kata, emoji, reaksi wajah (Bolo, asisten), [(emosi Bolo, jawaban Bolo, emosi asisten, celetukan), ...])
Emosi: ketawa kaget mikir senang sedih jahil semangat girang bingung takjub nangis malu bosan ngantuk marah panik datar lapar
'kaget>ketawa' = mulai kaget, lalu berubah ketawa di tengah kalimat.  Program pemerintah: bercanda soal makanan/koperasinya saja, tidak menilai siapa pun."""

TOPIK = [
 ('sawit', r'sawit|kelapa sawit|kebun', '🌴', ('bingung', 'kaget'), [
  ('bingung>semangat', 'Nanam sawit? Aku nanam niat ngerjain tugas aja nggak tumbuh-tumbuh. Tapi boleh, kita mulai dari pot di kamar kos.', 'panik', 'Nanti ibu kos panen duluan, Bolo!'),
  ('mikir>ketawa', 'Sawit itu sabar, bertahun-tahun baru panen. Sama kayak skripsimu. Bedanya, sawit ada hasilnya.', 'ketawa', 'Aduh, kena mental satu kos!'),
  ('kaget>jahil', 'Kita lagi bahas tugas, kok nyampe ke sawit? Oke, aku ikut. Kamu yang nyangkul, aku yang nyemangatin dari tempat teduh.', 'jahil', 'Bolo mah ahlinya neduh.')]),
 ('mbg', r'\bmbg\b|makan bergizi|makan gratis|makan siang gratis|sppg|ompreng', '🍱', ('takjub', 'lapar'), [
  ('lapar>sedih', 'Mendengar kata makan gratis, telingaku langsung berdiri. Sayangnya aku karakter tiga dimensi, perutku kosong dari pabrik.', 'ketawa', 'Isinya kabel semua, Kak.'),
  ('girang>bingung', 'Makan bergizi? Asyik! Aku pesan ayam, sayur, buah, susu. Eh, tugasnya juga dapat yang gratis, nggak?', 'marah', 'Gizi dulu, Bolo, baru mikir!'),
  ('mikir>ketawa', 'Menu anak kos juga bergizi, kok. Mi instan rasa ayam, mi instan rasa soto. Lengkap, dua jenis hewan.', 'nangis', 'Sayurnya cuma gambar di bungkus.')]),
 ('kopdes', r'kopdes|koperasi|kdmp|simpan pinjam', '🏪', ('mikir', 'bingung'), [
  ('mikir>semangat', 'Koperasi, ya? Aku mau buka Koperasi Deadline Sejahtera. Simpan tugas bisa, pinjam jawaban nggak bisa.', 'jahil', 'Bunganya dibayar pakai gorengan.'),
  ('jahil>kaget', 'Aku pernah jadi anggota koperasi sekolah. Simpanannya seribu, jajannya sepuluh ribu. Kok jadi aku yang utang?', 'ketawa', 'Itu namanya rampok sopan, Bolo.'),
  ('senang>malu', 'Boleh, dong. Koperasi desa jual beras, koperasiku jual semangat. Harganya satu senyum aja.', 'malu', 'Ih, gombal. Aku mau daftar.')]),
 ('tani', r'petani|bertani|sawah|cangkul|nyangkul|pupuk|panen|jagung|singkong|padi\b|cabai|cabe\b|nanam|menanam|tanam', '🌾', ('bingung', 'ketawa'), [
  ('semangat>ngantuk', 'Siap bertani! Aku kebagian nanam mimpi. Caranya gampang, rebahan, tarik selimut, tunggu panen.', 'marah', 'Itu tidur, Bolo!'),
  ('mikir>jahil', 'Kalau nanam jagung tumbuh jagung, nanam padi tumbuh padi. Kalau nanam janji dosen, tumbuhnya revisi.', 'ketawa', 'Panennya empat kali setahun!')]),
 ('ternak', r'ternak|lele|\bayam\b|bebek|kambing|\bsapi\b|telur|telor|\bikan\b|mancing|nelayan', '🐔', ('bingung', 'takjub'), [
  ('mikir>panik', 'Telur dulu atau ayam dulu? Aku mikirin itu dari kelas tiga SD. Hasilnya, aku jadi lapar.', 'ketawa', 'Jawabannya telur dadar, Bolo.'),
  ('semangat>kaget', 'Ternak lele boleh juga. Tapi aku pernah pelihara ikan, tiap kutanya kabar, dia cuma mangap. Kayak aku pas ujian.', 'jahil', 'Ikannya malah lebih pintar.')]),
 ('makanan', r'bakso|seblak|cilok|cireng|gorengan|martabak|mi ayam|\bmie\b|indomie|geprek|\bnasi\b|rendang|pecel|boba|es teh|matcha|lapar|laper|makan apa|jajan', '🍜', ('lapar', 'girang'), [
  ('lapar>girang', 'Jangan sebut makanan, dong! Lihat, mataku udah jadi bintang. Kirimin satu porsi lewat layar, bisa nggak?', 'lapar', 'Aku yang pedas level sepuluh!'),
  ('mikir>ketawa', 'Menurut ilmu perut, tugas itu dikerjakan setelah makan. Habis makan ngantuk, jadi besok aja. Begitu terus sampai wisuda.', 'bosan', 'Pantesan belum wisuda-wisuda.')]),
 ('kucing', r'kucing|\bmeong\b|oyen|anabul|hamster|capybara|kapibara|kelinci|burung|kecoa|cicak|nyamuk', '🐱', ('takjub', 'girang'), [
  ('girang>sedih', 'Kucing! Aku suka kucing. Tapi dia duduk di keyboard, tugasku isinya jadi huruf jijiji semua.', 'ketawa', 'Dosennya malah kasih nilai A.'),
  ('kaget>panik', 'Hewan apa itu? Jangan dekat-dekat kabelku! Aku karakter tiga dimensi, digigit sedikit langsung nge-lag.', 'jahil', 'Sini, biar aku yang elus.')]),
 ('hantu', r'hantu|setan|pocong|kunti|genderuwo|tuyul|dukun|santet|pesugihan|horor|mistis|angker|jin\b', '👻', ('panik', 'panik'), [
  ('panik>nangis', 'Jangan ngomong hantu malam-malam! Yang paling seram itu bukan pocong, tapi pesan dosen. Bisa ketemu besok pagi?', 'panik', 'Stop, Bolo! Aku merinding!'),
  ('kaget>jahil', 'Tuyul bisa ngambil uang, kan? Bisa disuruh ngambil deadline juga, nggak? Biar hilang semua.', 'ketawa', 'Tuyulnya nyerah lihat tugasmu.')]),
 ('alien', r'alien|\bufo\b|bumi datar|bumi bulat|planet|\bmars\b|luar angkasa|astronot|\bnasa\b|matahari|black hole|kiamat', '🛸', ('takjub', 'bingung'), [
  ('takjub>mikir', 'Bumi itu bulat, yang datar itu semangatku hari Senin. Kalau alien datang, aku suruh mereka ngerjain matematika dulu.', 'ketawa', 'Aliennya langsung pulang, Bolo.'),
  ('mikir>kaget', 'Alien pasti ada. Buktinya, ada orang yang ngerjain tugas seminggu sebelum deadline. Itu jelas bukan manusia.', 'kaget', 'Iya juga! Seram banget!')]),
 ('mimpi', r'\bmimpi|ngimpi|primbon|zodiak|ramal|weton|shio|firasat', '🔮', ('takjub', 'takjub'), [
  ('mikir>kaget', 'Sebentar, aku terawang. Aku lihat, masa depanmu penuh cahaya. Oh, itu layar HP-mu jam tiga pagi.', 'jahil', 'Ramalan paling akurat sedunia.'),
  ('jahil>ketawa', 'Zodiakmu minggu ini bilang, rezeki lancar, jodoh dekat, tugas menumpuk. Yang pasti benar cuma yang terakhir.', 'nangis', 'Kok zodiak aku sama, Bolo?')]),
 ('mandi', r'mandi|\bbau\b|kentut|sikat gigi|keramas|ketiak|jigong|\bberak\b|\be+k\b|toilet|\bwc\b', '🛁', ('kaget', 'panik'), [
  ('malu>jahil', 'Mandi? Aku animasi, dong, wangi dari pabrik. Kalau kamu, jujur aja, terakhir mandi kapan?', 'panik', 'Ih, baunya sampai sini, Kak!'),
  ('panik>ketawa', 'Siapa yang kentut? Ngaku! Di ruangan ini cuma ada aku, asisten, sama kalian semua.', 'marah', 'Kenapa semua lihat aku?')]),
 ('anomali', r'tung tung|sahur|anomali|tralala|skibidi|sigma|rizz|ohio|brainrot|ballerina|bombardir|\baura\b|\bfomo\b|delulu|mewing', '🗿', ('bingung', 'datar'), [
  ('bingung>panik', 'Bahasa apa ini? Aku sudah cari di kamus, kamusnya malah minta cuti. Tolong, aku butuh penerjemah!', 'datar', 'Auramu minus seribu, Bolo.'),
  ('datar>ketawa', 'Aku diam dulu, pasang muka batu, biar auraku naik. Gimana, udah keren belum?', 'jahil', 'Udah kayak patung pancoran.')]),
 ('enamtujuh', r'\b6 ?7\b|six ?seven|enam tujuh', '🤷', ('bingung', 'ketawa'), [
  ('bingung>girang', 'Enam tujuh, enam tujuh! Aku nggak tahu artinya, tapi tanganku gerak sendiri. Kok lucu, ya?', 'ketawa', 'Itu nilai ujianmu, Bolo.')]),
 ('labubu', r'labubu|blind ?box|boneka|mainan|\bhotwheels\b|lego', '🧸', ('takjub', 'girang'), [
  ('takjub>nangis', 'Koleksi boneka, ya? Aku juga bisa jadi boneka. Kepalaku besar, badanku kecil, tinggal dikasih gantungan.', 'girang', 'Aku beli satu, buat gantungan tas!')]),
 ('halah', r'^p+$|^tes+t?$|^ping$|^cek$|^tes tes|^min+$|^bang$|^kak$|^hmm+$|^oi+$|^woi+$|^y+$|^ok$|^oke$|^gas+$', '📢', ('datar', 'bingung'), [
  ('datar>jahil', 'Iya, masuk, masuk. Sinyalnya bagus, yang belum masuk tinggal pertanyaannya.', 'ketawa', 'Dia cuma absen, Bolo.'),
  ('kaget>ketawa', 'Hadir! Eh, kok jadi aku yang absen? Ayo, tulis yang panjang, biar aku kelihatan kerja.', 'jahil', 'Gajinya dihitung per kata, Kak.')]),
 ('wkwk', r'(wk){2,}|w+k+w+k|(ha){3,}|(he){3,}|awok|ngakak|lawak|kocak|lol\b', '😂', ('girang', 'ketawa'), [
  ('ketawa>bingung', 'Haha, ikut ketawa, ah! Sebentar, tadi kita ngetawain apa? Jangan-jangan aku?', 'ketawa', 'Iya, Bolo. Dari tadi.'),
  ('girang>malu', 'Nah, gitu dong, ketawa! Satu ketawa sama dengan satu beban hilang. Tugasnya tetap ada, sih.', 'jahil', 'Motivasinya nanggung banget.')]),
 ('game', r'mobile ?legend|\bml\b|\bepep\b|free ?fire|\bff\b|pubg|roblox|robux|minecraft|valorant|genshin|top ?up|\brank\b|mabar|turu|noob|\bgame\b|push rank', '🎮', ('semangat', 'bosan'), [
  ('semangat>nangis', 'Mabar? Ayo! Aku jago, kok. Jago kalah maksudnya. Timku sampai pindah server.', 'ketawa', 'Dia main catur aja skakmat sendiri.'),
  ('mikir>jahil', 'Push rank sampai subuh kuat, baca dua halaman langsung ngantuk. Coba tugasnya dikasih skin, pasti semangat.', 'takjub', 'Skin skripsi legendaris!')]),
 ('bola', r'timnas|sepak ?bola|\bgol\b|messi|ronaldo|liga|futsal|padel|badminton|bulu tangkis|voli|piala dunia', '⚽', ('girang', 'semangat'), [
  ('girang>sedih', 'Gol! Eh, siapa yang nyetak? Aku dulu pemain inti, lho. Inti cadangan.', 'ketawa', 'Dia penjaga galon, Kak.'),
  ('semangat>jahil', 'Olahraga itu sehat. Olahragaku lari, lari dari kenyataan. Sudah dapat medali emas.', 'bosan', 'Finalnya lawan deadline.')]),
 ('cuaca', r'hujan|panas banget|gerah|banjir|cuaca|mendung|petir|mati lampu|listrik|gempa', '🌧️', ('kaget', 'sedih'), [
  ('sedih>senang', 'Di tempatmu begitu, ya? Hati-hati, jaga diri dulu. Di sini cuacanya selalu ungu, soalnya temboknya dicat.', 'senang', 'Kehujanan konfeti doang kami.')]),
 ('hitung', r'\b\d+ ?[+x*] ?\d+\b|satu tambah satu|berapa tambah|\bpi\b|akar dari', '🧮', ('mikir', 'mikir'), [
  ('mikir>semangat', 'Tunggu, aku hitung. Jari kanan, jari kiri. Aduh, jari kartunku cuma sedikit, hasilnya kurang!', 'jahil', 'Pinjam jari penonton aja.')]),
 ('parkir', r'parkir|ojol|ojek|\bgojek\b|\bgrab\b|kurir|paket|\bcod\b|macet|mudik|knalpot|\bmotor\b|\bsim\b|tilang|angkot', '🛵', ('kaget', 'ketawa'), [
  ('kaget>jahil', 'Tukang parkir itu ilmunya tinggi. Datang nggak kelihatan, pas kita mau pulang, muncul sambil niup peluit.', 'ketawa', 'Kayak dosen pas nagih tugas!'),
  ('senang>sedih', 'Paket! Semangatku naik cuma kalau dengar kata paket. Pas dibuka, isinya barang yang kubeli jam dua pagi.', 'jahil', 'Aku beli pemotong semangka, Bolo.')]),
 ('kos', r'ibu kos|bapak kos|\bkosan?\b|\bkost\b|galon|jemuran|sandal|sendal|tetangga|\bemak\b|\bmamak\b|mertua', '🩴', ('panik', 'ketawa'), [
  ('panik>malu', 'Ibu kos? Mana? Aku sembunyi dulu! Bilang aja, aku lagi dirender.', 'jahil', 'Bu! Bolo di bawah meja!'),
  ('marah>nangis', 'Sandal hilang, jemuran hilang, sendok hilang. Yang nggak pernah hilang cuma tagihan!', 'nangis', 'Sendokku juga, Bolo!')]),
 ('jam', r'jam berapa|hari apa|tanggal berapa|tahun berapa', '⏰', ('mikir', 'bosan'), [
  ('mikir>panik', 'Sekarang jam? Sekarang jamnya ngerjain tugas! Tuh, jarumnya udah nunjuk ke kamu.', 'ketawa', 'Jamnya aja capek nungguin.')]),
 ('politik', r'pajak|\bbbm\b|bansos|\bblt\b|pemerintah|presiden|menteri|korupsi|pejabat|\bdpr\b|negara|dolar|rupiah|pilkada|pemilu|danantara|hilirisasi', '🙈', ('kaget', 'panik'), [
  ('kaget>malu', 'Waduh, itu pertanyaan kelas berat. Aku cuma karakter kartun bertopi, ngurus tali sepatu aja masih minta tolong.', 'senang', 'Balik ke tugas, yuk, Kak.'),
  ('panik>ketawa', 'Yang itu di luar silabus! Jabatanku cuma ketua kelas bayangan, itu pun nggak dipilih siapa-siapa.', 'jahil', 'Pemilihnya cuma cermin, Bolo.')]),
 ('nyanyi', r'nyanyi|\blagu\b|joget|goyang|dance|karaoke|dangdut|kpop|k-pop|koplo|gitar', '🎤', ('girang', 'girang'), [
  ('girang>malu', 'Nyanyi? Jangan, terakhir aku nyanyi, tetangga ngira ada kucing kejepit. Aku joget aja, ya!', 'girang', 'Tarik, Bolo!')]),
 ('gombal', r'gombal|pantun|rayu|i love you|\bily\b|marry|nikahin|lamar aku|jadi pacar|mau sama aku|\bimut\b|gemes|gemoy', '💘', ('malu', 'malu'), [
  ('malu>jahil', 'Jalan-jalan ke kota Blitar, jangan lupa beli ketupat. Muka kamu bikin gemetar, kayak lihat deadline yang mepet.', 'ketawa', 'Romantis, tapi bikin stres.'),
  ('malu>girang', 'Aduh, jangan gitu, pipiku merah beneran, nih! Ingat, aku ini cuma gambar yang kebetulan ganteng.', 'bosan', 'Gantengnya juga hasil render.')]),
 ('toko', r'\bspill\b|keranjang|checkout|\bco\b|shopee|jual(an)?\b|\bbeli\b|\bready\b|\bori\b', '🛒', ('bingung', 'ketawa'), [
  ('bingung>ketawa', 'Beli apa? Di sini yang dijual cuma semangat, itu pun stoknya sisa dua. Ukurannya juga kekecilan.', 'jahil', 'Gratis ongkir, kok, Kak.')]),
 ('tipu', r'prank|bohong|hoax|hoaks|\bboong\b|serius\?|beneran\?|masa sih|cius|sumpah', '🤥', ('bingung', 'sinis'), [
  ('jahil>malu', 'Serius, aku nggak pernah bohong. Kecuali pas bilang, lima menit lagi aku kerjain.', 'datar', 'Itu dua tahun lalu, Bolo.')]),
 ('acak', r'^[bcdfghjklmnpqrstvwxyz]{4,}$|asdf|qwer|zxcv|hjkl|jkjk|\bblablabla\b|bla bla', '🐒', ('bingung', 'bingung'), [
  ('bingung>panik', 'Ini sandi rahasia apa kepencet siku? Tolong, yang bisa bahasa keyboard, terjemahin!', 'ketawa', 'Kucingnya lagi ngetik, Bolo.')]),
]
# komentar yang sama sekali tidak dikenali
ANEH = [
 ('bingung>ketawa', 'Sebentar, otakku muter dulu. Muter lagi. Oke, aku tetap nggak paham, tapi aku suka semangatmu!', 'bingung', 'Aku juga nggak paham, Kak.'),
 ('kaget>mikir', 'Wah, ini pertanyaan yang belum ada di buku mana pun. Nanti aku tulis bukunya, kamu yang beli, ya.', 'jahil', 'Covernya muka dia semua.'),
 ('mikir>girang', 'Jawabannya tiga. Aku nggak tahu tiga apa, tapi biasanya kalau bingung, aku jawab tiga.', 'ketawa', 'Pantesan nilainya segitu.'),
 ('datar>ketawa', 'Baik. Terima kasih atas informasinya. Sekarang aku mau pura-pura sinyalku jelek dulu.', 'kaget', 'Bolo? Bolo, jangan kabur!'),
 ('bingung>malu', 'Aku mau jawab pintar, tapi yang keluar malah lapar. Boleh diulang pakai bahasa manusia?', 'ketawa', 'Dia cuma ngerti bahasa perut.'),
]
REAKSI_ANEH = ('🌀', ('bingung', 'bingung'))
# obrolan ngelantur saat antrean kosong: (siapa, kalimat, emosi)
NGOBROL = [
 [('bolo', 'Aku kepikiran, gimana kalau kita nanam sawit di kamar ini?', 'mikir'), ('cewek', 'Nyiramnya pakai air mata mahasiswa, ya?', 'ketawa'), ('bolo', 'Wah, stoknya melimpah!', 'girang')],
 [('cewek', 'Bolo, kalau ikan haus, dia minum apa?', 'bingung'), ('bolo', 'Nah, itu yang bikin aku nggak tidur tiga hari.', 'panik')],
 [('bolo', 'Cita-citaku buka koperasi gorengan. Simpan satu, pinjam dua.', 'senang'), ('cewek', 'Bangkrutnya besok pagi, Bolo.', 'bosan')],
 [('cewek', 'Bolo, coba pasang muka serius.', 'jahil'), ('bolo', 'Ini udah muka serius.', 'datar'), ('cewek', 'Kok kayak nahan bersin?', 'ketawa')],
]
