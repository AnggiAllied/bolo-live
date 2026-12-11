"""Jawaban profesional: layanan Bolo Joki, kuliah, informatika, coding, dan cita-cita.
Ubah atau tambah di sini, lalu jalankan: python rekam.py     (topik, pola kata, [(emosi Bolo, jawaban, emosi asisten, celetukan), ...])
Aturan: tanpa harga, tanpa janji nilai atau "pasti", tanpa nomor telepon; ajakan selalu ke DM akun ini."""
CITA = r'(?:cita[- ]?cita|\bjadi|menjadi|pengen|pengin|ingin|mau).{0,18}'

LAYANAN = [
 ('apa_bolo', r'bolo ?joki (itu )?(apa|apaan|ngapain)|apa itu bolo|layanan(nya)? apa|bisa bantu apa|jasa apa|ini (jasa|akun|live) apa|ngapain aja', [
  ('senang', 'Bolo artinya teman. Kami membantu urusan tugas, coding, dan riset. Ceritakan kebutuhanmu lewat DM akun ini, nanti kita bahas bareng.', 'senang', 'Curhat dikit juga boleh.')]),
 ('harga', r'harga(nya)?\b|berapa (biaya|duit|tarif|bayar)|biaya(nya)?\b|tarif|pricelist|price ?list|bayar berapa|mahal (nggak|ga|gak)|berapaan', [
  ('senang', 'Soal biaya, tergantung jenis pekerjaan, tingkat kesulitan, dan tenggatnya. Kirim detailnya lewat DM dulu, jadi kamu tahu biayanya sebelum memutuskan.', 'ketawa', 'Nanya dulu nggak dipungut biaya.')]),
 ('pesan', r'cara (pesan|order|konsul|joki)|gimana (pesan|order|konsul)|(pesan|order) (gimana|dimana|di mana)|mau (order|pesan|joki|konsul)|konsultasi|hubungi|kontak|nomor ?(wa|hp)|\bwa\b|\badmin\b|\bdm\b', [
  ('semangat', 'Caranya gampang. Kirim DM ke akun ini, tulis tiga hal, yaitu tugasnya apa, tenggatnya kapan, dan bagian mana yang bikin bingung.', 'senang', 'Sama salam buat asisten, ya.')]),
 ('data_pribadi', r'(\baman\b|rahasia|bocor|privasi|ketahuan|data ?ku)', [
  ('mikir', 'Pertanyaan bagus. Jangan pernah kirim kata sandi atau data pribadi yang nggak perlu ke siapa pun, termasuk di komentar ini. Detail tugas, cukup lewat DM.', 'senang', 'Tanggal lahir juga jangan, ya.')]),
 ('tipu_jasa', r'penipu|nipu|tipu|scam|amanah|terpercaya|percaya|bukti|testimoni|testi\b|real (nggak|ga|gak)', [
  ('mikir>senang', 'Wajar kalau kamu hati-hati, malah bagus. Tanya dulu sedetail mungkin lewat DM, pastikan jelas hasil, waktu, dan biayanya, baru putuskan. Jangan mau diburu-buru siapa pun.', 'senang', 'Tuh, bijak kan bos aku.')]),
 ('lama', r'berapa (lama|hari)|lama(nya)? (berapa|nggak|ga)|selesai(nya)? kapan|sehari jadi|kilat|express|cepat (nggak|ga|gak)|bisa besok', [
  ('mikir', 'Lamanya tergantung tugasnya. Kalau tenggatnya mepet, bilang dari awal, biar kita jujur soal apa yang masih sempat dan apa yang nggak.', 'jahil', 'Jangan datang lima menit sebelum deadline.')]),
 ('skripsi_joki', r'joki (skripsi|tesis|ta|tugas akhir)|(skripsi|tesis|tugas akhir).{0,14}(joki|dibuatin|buatin|dikerjain)|buatin skripsi', [
  ('mikir>semangat', 'Skripsi itu karya kamu, dan kamu yang akan sidang. Jadi yang paling membantu itu bimbingan. Cari referensi, benerin kode, rapiin alur, sampai kamu paham dan bisa jawab penguji.', 'ketawa', 'Pengujinya nggak nanya ke aku, kan?')]),
 ('ujian_joki', r'joki (ujian|uas|uts|kuis|utbk|snbt|toefl|tes)|(ujian|uas|uts|utbk).{0,12}(joki|jokiin|gantiin|wakilin)', [
  ('kaget>semangat', 'Kalau gantiin ujian, nggak bisa, itu harus kamu sendiri. Tapi kalau belajar bareng sebelum ujian, ayo! Kirim materinya, kita bedah yang paling sering keluar.', 'ketawa', 'Muka kalian beda jauh, Bolo.')]),
 ('web_app', r'(buat|bikin|jasa|joki|pesan).{0,14}(web|website|aplikasi|\bapp\b|android|sistem|coding|program|toko online|landing page)', [
  ('semangat', 'Website atau aplikasi, bisa kita obrolin. Siapkan tiga hal, yaitu siapa penggunanya, fitur wajibnya apa, dan contoh yang kamu suka. Terus kirim lewat DM.', 'jahil', 'Jangan bilang, bikin yang kayak Tokopedia.')]),
 ('riset', r'\briset\b|penelitian|olah data|kuesioner|kuisioner|responden|\bspss\b|analisis data|statistik', [
  ('mikir', 'Riset itu mulai dari satu pertanyaan yang jelas. Tentukan apa yang mau kamu tahu, baru pilih metodenya. Kalau mentok di olah data, ceritakan lewat DM.', 'ketawa', 'Respondenku keluarga semua.')]),
 ('mapel', r'bisa (tugas|mapel|pelajaran|jurusan) (apa|lain)|selain (coding|informatika|it)|jurusan lain|bisa (matematika|akuntansi|bahasa inggris|fisika|kimia|desain)', [
  ('senang', 'Yang utama tugas, coding, dan riset. Di luar itu, tanya dulu lewat DM. Kalau memang bukan bidang kami, lebih baik jujur dari awal.', 'senang', 'Asal jangan tugas prakarya, aku alergi lem.')]),
 ('revisi_jasa', r'(bisa|dapat|free|gratis|boleh|ada) revisi|garansi|refund|uang kembali|kalau salah', [
  ('mikir', 'Soal revisi dan garansi, tanyakan sebelum mulai, dan simpan kesepakatannya di chat. Jadi, dua-duanya enak dan nggak ada drama.', 'jahil', 'Dramanya cukup di live ini.')]),
 ('bayar', r'(cara|bisa) bayar|\bdp\b|transfer|cicil|pembayaran|\bqris\b|\bdana\b|\bovo\b|bayar (di|setelah|belakang)', [
  ('senang', 'Soal pembayaran, bahasnya di DM aja, ya, jangan di komentar. Pastikan kamu chat akun resmi ini, soalnya kadang ada akun tiruan.', 'kaget', 'Wajah Bolo aja susah ditiru.')]),
 ('nilai_a', r'dapat? (nilai )?a\b|dijamin|jamin|pasti (lulus|a|bagus)|nilai (bagus|a\b)', [
  ('mikir', 'Nilai itu hak dosen, jadi nggak ada yang bisa menjamin. Yang bisa diusahakan, tugasnya sesuai instruksi, rapi, dan kamu paham isinya.', 'ketawa', 'Dosen aku aja nggak bisa dijamin.')]),
 ('plagiat', r'plagia|turnitin|similarity|parafras|copas|copy ?paste|cek ai|detektor ai|ai detect', [
  ('mikir>senang', 'Biar aman dari plagiasi, baca sumbernya, tutup, tulis pakai bahasamu sendiri, lalu cantumkan sitasinya. Cek juga aturan kampusmu soal penggunaan AI.', 'jahil', 'Copas nama sendiri boleh, kan?')]),
 ('legal', r'joki.{0,16}(dosa|haram|ilegal|legal|boleh|salah|curang|dilarang)|(dosa|haram|ilegal|curang).{0,16}joki', [
  ('mikir', 'Pertanyaan yang jujur. Kampus memang punya aturan integritas, dan itu harus dihormati. Makanya, pakai bantuan untuk belajar dan paham, bukan untuk ngaku-ngaku.', 'senang', 'Setuju. Ilmunya kan buat kamu.')]),
 ('jam_buka', r'jam (buka|kerja|operasional|live)|buka (jam|kapan|sampai)|live (jam|kapan|lagi)|fast respon', [
  ('senang', 'Jadwal live dan balasan bisa dicek di profil. Kirim DM kapan aja, nanti dibalas kalau admin sudah bangun.', 'jahil', 'Adminnya manusia, butuh tidur.')]),
 ('loker', r'(buka|ada|daftar|jadi).{0,10}(loker|lowongan|admin|joki(er)?|tim)\b.{0,10}(bolo|di sini|dong|kak|bang)?|mau jadi joki', [
  ('senang', 'Mau gabung? Boleh tanya lewat DM. Siapin contoh karya terbaikmu, ya, karena karya itu lebih meyakinkan daripada janji.', 'jahil', 'Asisten cukup satu, jangan geser aku.')]),
 ('kolab', r'kolab|collab|endorse|kerja ?sama|sponsor|paid promote|iklan', [
  ('senang', 'Wah, kolaborasi? Menarik. Kirim proposal singkat lewat DM, isinya konsep, jadwal, dan tujuannya. Nanti tim yang balas.', 'girang', 'Aku siap jadi model!')]),
 ('lokasi', r'(kantor|lokasi|alamat|basecamp|tempat)(nya)? (di ?mana|mana)|orang mana|dari mana|daerah mana|kota mana', [
  ('senang', 'Aku tinggalnya di dalam layar, jadi bisa dibantu dari mana aja. Konsultasinya online lewat DM, nggak perlu ongkos bensin.', 'ketawa', 'Kamarnya ungu, sewanya gratis.')]),
 ('curhat', r'\bcurhat\b|\bcerita\b|lagi (bingung|sedih|pusing|down)|butuh (saran|solusi|bantuan|teman)|minta (saran|solusi|tolong)|tolong(in)?\b|bantu(in)?\b', [
  ('senang>semangat', 'Sini, cerita aja, kami dengerin. Tulis masalahnya satu kalimat di komentar. Kalau pribadi, lebih aman lewat DM, ya.', 'senang', 'Tisu sudah aku siapin.')]),
 ('follow', r'(sudah|udah|dah) (follow|pollow)|follback|folback|\bfollow\b', [
  ('girang', 'Makasih sudah follow! Sekarang kamu resmi jadi bolo, artinya teman. Kalau ada tugas yang bikin pusing, kamu tahu harus ke mana.', 'girang', 'Selamat datang di keluarga pusing!')]),
]

KULIAH = [
 ('makalah', r'makalah|\besai\b|\bessay\b|karya tulis|artikel ilmiah', [
  ('semangat', 'Makalah itu tiga bagian. Masalahnya apa, buktinya mana, kesimpulannya apa. Tulis isi dulu, pendahuluan terakhir. Biasanya jauh lebih cepat.', 'jahil', 'Aku selalu mulai dari kover.')]),
 ('jurnal', r'\bjurnal\b|referensi|daftar pustaka|sitasi|mendeley|zotero|\bapa style\b|footnote|google scholar', [
  ('mikir>senang', 'Cari jurnal di Google Scholar atau Garuda, saring lima tahun terakhir. Simpan di Mendeley atau Zotero, jadi daftar pustakanya tersusun otomatis.', 'ketawa', 'Dulu aku ketik satu-satu, nangis.')]),
 ('judul', r'judul (skripsi|ta|tesis|penelitian)|cari judul|bingung judul|topik (skripsi|ta)|pengajuan judul', [
  ('mikir>semangat', 'Cari judul itu dari masalah, bukan dari kata keren. Lihat keluhan di sekitarmu, baca bagian saran di skripsi lama, lalu pastikan datanya bisa kamu dapat.', 'ketawa', 'Judulku, pengaruh kasur terhadap mimpi.')]),
 ('sempro', r'sempro|seminar proposal|proposal (skripsi|penelitian)|seminar hasil|semhas', [
  ('semangat', 'Buat seminar proposal, kuasai tiga jawaban. Kenapa topik ini, apa bedanya dari penelitian lain, dan kenapa pakai metode itu. Sisanya, napas.', 'panik', 'Aku lupa bagian napasnya.')]),
 ('sidang', r'\bsidang\b|pendadaran|penguji|ujian skripsi', [
  ('semangat', 'Sidang itu bukan diadili, tapi cerita hasil kerjamu. Latihan sepuluh menit, siapkan sepuluh pertanyaan tersulit. Kalau nggak tahu, bilang akan diperbaiki.', 'senang', 'Jangan bilang tanya Bolo aja.')]),
 ('bab', r'\bbab ?(1|2|3|4|5|satu|dua|tiga|empat|lima)\b|latar belakang|rumusan masalah|metodologi|metode penelitian|landasan teori|tinjauan pustaka', [
  ('mikir>semangat', 'Bab satu menjawab kenapa, bab dua apa kata ahli, bab tiga gimana caranya, bab empat hasilnya, bab lima artinya. Kalau bingung, balik ke rumusan masalah.', 'jahil', 'Bab enamnya, nangis bareng.')]),
 ('dosen', r'dosen (killer|galak|ghosting|susah|sibuk|nggak|ga|gak|php)|chat dosen|hubungi dosen|dospem', [
  ('mikir>senang', 'Chat dosen itu singkat. Salam, nama dan NIM, keperluan, usulan waktu, terima kasih. Kirim di jam kerja, dan tunggu sehari sebelum mengingatkan.', 'ketawa', 'Jangan dibuka dengan, P.')]),
 ('presentasi', r'presentasi|\bppt\b|power ?point|canva|grogi|gugup|demam panggung|public speaking', [
  ('semangat', 'Satu slide, satu ide, tulisan sedikit. Hafalkan kalimat pembuka dan penutupnya aja, tengahnya cerita. Gugup itu wajar, artinya kamu peduli.', 'malu', 'Aku pernah presentasi ke tembok.')]),
 ('praktikum', r'praktikum|laprak|laporan (praktikum|pkl|magang|kkn)|\bkkn\b|\bpkl\b|asprak', [
  ('mikir', 'Laporan praktikum ditulis di hari yang sama, selagi masih ingat. Foto hasilnya, catat error-nya. Yang mahal itu pembahasannya, bukan langkah-langkahnya.', 'ketawa', 'Ingatanku cuma tahan sejam.')]),
 ('office', r'microsoft word|\bword\b|daftar isi|nomor halaman|margin|\bexcel\b|vlookup|spreadsheet|rumus excel', [
  ('senang', 'Di Word, pakai gaya Heading, nanti daftar isinya jadi otomatis. Di Excel, rapikan dulu tabelnya, satu baris satu data, baru main rumus.', 'kaget', 'Jadi selama ini titik-titiknya manual?')]),
 ('waktu', r'(atur|bagi|manajemen|manage) waktu|prokrastinasi|nunda|menunda|nggak fokus|ga fokus|gak fokus|susah fokus|distraksi|sambil kerja|kuliah sambil', [
  ('semangat', 'Coba dua puluh lima menit kerja, lima menit istirahat, HP di ruangan lain. Mulai dari yang paling kecil, karena semangat biasanya datang setelah mulai.', 'jahil', 'HP-ku di ruangan lain, aku nyusul.')]),
 ('belajar', r'cara belajar|tips belajar|susah (paham|ngerti|hafal)|nggak (paham|ngerti)|ga (paham|ngerti)|gak (paham|ngerti)|lupa materi', [
  ('semangat', 'Belajar paling ampuh itu ngajarin. Tutup bukunya, jelasin ke bantal pakai bahasa sendiri. Bagian yang macet, itu yang dibaca ulang besok dan tiga hari lagi.', 'ketawa', 'Bantalku sudah lulus duluan.')]),
 ('ipk', r'\bipk\b|\bips\b|nilai (jelek|turun|anjlok)|ngulang (matkul|mata kuliah)|nggak lulus|ga lulus|gak lulus|nilai e\b', [
  ('sedih>semangat', 'Nilai turun itu kabar, bukan vonis. Cari tahu bagian mana yang jatuh, temui dosennya, dan ulang yang SKS-nya besar dulu. Masih bisa dikejar.', 'senang', 'Aku juga pernah remedial napas.')]),
 ('salah_jurusan', r'salah jurusan|pindah jurusan|nyesel (kuliah|jurusan|masuk)|mau berhenti kuliah|\bdrop ?out\b', [
  ('sedih>senang', 'Banyak yang merasa begitu, kamu nggak sendirian. Bedakan dulu, jurusannya yang salah, atau kamu lagi capek. Ngobrol sama dosen wali sebelum memutuskan.', 'senang', 'Peluk jauh dari asisten.')]),
 ('biaya_kuliah', r'\bukt\b|beasiswa|\bkip\b|\blpdp\b|biaya kuliah|uang kuliah', [
  ('semangat', 'Cek bagian kemahasiswaan kampusmu, biasanya ada keringanan, beasiswa prestasi, atau KIP Kuliah. Siapkan berkasnya dari sekarang, jangan nunggu pengumuman.', 'senang', 'Syaratnya dibaca sampai bawah, ya.')]),
 ('organisasi', r'organisasi|\bukm\b|\bbem\b|himpunan|\bhima\b|ospek|\bmaba\b|panitia', [
  ('senang', 'Ikut satu organisasi dulu, yang kamu suka, terus serius di situ. Teman dan pengalamannya kepakai sampai kerja. Yang penting, tugas tetap jalan.', 'jahil', 'Aku masuk seksi konsumsi.')]),
 ('teman', r'(nggak|ga|gak|belum) punya (teman|temen)|kesepian|introvert|susah (bergaul|berteman)|homesick|kangen rumah|anak rantau', [
  ('sedih>senang', 'Awal kuliah memang sering sepi, itu normal. Mulai kecil, sapa teman sebelah, tanya tugas. Sering-sering telepon rumah juga nggak bikin kamu kurang dewasa.', 'senang', 'Mulai hari ini, kami temanmu.')]),
]

INFORMATIKA = [
 ('baru_if', r'(baru|mau|calon|masuk|anak|mahasiswa|jurusan|kuliah).{0,12}(informatika|\bif\b|\bti\b|teknik informatika|ilkom|ilmu komputer|\bit\b|sistem informasi)|informatika', [
  ('girang>semangat', 'Selamat datang di informatika! Semester awal, kuasai tiga hal. Logika, satu bahasa pemrograman, dan kebiasaan membaca error. Pelan-pelan, semua orang mulai dari nol.', 'ketawa', 'Terus jangan lupa tidur, ya.'),
  ('senang>semangat', 'Anak informatika baru, ya? Rahasianya, ngoding tiga puluh menit tiap hari, bukan tujuh jam semalam sebelum dikumpul. Sedikit tapi rutin itu menang.', 'jahil', 'Bolo baru sadar semester lima.')]),
 ('nol', r'(dari|mulai) nol|nggak (bisa|pernah) (coding|ngoding)|ga (bisa|pernah) (coding|ngoding)|gak (bisa|pernah) (coding|ngoding)|belum bisa (coding|ngoding)|gaptek|mulai belajar|belajar (coding|ngoding|program)|takut (coding|ngoding)', [
  ('semangat', 'Belum bisa ngoding itu wajar, makanya kuliah. Mulai dari variabel, percabangan, perulangan, fungsi. Empat itu dulu, sambil bikin program kecil, misalnya kalkulator.', 'senang', 'Aku mulai dari nyalain komputer.')]),
 ('mtk_if', r'(informatika|coding|ngoding|program).{0,25}(matematika|mtk|hitung)|(matematika|mtk|hitung).{0,25}(informatika|coding|ngoding|program)|kalkulus|diskrit|aljabar|matriks', [
  ('mikir>semangat', 'Informatika memang ada matematikanya, seperti kalkulus, diskrit, aljabar linear. Tapi yang dilatih itu logikanya. Nggak harus jenius, yang penting mau latihan soal.', 'ketawa', 'Jariku sepuluh, kalkulusnya sejuta.')]),
 ('laptop_if', r'laptop.{0,22}(informatika|coding|ngoding|kuliah|program|bagus|rekomendasi|spek|cocok)|(rekomendasi|spek|spesifikasi|beli|pilih|cari).{0,12}laptop|\bram\b|\bssd\b|macbook', [
  ('mikir>senang', 'Buat informatika, utamakan RAM enam belas giga, atau delapan yang bisa ditambah, SSD lima ratus dua belas giga, dan prosesor kelas menengah. Kartu grafis cuma perlu kalau main tiga dimensi, game, atau AI.', 'jahil', 'Lampu warna-warni nggak nambah IPK.')]),
 ('bahasa_awal', r'bahasa (pemrograman|program|apa|pertama)|belajar (python|java|apa dulu|bahasa apa)|mulai dari (bahasa )?(mana|apa)|python atau|java atau|c\+\+', [
  ('mikir>semangat', 'Bahasa pertama yang paling ramah itu Python. Kalau kampusmu pakai C atau Java, ikuti kampus dulu. Logikanya sama, nanti pindah bahasa tinggal ganti aksen.', 'ketawa', 'Bahasa kalbu masuk, nggak?')]),
 ('beda_jurusan', r'(beda|bedanya|perbedaan|bagusan|pilih|mending).{0,30}(informatika|sistem informasi|\bsi\b|\bti\b|ilkom|rpl|tkj)', [
  ('mikir', 'Singkatnya, informatika fokus bikin perangkat lunaknya, sistem informasi menghubungkan teknologi dengan bisnis, teknik komputer lebih dekat ke perangkat kerasnya. Cek kurikulumnya, tiap kampus bisa beda.', 'jahil', 'Kalau aku, jurusan konsumsi.')]),
 ('cewek_it', r'(cewek|cewe|perempuan|wanita).{0,22}(informatika|\bit\b|coding|ngoding|programmer|teknik)', [
  ('semangat', 'Bisa banget! Orang yang menulis algoritma komputer pertama itu perempuan, namanya Ada Lovelace. Komputer nggak pernah nanya kamu siapa, cuma nanya titik komanya mana.', 'girang', 'Dengar, tuh! Aku bangga!')]),
 ('smk', r'\bsmk\b|\bsma\b|\bips\b.{0,14}(informatika|it\b|coding)|\brpl\b|\btkj\b|\bipa\b.{0,14}informatika', [
  ('senang', 'Dari SMK, SMA, IPA, atau IPS, semua bisa ngejar. Yang dari SMK biasanya menang start, yang lain menang penasaran. Semester dua udah sama-sama pusing.', 'ketawa', 'Pusing menyatukan kita semua.')]),
 ('prospek', r'prospek|lulusan informatika|kerja (di mana|apa|kemana)|peluang kerja|susah (cari )?kerja|dicari perusahaan|masa depan (it|informatika)', [
  ('mikir>semangat', 'Lulusannya bisa jadi pengembang web, aplikasi, game, analis data, keamanan siber, penguji perangkat lunak, sampai desainer antarmuka. Saingannya banyak, jadi portofolio itu kuncinya.', 'senang', 'Atau jadi maskot, kayak kami.')]),
 ('gaji', r'gaji(nya)?.{0,18}(programmer|it\b|informatika|developer|data)|programmer.{0,14}gaji|gaji it', [
  ('mikir', 'Gaji programmer beda-beda, tergantung kota, perusahaan, dan kemampuan. Jangan percaya angka di konten motivasi. Cek lowongan asli di kotamu, itu patokan paling jujur.', 'sedih', 'Gajiku gorengan dua biji.')]),
 ('ai_ganti', r'(ai|chat ?gpt|robot).{0,22}(ganti|gantikan|gantiin|rebut|hapus|menggeser)|programmer.{0,20}(punah|digantikan|mati|masih dibutuhkan)|coding masih', [
  ('mikir>semangat', 'AI memang makin jago nulis kode, jadi pekerjaan programmer berubah. Yang tetap dicari, orang yang paham masalahnya, bisa memeriksa hasilnya, dan bertanggung jawab. Jadi, dasarnya wajib kuat.', 'ketawa', 'Kami AI, dan kami masih salah.')]),
 ('pakai_ai', r'(pakai|pake|gunakan|boleh).{0,12}(ai\b|chat ?gpt|gemini|copilot|claude)|chat ?gpt|gemini|copilot', [
  ('mikir>senang', 'AI boleh jadi tutor, jangan jadi joki. Minta dia menjelaskan, bukan cuma menjawab. Cek ulang hasilnya, dan ikuti aturan dosenmu. Kalau nggak bisa jelasin, jangan dikumpul.', 'jahil', 'Ditanya dosen, jawabnya loading.')]),
 ('portofolio', r'portofolio|portfolio|github|\bgit\b|sertifikat|sertifikasi|bootcamp|linkedin', [
  ('semangat', 'Portofolio cukup tiga proyek, tapi selesai dan bisa dicoba. Taruh di GitHub, kasih penjelasan masalah dan solusinya. Sertifikat itu bonus, karya itu bukti.', 'ketawa', 'Proyekku namanya, coba satu final revisi.')]),
 ('magang', r'magang|\bmsib\b|internship|fresh ?grad|pengalaman kerja|first job|kerja pertama', [
  ('semangat', 'Magang mulai dicari semester empat atau lima. Siapkan CV satu halaman, tiga proyek, dan kalimat perkenalan singkat. Ditolak sepuluh kali itu biasa, lanjut yang kesebelas.', 'senang', 'Aku ditolak mantan, tetap lanjut.')]),
 ('freelance', r'freelance|kerja remote|remote|\bwfh\b|cari klien|klien|sampingan|side ?job|cari uang dari coding', [
  ('mikir>semangat', 'Mau freelance, mulai dari proyek kecil buat orang yang kamu kenal. Sepakati fitur, waktu, dan jumlah revisi secara tertulis. Itu yang menyelamatkan kamu jam dua pagi.', 'nangis', 'Cuma ganti sedikit, katanya.')]),
 ('web', r'front ?end|back ?end|full ?stack|\bhtml\b|\bcss\b|javascript|react|laravel|belajar web|web developer|node ?js', [
  ('semangat', 'Jalur web itu, HTML, CSS, JavaScript, baru kerangka kerja seperti React atau Laravel. Jangan loncat ke kerangka dulu, nanti bingung yang error itu kamu atau dia.', 'ketawa', 'Biasanya sih, kamu, Bolo.')]),
 ('html', r'html (itu )?(bahasa pemrograman|bahasa program)|html termasuk', [
  ('jahil>ketawa', 'HTML itu bahasa penanda, bukan bahasa pemrograman, karena nggak punya logika. Tapi tanpa dia, web-mu telanjang. Jadi, hormati HTML.', 'jahil', 'Perang dimulai di kolom komentar.')]),
 ('mobile', r'flutter|kotlin|android studio|\bios\b|swift|aplikasi (hp|android|mobile)|react native|playstore', [
  ('semangat', 'Buat aplikasi HP, pilih satu. Flutter kalau mau Android dan iPhone sekaligus, Kotlin kalau fokus Android. Bikin aplikasi catatan dulu sampai jadi.', 'ketawa', 'Laptopku nangis buka emulator.')]),
 ('gamedev', r'(bikin|buat|belajar|jadi).{0,10}(game|gim)|game dev|unity|unreal|godot', [
  ('girang>semangat', 'Bikin game? Seru! Mulai dari Godot atau Unity, dan buat game super kecil, misalnya menangkap apel. Game pertama harus selesai, bukan harus viral.', 'girang', 'Aku mau jadi bos terakhirnya!')]),
 ('data', r'data (science|scientist|analyst|analis)|machine learning|deep learning|belajar ai|bikin ai|\bml engineer\b|big data|data engineer', [
  ('mikir>semangat', 'Jalur data dan AI, kuasai Python, SQL, statistik dasar, baru machine learning. Kebanyakan waktunya dipakai buat membersihkan data, bukan bikin robot.', 'jahil', 'Kamarnya sendiri belum dibersihin.')]),
 ('siber', r'cyber|siber|hacker|hacking|\bhack\b|keamanan|pentest|ethical|retas', [
  ('mikir>semangat', 'Keamanan siber itu keren, asal legal. Belajar jaringan, Linux, lalu latihan di tempat resmi seperti TryHackMe. Jangan pernah coba ke akun atau sistem orang tanpa izin.', 'jahil', 'Wifi tetangga juga termasuk, Bolo.')]),
 ('jaringan', r'jaringan|mikrotik|cisco|router|subnet|ip address|\blinux\b|ubuntu|server|cloud|\baws\b|devops|docker', [
  ('mikir', 'Dunia jaringan dan server, mulai dari alamat IP, subnet, dan perintah dasar Linux. Pasang Linux di mesin virtual, jadi kalau rusak, tinggal hapus.', 'ketawa', 'Coba kalau mantan bisa begitu.')]),
 ('uiux', r'ui ?/?ux|figma|desain(er)? (antarmuka|ui|web|aplikasi)|product designer', [
  ('senang', 'UI itu tampilannya, UX itu rasanya. Belajar Figma, lalu tiru tiga aplikasi favoritmu buat latihan. Terus tanya orang, tombolnya ketemu atau nggak.', 'ketawa', 'Tombol keluarnya disembunyiin dong.')]),
 ('algoritma', r'algoritma|struktur data|\bsorting\b|rekursi|rekursif|linked list|\bstack\b|\bqueue\b|big ?o\b|\btree\b|pointer|flowchart|pseudocode|array|looping|perulangan', [
  ('mikir>semangat', 'Algoritma itu resep, struktur data itu wadahnya. Gambar dulu di kertas, jalankan pakai angka kecil, baru diketik. Yang susah biasanya jadi kelihatan.', 'jahil', 'Kertasnya jadi pesawat duluan.'),
  ('ketawa>mikir', 'Rekursi itu fungsi yang memanggil dirinya sendiri, jadi wajib punya titik berhenti. Kalau nggak, dia muter terus kayak aku nyari kacamata.', 'ketawa', 'Kacamatanya kan dipakai, Bolo!')]),
 ('oop', r'\boop\b|\bpbo\b|berorientasi ob[jy]ek|\bclass\b|inheritance|polimorfisme|polymorphism|enkapsulasi|\bobject\b', [
  ('mikir>senang', 'Kelas itu cetakan kue, objek itu kuenya. Inheritance artinya cetakan anak ikut cetakan induk. Enkapsulasi, isinya dibungkus biar nggak dicolek sembarangan.', 'lapar', 'Kok aku jadi lapar, ya?')]),
 ('database', r'database|basis data|\bsql\b|mysql|\berd\b|normalisasi|\bjoin\b|query|phpmyadmin|xampp', [
  ('mikir', 'Basis data mulai dari menggambar ERD. Satu tabel satu urusan, kasih kunci utama, baru dihubungkan. Kalau XAMPP nggak mau nyala, cek dulu port-nya dipakai program lain atau nggak.', 'ketawa', 'Aku sama Bolo, hubungan satu ke banyak utang.')]),
 ('err_null', r'null ?pointer|undefined|\bnull\b|\bnan\b|none ?type|segmentation|segfault|index out|out of (range|bound)', [
  ('mikir>semangat', 'Itu artinya kamu memakai sesuatu yang isinya kosong, atau di luar batas. Cetak nilainya tepat sebelum baris error, nanti ketahuan siapa yang kosong.', 'ketawa', 'Yang kosong dompetnya.')]),
 ('err_syntax', r'syntax ?error|titik koma|semicolon|indentasi|indentation|kurung kurawal|unexpected|parse error', [
  ('ketawa>senang', 'Itu salah tulis. Cek barisnya, dan satu baris di atasnya. Biasanya kurang titik koma, kurung belum ditutup, atau spasinya campur sama tab.', 'nangis', 'Tiga jamku hilang gara-gara itu.')]),
 ('err_modul', r'module ?not ?found|import ?error|no module|\bpip\b|\bnpm\b|install (library|python|node)|not recognized|command not found|composer', [
  ('mikir', 'Artinya pustakanya belum terpasang, atau terpasang di tempat lain. Cek versinya, aktifkan lingkungan proyeknya, lalu pasang ulang di situ.', 'jahil', 'Dimatiin, dinyalain, berdoa.')]),
 ('err_web', r'\b404\b|\b500\b|\b403\b|\bcors\b|localhost|server error|connection refused|gagal koneksi|access denied', [
  ('mikir>senang', 'Empat kosong empat, alamatnya salah. Lima ratus, kode server-nya bermasalah, lihat catatan log. Connection refused, servernya belum dinyalain.', 'ketawa', 'Kalau empat kosong tiga, kamu nggak diajak.')]),
 ('err_git', r'(merge )?conflict|git (push|pull|merge|error)|lupa (push|commit)|ketimpa', [
  ('kaget>senang', 'Tenang, konflik di Git bukan perang. Buka file-nya, pilih kode yang benar, hapus tandanya, simpan, lalu commit. Dan jangan coba push paksa di proyek bareng.', 'panik', 'Terlambat, Bolo sudah pencet.')]),
 ('err_umum', r'(program|kode|code|coding|script|web|aplikasi).{0,14}(error|eror|\bbug\b|nggak jalan|ga jalan|gak jalan|gagal|rusak)|error (terus|mulu)|debug(ging)?|cara (baca|benerin) error', [
  ('semangat', 'Cara debug yang benar. Baca pesan error, cari baris filemu sendiri, cetak isi variabelnya, ubah satu hal, lalu coba lagi. Jangan ubah lima hal sekaligus.', 'jahil', 'Bolo ubah sepuluh, jadi dua puluh error.')]),
 ('aplikasi_kode', r'vs ?code|visual studio|text editor|\bide\b|intellij|pycharm|sublime|dark mode|mode gelap', [
  ('senang', 'Pemula pakai VS Code, gratis dan ringan. Pasang ekstensi seperlunya, aktifkan simpan otomatis, dan belajar pintasan keyboard-nya.', 'ketawa', 'Mode gelap nambah percaya diri lima puluh persen.')]),
 ('lulus', r'lulus (tepat waktu|cepat|kapan)|semester (tua|akhir|berapa|[1-9]|1[0-4])|kapan lulus|wisuda', [
  ('semangat', 'Biar lulus lancar, cek syarat SKS dari sekarang, cicil topik skripsi semester enam, dan jaga satu jam seminggu buat skripsi. Semua orang punya waktunya sendiri.', 'senang', 'Nanti aku yang lempar konfetinya!')]),
 ('negeri_swasta', r'(kampus|univ|universitas|kuliah).{0,16}(negeri|swasta|terbaik|bagus)|\bptn\b|\bpts\b|\bsnbt\b|\bsnbp\b|\butbk\b|gap ?year', [
  ('senang>semangat', 'Negeri atau swasta, dua-duanya bisa sukses. Lihat akreditasi jurusannya, biayanya, dan jaraknya. Buat kerja di dunia IT, karyamu yang paling banyak bicara.', 'senang', 'Dan kantinnya. Kantin itu penting.')]),
]

CITACITA = [
 ('cita_prog', CITA + r'(programmer|developer|software engineer|pengembang)', [
  ('girang>semangat', 'Jadi programmer? Mantap! Mulai hari ini, pilih satu bahasa, bikin satu program kecil tiap minggu. Setahun lagi kamu punya lima puluh karya.', 'senang', 'Sama lima puluh gelas kopi.')]),
 ('cita_hacker', CITA + r'(hacker|cyber|peretas)', [
  ('mikir>semangat', 'Jadilah hacker yang baik, yang dibayar untuk menemukan celah sebelum orang jahat. Belajar jaringan dan Linux dulu, dan selalu pakai izin tertulis.', 'jahil', 'Topinya putih, bukan ungu ya, Bolo?')]),
 ('cita_game', CITA + r'(game dev\w*|pembuat game|bikin game|pro ?player|gamer)', [
  ('girang>mikir', 'Keren! Kalau mau bikin game, belajar pemrograman, desain, dan cerita. Kalau mau jadi pemain profesional, latihannya serius kayak atlet, jadi sekolahnya tetap dijaga, ya.', 'semangat', 'Aku dukung dari bangku penonton.')]),
 ('cita_data', CITA + r'(data|\bai\b|ilmuwan|peneliti|profesor|dosen)', [
  ('takjub>semangat', 'Cita-cita hebat! Peneliti itu orang yang nggak berhenti bertanya kenapa. Biasakan membaca, mencatat, dan menguji sendiri. Rasa penasaranmu itu modal utama.', 'senang', 'Kenapa, kenapa, kenapa? Gitu, ya?')]),
 ('cita_dokter', CITA + r'(dokter|perawat|bidan|apoteker|tenaga medis)', [
  ('takjub>semangat', 'Mulia banget! Kuatkan biologi dan kimia, dan latih sabar sama telaten. Jalannya panjang, tapi tiap langkahnya bisa menolong orang.', 'senang', 'Tolong periksa kepala Bolo dulu.')]),
 ('cita_guru', CITA + r'(guru|pengajar|tutor|ustad)', [
  ('senang>semangat', 'Guru itu yang bikin semua cita-cita lain jadi mungkin. Latihannya mulai sekarang, jelasin satu materi ke teman sampai dia bilang, oh, gitu.', 'senang', 'Aku muridnya, Bolo tukang kapur.')]),
 ('cita_abdi', CITA + r'(polisi|tentara|\btni\b|\bpolri\b|pilot|pramugari|pelaut|damkar|pemadam)', [
  ('semangat', 'Siap, gerak! Jaga fisik, tidur cukup, disiplin dari hal kecil, dan cek syarat resmi pendaftarannya dari sekarang. Jangan percaya yang janji bisa meloloskan.', 'ketawa', 'Bolo push-up sekali, langsung tidur.')]),
 ('cita_pns', CITA + r'(pns|asn|cpns|pegawai negeri|kerja kantoran)', [
  ('senang', 'Cita-cita yang mantap. Cek formasi jurusanmu di situs resmi, dan cicil latihan soal tiap hari. Ingat, seleksi resmi nggak memungut biaya.', 'jahil', 'Aku pengin jadi kursi kantornya aja.')]),
 ('cita_usaha', CITA + r'(pengusaha|bos\b|ceo|bisnis|startup|kaya\b|sukses|sultan|miliarder)', [
  ('semangat', 'Siap, calon bos! Mulai dari satu masalah orang di sekitarmu, tawarkan solusi kecil, layani sepuluh orang pertama dengan baik. Catat uang masuk dan keluar dari hari pertama.', 'jahil', 'Jangan lupa asisten lama, Bos.')]),
 ('cita_konten', CITA + r'(youtuber|tiktoker|konten kreator|content creator|influencer|selebgram|artis|penyanyi|aktor|idol|streamer|seleb)', [
  ('girang>semangat', 'Asyik! Pilih satu topik yang kamu suka, unggah rutin, dan perbaiki satu hal di tiap video. Sekolahnya jangan ditinggal, itu bahan ceritamu nanti.', 'girang', 'Kolab sama kami, dong!')]),
 ('cita_atlet', CITA + r'(atlet|pemain bola|pesepak ?bola|pebulutangkis|petinju|pelari)', [
  ('semangat', 'Mantap! Cari klub dan pelatih yang baik, latihan teratur, makan dan istirahat cukup. Yang bikin juara biasanya latihan saat lagi malas.', 'ketawa', 'Bolo atlet lari dari tugas.')]),
 ('cita_seni', CITA + r'(desainer|animator|ilustrator|seniman|pelukis|komikus|arsitek|fotografer|penulis|novelis|editor)', [
  ('takjub>semangat', 'Wah, jiwa seni! Aku dan asisten ini juga hasil karya animator, lho. Latihan tiap hari, kumpulkan sepuluh karya terbaik, dan berani minta kritik.', 'malu', 'Makanya aku cantik begini.')]),
 ('cita_hukum', CITA + r'(pengacara|hakim|jaksa|diplomat|psikolog|akuntan|jurnalis|wartawan|penerjemah)', [
  ('senang>semangat', 'Profesi hebat. Kuncinya banyak membaca, teliti, dan pintar mendengar. Cari satu orang yang sudah bekerja di bidang itu, tanya seperti apa hari-harinya.', 'jahil', 'Aku pengacara kalau Bolo telat.')]),
 ('cita_masak', CITA + r'(chef|koki|barista|pemilik (kafe|restoran|warung)|petani|peternak)', [
  ('lapar>semangat', 'Aku dukung sepenuh perut! Kuasai lima menu dasar dulu, catat takarannya, dan minta orang jujur buat mencicip. Aku sukarela.', 'lapar', 'Aku juga! Antre di belakang Bolo.')]),
 ('cita_astro', CITA + r'(astronot|presiden|superhero|ironman|naruto|ultraman|naga|kucing)', [
  ('takjub>ketawa', 'Cita-citanya setinggi langit, aku suka! Langkah pertamanya sama kayak yang lain, selesaikan PR malam ini. Pahlawan juga ngerjain PR.', 'ketawa', 'Superman aja remedial fisika.')]),
 ('cita_belum', r'(belum|nggak|ga|gak|tidak) (tahu|tau|punya) cita|bingung (cita|masa depan|mau jadi|jurusan|milih)|masa depan|passion|minat bakat|overthinking|insecure|takut gagal|gagal terus|quarter life', [
  ('sedih>semangat', 'Belum tahu mau jadi apa itu wajar. Jangan cari satu jawaban buat seumur hidup. Coba tiga hal kecil bulan ini, lihat mana yang bikin kamu lupa waktu.', 'senang', 'Pelan-pelan, kami temani.'),
  ('senang>semangat', 'Takut gagal itu artinya kamu peduli. Gagal sekali bukan berarti kamu gagal. Aku aja lupa titik koma seribu kali, sekarang jadi host.', 'ketawa', 'Dan masih lupa sampai hari ini.')]),
 ('cita_ortu', r'(orang ?tua|ortu|mama|papa|ibu|ayah|bapak).{0,20}(nggak|ga|gak|tidak|larang|marah|maksa|setuju|nyuruh|kecewa|banding)', [
  ('sedih>senang', 'Berat, ya. Coba ajak ngobrol pas suasananya santai, bawa rencana yang jelas, dan dengarkan dulu kekhawatiran mereka. Kadang mereka cuma takut kamu susah.', 'senang', 'Semangat, Kak. Kamu nggak sendirian.')]),
 ('cita', r'cita[- ]?cita|impian|mau jadi apa|pengen jadi|pengin jadi|ingin jadi', [
  ('takjub>semangat', 'Wah, aku suka orang yang punya cita-cita! Tulis di kertas, pecah jadi langkah paling kecil, terus kerjakan satu hari ini. Kami dukung dari sini.', 'girang', 'Aamiin! Aku ikut tepuk tangan!'),
  ('senang>semangat', 'Cita-cita itu bukan harus cepat, tapi harus jalan. Tanya dirimu, apa satu hal yang bisa aku pelajari minggu ini supaya lebih dekat?', 'malu', 'Cita-citaku dilihat kamera dari kiri.')]),
]
# penutup setiap jawaban (bergiliran)
PENUTUP = [
 ('senang', 'Mau lebih jelas? Tanya admin lewat DM, ya.'),
 ('semangat', 'Lanjut tanya ke admin aja, langsung DM akun ini.'),
 ('senang', 'Kalau masih bingung, admin siap bantu di DM.'),
 ('jahil', 'Selengkapnya, tanya admin. Dia lebih pintar dari aku.'),
 ('senang', 'Detailnya boleh langsung ditanyakan ke admin, ya.'),
 ('semangat', 'Yuk, lanjut ngobrol sama admin di DM.'),
 ('ketawa', 'Sisanya serahkan ke admin. Tinggal DM aja.'),
 ('senang', 'Jangan ragu, tanya admin dulu, santai aja.'),
]
# kalau Bolo tidak tahu jawabannya
TIDAK_TAHU = [
 ('bingung>semangat', 'Jujur, yang ini aku belum tahu jawabannya. Daripada aku ngarang, mending langsung tanya admin lewat DM akun ini, ya.', 'ketawa', 'Tumben Bolo jujur.'),
 ('mikir>senang', 'Hmm, pertanyaanmu bagus, tapi di luar jangkauan topiku. Admin kami lebih paham, langsung DM aja, ya.', 'jahil', 'Topinya aja yang besar.'),
 ('kaget>ketawa', 'Wah, otakku langsung muter-muter! Yang ini biar admin yang jawab. Kirim pertanyaanmu lewat DM, ya.', 'bingung', 'Aku juga ikut pusing, Kak.'),
 ('bingung>senang', 'Aku belum nangkep maksudnya. Coba ceritakan lengkap ke admin lewat DM, nanti dibantu sampai jelas.', 'senang', 'Adminnya sabar, kok.'),
]
SEMUA = LAYANAN + KULIAH + INFORMATIKA + CITACITA
# contoh pertanyaan untuk tombol uji di panel
CONTOH = ['bolo joki itu apa bang', 'harganya berapa kak', 'cara order gimana', 'ini aman nggak', 'bisa joki skripsi nggak', 'bisa bikin website', 'aku baru kuliah informatika', 'informatika banyak matematika ya', 'laptop buat coding yang bagus apa', 'belajar bahasa pemrograman apa dulu', 'cita-cita aku jadi programmer', 'aku pengen jadi dokter', 'belum tau cita cita', 'undefined terus nih', 'programku error terus', 'dosen killer banget']
