"""Menebak tampilan karakter penanya dari nama: 'c' = cewek, 'l' = cowok, 'n' = netral (nama dua-duanya bisa / tidak dikenal).
Hanya untuk memilih karakter 3D. Nama yang salah tebak tinggal ditambahkan ke daftar C atau L."""
import re
C = set('''rina rini rani ratna rara ririn risa riska rizka rosa rosi rosita ayu anisa annisa nisa nissa ani anita ana anna angel angelina amel amelia amalia alya aliya aliyah aisyah aisya aulia azizah azzahra zahra zahwa bela bella bunga cinta citra cici cindy cantika chika chelsea clara dara dea della delia desi dessy devi dewi dhea dian diana dinda dina dini diah dyah elsa ella elisa elis emi erna erni eva evi evita fani fanny farah fatimah febi feby fira fitri fitriani fitria gita gina hana hani hanna hesti icha ika iis ima imas indah indri ina inayah intan ira irma isna jasmine jessica jihan julia juli karina kartika kartini keisha keyla kirana laila laras larasati lala lestari lia lidya lilis lina linda lisa lita lulu luna mawar maya mega meli melati melisa mei meisya mila mira mirna mita monica mona nabila nadia nadya nafisa naila najwa nana nanda nani nayla natasha nia niken nina nindy nita novi novia novita nurul nuri nurhayati nova okta olivia oktavia pipit prita putri puput puspita rahma rahmawati raisa ratih reni reina renata resti retno ria ricca rida rifka rima rita riri salma salsa salsabila santi sari sarah sasa selly selvi sella sheila silvi silvia sinta shinta siska siti sofia sonia sri susi susan susanti syifa tania tari tasya tiara tika tina titi tiwi tuti ulfa uli umi ummi vania vera vina vita viola wati widya wulan winda windi yanti yani yuli yulia yuliana yuni yunita yola zaskia zulfa mbak neng teteh bunda emak mama mamah mami ibu bu cewek cewe girl girls ukhti nona miss princess ratu syahrini caca cica mimi nadin nadine fika vika eca lilik raya tata naura kayla zara ajeng sekar kinan kinanti gadis asisten'''.split())
L = set('''ade adi aditya adit agung agus ahmad akbar aldi alfian alif ali amir andi andika andre andrian angga anton anwar ardi arga ari arif arief aris arman arya asep aziz bagas bagus bambang bayu beni benny bima bobby boby bolo budi budiman candra catur cahyo cecep dadang dani daniel danu darma davin dede deden dedi denny deni dicky dika dimas dito dodi doni dony dwiki edi eddy edo eko erik erwin fadil fadli fahmi fahri faisal fajar farhan faris fauzan fauzi ferdi ferry fikri firman galang galih gilang gibran guntur gunawan hadi hafiz haikal hakim hamzah hari haris hasan hendra hendri henry heri herman husein ibnu ibrahim ikhsan ilham imam iman indra irfan irwan iqbal ivan iwan jaka jamal jefri joko johan jon jono joni kevin khairul kurnia kurniawan krisna leo lukman lutfi made malik marco mario maulana michael miko muhammad muhamad mohammad moh muh muhamad nanang naufal nizar noval oki opik panji parjo pras prasetyo putra radit raditya rafi rafli rahmat raka rama ramadhan rangga rendi rendy reno reza rian ricky rico rifki rifqi riko rio rival robi robby rofi roni ronald roy rudi ruli ryan saiful samsul sandi satria slamet sigit soni sony steven sugeng sugi surya suryadi syahrul tama taufik teddy tegar teguh tio tino toni tono topan tyo ujang umar untung usman wahyudi wahyu wawan wildan wisnu yadi yanto yoga yogi yohan yudi yusuf yuda yudha zaki zidan zainal mas mase abang bang pak bapak om kakang cowok cowo boy boys mr raja sultan pangeran kang akang aa udin paijo jarwo sopo juki ucup ujang otong'''.split())
NETRAL = set('rizki rizky dwi tri eka nur nanda kurnia ade sandi cahya wahyu putu kadek made nyoman fajar raya maulana'.split())   # sering dipakai keduanya
AKHIR_C = r'(wati|ningsih|yanti|yani|astuti|putri|ayu|tika|liana|lia|nia|rina|lina|tina|sari|anti|ella|issa|isa|yah|ita|ina|ika|ani|inda|ira|iya)$'
AKHIR_L = r'(wan|man|anto|yanto|arto|arno|ono|yono|udin|uddin|putra|syah|yadi|adi|udi|andi|endra|ansyah|us|ul|ardi|ardo|iko|edi)$'


def _satu(k):
    if k in NETRAL: return 'n'
    if k in C: return 'c'
    if k in L: return 'l'
    return ''


def tebak(nama):
    K = re.findall(r'[a-z]+', re.sub(r'([a-z])([A-Z])', r'\1 \2', re.sub(r'[\d_.]+', ' ', nama)).lower())
    H = [_satu(k) for k in K]
    sapaan = {'mbak', 'neng', 'teteh', 'bunda', 'mama', 'ibu', 'bu', 'cewek', 'cewe', 'girl', 'ukhti', 'miss', 'mas', 'abang', 'bang', 'pak', 'bapak', 'om', 'cowok', 'cowo', 'boy', 'mr'}
    for k, h in zip(K, H):
        if k in sapaan: return h
    for h in H:
        if h in 'cl' and h: return h
    if 'n' in H: return 'n'
    for k in K:
        if re.search(r'.{3}(wati|ningsih|yanti|astuti)$', k): return 'c'
        if re.search(r'.{3}(awan|anto|yono|udin|ansyah)$', k): return 'l'
    for k in K:                                                   # nama gabungan: putriayu, andigaming
        for n in range(len(k), 3, -1):
            h = _satu(k[:n])
            if h: return h
    for k in K:
        if len(k) >= 4:
            if re.search(AKHIR_C, k): return 'c'
            if re.search(AKHIR_L, k): return 'l'
    return 'n'


if __name__ == '__main__':
    U = dict(Rina='c', Dedi='l', Sari='c', Fajar='n', Nia='c', Budi='l', Ayu='c', Tono='l', Bayu='l', Putri='c', Eko='l', siti_nurhaliza99='c', andi_gaming='l', putriayu22='c', MuhammadRizky='l', rizki='n', Dwi='n', Wahyuningsih='c', Suparman='l', Kartika='c', mas_dwi='l', mbak_eka='c', xx123='n', Sulistyowati='c', Hermansyah='l', Gibran='l', Melani='c', BudiSantoso='l', user8812='n', Kevin='l', Salsabila='c', Purwanto='l')
    salah = [(n, tebak(n), j) for n, j in U.items() if tebak(n) != j]
    for x in salah: print('SALAH', *x)
    print(len(U) - len(salah), 'dari', len(U), 'benar')
    raise SystemExit(1 if salah else 0)
