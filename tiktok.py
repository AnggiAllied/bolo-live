"""Pembaca LIVE TikTok (tidak resmi, hanya membaca; tanpa kata sandi, tidak mengirim apa pun ke TikTok).
Memakai pustaka TikTokLive; nama akun dikirim ke layanan penanda tangan api.eulerstream.com supaya bisa tersambung."""
import asyncio, json, logging, os, re, threading, time
HERE = os.path.dirname(os.path.abspath(__file__)); SIMPAN = os.path.join(HERE, 'tiktok.json')
try:
    from TikTokLive import TikTokLiveClient
    from TikTokLive.events import CommentEvent, ConnectEvent, DisconnectEvent, GiftEvent, LiveEndEvent
    import TikTokLive.client.errors as E
except ImportError: TikTokLiveClient = None
T = dict(akun='', aktif=False, keadaan='mati', pesan='', komentar=0, gift=0)
_gen = 0


def nama(u):
    """nama tampilan; kalau isinya cuma emoji, pakai username"""
    for n in (getattr(u, 'nickname', ''), getattr(u, 'unique_id', '') or getattr(u, 'display_id', '')):
        n = re.sub(r'[^\w .]', '', str(n or '')).strip()
        if len(re.findall(r'[A-Za-z]', n)) >= 2: return n[:24]
    return 'Penonton'


def status(): return dict(T)


def _atur(**k): T.update(k); kabar()
kabar = lambda: None          # diisi server


def sambung(akun, komentar, gift):
    """mulai membaca LIVE @akun di latar belakang; mencoba lagi sendiri sampai putus() dipanggil"""
    global _gen
    akun = re.sub(r'[^\w.]', '', str(akun).strip().lstrip('@'))[:30]
    if TikTokLiveClient is None: _atur(keadaan='gangguan', pesan='Pembaca TikTok belum terpasang. Jalankan lewat MULAI.bat.'); return
    if not akun: _atur(keadaan='mati', pesan='Isi nama akun dulu.'); return
    _gen += 1; _atur(akun=akun, aktif=True, keadaan='menyambung', pesan='', komentar=0, gift=0); json.dump(dict(akun=akun, aktif=True), open(SIMPAN, 'w'))
    threading.Thread(target=lambda: asyncio.run(_jalan(_gen, akun, komentar, gift)), daemon=True).start()


def putus():
    global _gen
    _gen += 1; _atur(aktif=False, keadaan='mati', pesan=''); json.dump(dict(akun=T['akun'], aktif=False), open(SIMPAN, 'w'))


def tersimpan():
    try: return json.load(open(SIMPAN))
    except (OSError, ValueError): return {}


async def _jalan(gen, akun, komentar, gift):
    gagal = 0
    while gen == _gen:
        tunggu = 30; c = TikTokLiveClient(akun); c.logger.setLevel(logging.ERROR); tugas = None

        async def k(e):
            if gen != _gen: return
            try:
                if (getattr(e.user, 'unique_id', '') or getattr(e.user, 'display_id', '')).lower() == akun.lower(): return     # komentar akun sendiri
                T['komentar'] += 1; komentar(nama(e.user), e.content)
            except Exception as x: print('KOMENTAR GAGAL', type(x).__name__, x, flush=True)

        async def g(e):
            if gen != _gen or e.streaking or not e.gift: return                                                              # gift beruntun dihitung sekali di akhir
            try: T['gift'] += 1; gift(nama(e.user), e.gift.name, e.repeat_count or 1, e.gift.diamond_count or 0); kabar()
            except Exception as x: print('GIFT GAGAL', type(x).__name__, x, flush=True)

        async def on(e): _atur(keadaan='tersambung', pesan='')
        c.add_listener(CommentEvent, k); c.add_listener(GiftEvent, g); c.add_listener(ConnectEvent, on)
        try:
            tugas = await c.start(process_connect_events=False); gagal = 0                                                   # komentar lama sebelum tersambung dilewati
            while gen == _gen and not tugas.done(): await asyncio.sleep(.5)
            if gen == _gen:
                tugas.exception() if not tugas.cancelled() else None
                _atur(keadaan='menyambung', pesan='Sambungan terputus, mencoba lagi.'); tunggu = 8
        except E.UserOfflineError: _atur(keadaan='menunggu', pesan='Akun belum LIVE. Akan tersambung sendiri begitu LIVE dimulai.')
        except E.UserNotFoundError: _atur(keadaan='gangguan', pesan='Akun tidak ditemukan. Cek ejaannya.'); tunggu = 120
        except E.SignatureRateLimitError as x: tunggu = min(900, max(60, int(getattr(x, 'retry_after', 120) or 120))); _atur(keadaan='gangguan', pesan=f'Terlalu sering menyambung, coba lagi dalam {tunggu // 60 + 1} menit.')
        except Exception as x:
            gagal += 1; tunggu = min(300, 20 * gagal); print('TIKTOK GAGAL', type(x).__name__, str(x)[:200], flush=True); _atur(keadaan='gangguan', pesan=f'Gagal tersambung ({type(x).__name__}), mencoba lagi.')
        finally:
            try: await asyncio.wait_for(c.disconnect(), 5)
            except Exception: pass
        t = time.time()
        while gen == _gen and time.time() - t < tunggu: await asyncio.sleep(.5)


if __name__ == '__main__':                       # python tiktok.py <akun> [detik]  -> uji baca saja, tidak ke panggung
    import sys
    import hadiah
    d = int(sys.argv[2]) if len(sys.argv) > 2 else 40; n = [0]
    def k(a, t):
        n[0] += 1; print('komentar, nama', len(a), 'huruf, isi', len(t), 'huruf')
    def g(a, h, b, o): print('GIFT', h, 'x', b, 'koin', o, '->', hadiah.cari(h, o)['efek'])
    kabar = lambda: print('keadaan:', T['keadaan'], T['pesan']); SIMPAN = os.devnull
    sambung(sys.argv[1], k, g); time.sleep(d); print(T)
