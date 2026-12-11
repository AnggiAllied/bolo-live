"""Uji: apakah pertanyaan masuk ke topik yang benar."""
import sys
import otak, layanan, ngelantur
U = {'bolo joki itu apa':'apa_bolo','harga skripsi berapa':'harga','cara order gimana kak':'pesan','ini aman ga bang':'data_pribadi','penipu ya':'tipu_jasa','berapa lama jadinya':'lama','bisa joki skripsi ga':'skripsi_joki','joki uas dong':'ujian_joki','bisa bikin website':'web_app','dijamin dapat a ga':'nilai_a','turnitin ku tinggi':'plagiat','joki itu dosa ga sih':'legal','udah follow bang':'follow','kantornya di mana':'lokasi',
'bingung cari judul skripsi':'judul','besok sidang takut':'sidang','dosen killer banget':'dosen','gugup presentasi':'presentasi','nilai jelek ipk turun':'ipk','salah jurusan nih':'salah_jurusan','ukt mahal':'biaya_kuliah',
'aku baru kuliah informatika':'baru_if','maba informatika nih':'baru_if','gak bisa ngoding sama sekali':'nol','informatika banyak matematika ga':'mtk_if','laptop buat coding yang bagus apa':'laptop_if','bahasa pemrograman apa dulu':'bahasa_awal','bedanya informatika sama sistem informasi':'beda_jurusan','cewek masuk informatika susah ga':'cewek_it','ai bakal gantiin programmer ga':'ai_ganti','boleh pake chatgpt ga':'pakai_ai','gaji programmer berapa':'gaji','belajar html css':'web','rekursi itu apa':'algoritma','undefined terus':'err_null','syntax error mulu':'err_syntax','error 404':'err_web','git conflict':'err_git','programku error terus':'err_umum','xampp ga nyala':'database',
'cita cita aku programmer':'cita_prog','pengen jadi dokter':'cita_dokter','cita-citaku jadi guru':'cita_guru','mau jadi youtuber':'cita_konten','aku pengen jadi orang kaya':'cita_usaha','belum tau cita cita':'cita_belum','ortu ga setuju aku kuliah it':'cita_ortu','cita cita kamu apa':'cita','mau jadi naruto':'cita_astro','mau jadi hacker':'cita_hacker',
'nanam sawit yuk':'sawit','mbg lauknya apa':'mbg','kopdes merah putih':'kopdes','bumi datar':'alien','tung tung sahur':'anomali','p':'halah','asdfghjkl':'acak','halo bolo':'bolo','aku pengen mati':'berat','laptopku lemot':'laptop','tugas numpuk':'deadline','kak aku jomblo':'cinta','pinjam seratus':'uang','kenapa namanya bolo':'bolo','aku mau curhat cuma bingung':'curhat','semakin pusing aku':'ngantuk','kak aku belum mandi':'mandi','bantuin revisi skripsi':'skripsi','bilang apa tadi':'admin','siapa nama menteri di jepang tahun lalu':'politik','kenapa langit biru':'admin'}
s = 0
for q, a in U.items():
    r = otak.jawab('Rina', q)['topik']
    if r != a or not otak.aman(q): s += 1; print('SALAH', q, '->', r, 'harusnya', a, '' if otak.aman(q) else 'TERSARING')
print(len(U) - s, 'dari', len(U), 'benar')
E = set('ketawa kaget mikir senang sedih jahil semangat girang bingung takjub nangis malu bosan ngantuk marah panik datar lapar'.split())
for t in layanan.SEMUA:
    for e, j, e2, c in t[2]:
        if [x for x in e.split('>') + [e2] if x not in E]: s += 1; print('EMOSI?', t[0], e, e2)
print('topik', len(layanan.SEMUA) + len(ngelantur.TOPIK) + len(otak.BANK), 'kalimat', len(set(otak.semua())))
sys.exit(1 if s else 0)
