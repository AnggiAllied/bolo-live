"""Server LIVE Bolo (hanya bisa dibuka dari laptop ini).   python server.py  -> http://127.0.0.1:8777/
/ = panggung   /panel = meja kendali.  Komentar dan gift: dari panel dan dari LIVE TikTok (tiktok.py)."""
import asyncio, hashlib, json, os, queue, random, re, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import otak, hadiah, penanya, tiktok
try: import edge_tts
except ImportError: edge_tts = None
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
HERE = os.path.dirname(os.path.abspath(__file__)); WEB = os.path.join(HERE, 'web'); SUARA = os.path.join(HERE, 'suara'); PORT = 8777
os.makedirs(SUARA, exist_ok=True)          # rekam.py juga memakai folder ini
VOICE = {'bolo': ('id-ID-ArdiNeural', '+6%', '-6Hz'), 'cewek': ('id-ID-GadisNeural', '+8%', '+4Hz'),
         'tamu_c': ('id-ID-GadisNeural', '+2%', '+28Hz'), 'tamu_l': ('id-ID-ArdiNeural', '+2%', '+14Hz'), 'tamu_n': ('id-ID-ArdiNeural', '+4%', '+30Hz')}   # suara penanya
KOLAM = ThreadPoolExecutor(2); kunci = threading.RLock(); ada = threading.Event(); antre = []; siap = queue.Queue(maxsize=1); klien = []; terakhir = {}
bicara = []   # kalimat yang diketik pendamping siaran
S = dict(jalan=True, dilewati=0, dijawab=0, no=0, sekarang='')


def suara(who, teks):
    """teks -> {'url','kata':[{w,t,d}]}; disimpan supaya kalimat yang sama tidak dibuat ulang"""
    teks = re.sub(r'[*_#<>{}]', '', teks); v, r, p = VOICE[who]; h = hashlib.md5(f'{v}{r}{p}{teks}'.encode()).hexdigest()[:16]
    mp, js = os.path.join(SUARA, h + '.mp3'), os.path.join(SUARA, h + '.json')
    if os.path.exists(js) and os.path.exists(mp): return dict(url='/suara/' + h + '.mp3', kata=json.load(open(js, encoding='utf-8')))
    if edge_tts is None: return dict(url='', kata=[])
    async def satu(kal):
        a, k = bytearray(), []
        async for c in edge_tts.Communicate(kal, v, rate=r, pitch=p, boundary='WordBoundary').stream():
            if c['type'] == 'audio': a += c['data']
            elif c['type'] == 'WordBoundary': k.append(dict(w=c['text'], t=c['offset'] / 1e7, d=c['duration'] / 1e7))
        return bytes(a), k
    async def buat():                                           # per kalimat (teks panjang sering diputus server), lalu digabung
        A, K, t0 = b'', [], 0.
        for kal in re.findall(r'[^.!?]+[.!?]*', teks):
            if not re.search(r'\w', kal): continue
            for ke in range(3):
                try: a, k = await asyncio.wait_for(satu(kal.strip()), 14); break
                except Exception:
                    if ke == 2: raise
                    await asyncio.sleep(1 + ke)
            A += a; K += [dict(w=x['w'], t=round(x['t'] + t0, 3), d=round(x['d'], 3)) for x in k]; t0 += len(a) * 8 / 48000   # mp3 48 kbps
        return A, K
    for _ in range(1):
        try:
            a, k = asyncio.run(buat())
            if not a: raise RuntimeError('kosong')
            open(mp, 'wb').write(a); json.dump(k, open(js, 'w', encoding='utf-8')); return dict(url='/suara/' + h + '.mp3', kata=k)
        except Exception as e: print('SUARA GAGAL', who, type(e).__name__, e, flush=True)
    return dict(url='', kata=[])                                  # panggung tetap jalan: teks tampil tanpa suara


def baris(who, teks, emosi='senang'): return dict(who=who, teks=teks, emosi=emosi, **suara(who, teks))


def kirim(tipe, **d):
    m = json.dumps(dict(tipe=tipe, **d), ensure_ascii=False)
    for q in list(klien):
        try: q.put_nowait(m)
        except queue.Full: pass


def status():
    with kunci: return dict(antrean=len(antre) + siap.qsize(), berikut=[a['nama'] for a in antre[:3]], daftar=[[a['id'], a['nama'], a['teks']] for a in antre[:8]], **{k: S[k] for k in ('jalan', 'dilewati', 'dijawab', 'sekarang')}, gift=[dict(nama=g[1], koin=g[3], emoji=g[4], ket=g[5]) for g in hadiah.DAFTAR], panggung=len(klien), tiktok=tiktok.status())


def komentar(nama, teks, dari='panel'):
    nama = re.sub(r'\s+', ' ', re.sub(r'[^\w .]', '', str(nama)))[:24].strip() or 'Penonton'; teks = otak.rapi(str(teks))
    if len(teks) < 2: return 'kosong'
    if not otak.berat(teks) and (not otak.aman(teks) or not otak.aman(nama)):
        with kunci: S['dilewati'] += 1
        kirim('status', **status()); return 'disaring'
    with kunci:
        if time.time() - terakhir.get(nama, 0) < 4 or any(a['nama'] == nama and a['teks'] == teks for a in antre): return 'terlalu cepat'
        if len(antre) >= 40:                                      # ramai: buang komentar biasa yang paling lama menunggu
            b = next((a for a in antre if not a['vip']), None)
            if not b: return 'antrean penuh'
            antre.remove(b)
        terakhir[nama] = time.time(); S['no'] += 1; antre.append(dict(id=S['no'], nama=nama, teks=teks, vip=0))
        for k in [k for k, v in terakhir.items() if time.time() - v > 600]: terakhir.pop(k)
    ada.set(); kirim('status', **status()); return 'masuk'


def gift(nama, hadiahnya='', banyak=1, koin=0):
    """hadiahnya = nama gift dari TikTok, banyak = jumlah beruntun, koin = harga satuan"""
    nama = re.sub(r'[^\w .]', '', str(nama))[:24].strip() or 'Penonton'
    if not otak.aman(nama): nama = 'Penonton'
    try: banyak = max(1, min(9999, int(banyak or 1))); koin = max(0, min(99999, int(koin or 0)))
    except (TypeError, ValueError): banyak, koin = 1, 0
    h = hadiah.cari(re.sub(r'[^\w .]', '', str(hadiahnya)), koin); total = h['koin'] * banyak
    with kunci:
        for a in antre:
            if a['nama'] == nama: a['vip'] = max(a['vip'], total)
        antre.sort(key=lambda a: (-a['vip'], a['id']))
    def jalan(): kirim('gift', nama=nama, hadiah=h['nama'], banyak=banyak, total=total, efek=h['efek'], emoji=h['emoji'], baris=list(KOLAM.map(lambda x: baris(*x), h['ucapan'])))
    threading.Thread(target=jalan, daemon=True).start(); kirim('status', **status()); return f"{h['emoji']} {h['nama']} x{banyak}"


def komentar_tiktok(nama, teks): komentar(nama if otak.aman(nama) else 'Penonton', teks, 'tiktok')


def pekerja():
    """selalu menyiapkan satu giliran di depan, jadi tidak ada jeda menunggu suara"""
    n = 0
    while True:
        ada.wait(1.)
        with kunci:
            if not antre or not S['jalan'] or siap.full(): a = None
            else: a = antre.pop(0)
            if not antre: ada.clear()
        if a is None: time.sleep(.15); continue
        try:
            j = otak.jawab(a['nama'], a['teks']); n += 1; jk = penanya.tebak(a['nama']); X = [('tamu_' + jk, a['teks'] if j['panggil'] == 'Kak' else f"Aku {j['panggil']}. {a['teks']}", 'senang' if j['topik'] != 'berat' else 'sedih'), ('bolo', j['jawab'], j['emosi']), ('cewek', j['celetuk'], j['emosi2'])]
            if j['topik'] not in ('berat', 'admin'): e, t = otak.penutup(); X.append(('bolo', t, e))   # setiap jawaban ditutup: tanya admin
            B = list(KOLAM.map(lambda x: baris(*x), X))                # semua kalimat dibuat bersamaan
            siap.put(dict(id=a['id'], nama=a['nama'], teks=a['teks'], jk=jk, vip=a['vip'], topik=j['topik'], efek=j['efek'], reaksi=j['reaksi'], baris=B))
        except Exception as e: print('GILIRAN GAGAL', e, flush=True)


TIPE = {'.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.json': 'application/json', '.png': 'image/png', '.glb': 'model/gltf-binary', '.mp3': 'audio/mpeg', '.ttf': 'font/ttf'}


class H(BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    def log_message(self, *a): pass
    def js(self, d, kode=200):
        b = json.dumps(d, ensure_ascii=False).encode(); self.send_response(kode); self.send_header('Content-Type', 'application/json'); self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)
    def lokal(self):
        return self.headers.get('Host', '') in (f'127.0.0.1:{PORT}', f'localhost:{PORT}') and self.headers.get('Origin', f'http://127.0.0.1:{PORT}') in (f'http://127.0.0.1:{PORT}', f'http://localhost:{PORT}')
    def do_GET(self):
        if not self.lokal(): return self.js({}, 403)
        p = self.path.split('?')[0]
        if p == '/api/status': return self.js(status())
        if p == '/api/aliran': return self.aliran()
        if p == '/': p = '/panggung.html'
        if p == '/panel': p = '/panel.html'
        akar, rel = (SUARA, p[7:]) if p.startswith('/suara/') else (WEB, p[1:])
        f = os.path.abspath(os.path.join(akar, rel))
        if not f.startswith(akar + os.sep) or not os.path.isfile(f): return self.js({}, 404)
        b = open(f, 'rb').read(); self.send_response(200); self.send_header('Content-Type', TIPE.get(os.path.splitext(f)[1], 'application/octet-stream')); self.send_header('Content-Length', str(len(b))); self.send_header('Cache-Control', 'no-cache'); self.end_headers()
        try: self.wfile.write(b)
        except OSError: pass
    def aliran(self):
        q = queue.Queue(maxsize=200); klien.append(q); self.send_response(200); self.send_header('Content-Type', 'text/event-stream'); self.send_header('Cache-Control', 'no-cache'); self.send_header('Connection', 'close'); self.end_headers()
        try:
            self.wfile.write(('data: ' + json.dumps(dict(tipe='status', **status())) + '\n\n').encode()); self.wfile.flush()
            while True:
                try: m = 'data: ' + q.get(timeout=10) + '\n\n'
                except queue.Empty: m = ': hidup\n\n'
                self.wfile.write(m.encode()); self.wfile.flush()
        except OSError: pass
        finally: klien.remove(q); self.close_connection = True
    def do_POST(self):
        n = int(self.headers.get('Content-Length', 0) or 0)
        if not self.lokal() or n > 20000: return self.js({}, 403)
        try: d = json.loads(self.rfile.read(n) or b'{}')
        except ValueError: return self.js({}, 400)
        p = self.path
        if p == '/api/komentar': return self.js(dict(hasil=komentar(d.get('nama', ''), d.get('teks', ''))))
        if p == '/api/gift': return self.js(dict(hasil=gift(d.get('nama', ''), d.get('hadiah', ''), d.get('banyak', 1), d.get('koin', 0))))
        if p == '/api/ucap':                                      # pendamping mengetik, Bolo/asisten mengucapkan
            t, w = otak.rapi(str(d.get('teks', '')), 220), 'cewek' if d.get('siapa') == 'cewek' else 'bolo'
            if len(t) < 2: return self.js(dict(hasil='kosong'))
            if not otak.aman(t): return self.js(dict(hasil='disaring'))
            em = d.get('emosi') if d.get('emosi') in ('senang', 'ketawa', 'kaget', 'mikir', 'sedih', 'jahil', 'semangat') else 'senang'
            bicara.append(baris(w, t, em)); return self.js(dict(hasil='masuk'))
        if p == '/api/pilih':                                     # dahulukan / buang komentar
            with kunci:
                a = next((x for x in antre if x['id'] == d.get('id')), None)
                if a:
                    antre.remove(a)
                    if d.get('aksi') == 'duluan': antre.insert(0, a)
            kirim('status', **status()); return self.js(status())
        if p == '/api/tiktok':
            if d.get('aksi') == 'sambung': tiktok.sambung(d.get('akun', ''), komentar_tiktok, gift)
            else: tiktok.putus()
            return self.js(status())
        if p == '/api/berikut':                                   # panggung minta giliran baru
            if bicara: g = dict(id=0, nama='', teks='', baris=[bicara.pop(0)])
            else:
                try: g = siap.get_nowait(); S['dijawab'] += 1; S['sekarang'] = g['nama']
                except queue.Empty: g = None; S['sekarang'] = ''
            if g is None and d.get('sepi') and S['jalan']: g = dict(id=0, nama='', teks='', baris=list(KOLAM.map(lambda x: baris(*(x if len(x) > 2 else (*x, 'senang'))), otak.ngobrol())))
            kirim('status', **status()); return self.js(dict(giliran=g))
        if p == '/api/atur':
            a = d.get('aksi')
            with kunci:
                if a == 'jeda': S['jalan'] = False
                if a == 'lanjut': S['jalan'] = True; ada.set()
                if a == 'kosongkan':
                    antre.clear()
                    while not siap.empty(): siap.get_nowait()
            if a in ('lewati', 'jeda', 'lanjut', 'kosongkan'): kirim('atur', aksi=a)
            kirim('status', **status()); return self.js(status())
        self.js({}, 404)


if __name__ == '__main__':
    tiktok.kabar = lambda: kirim('status', **status())
    _t = tiktok.tersimpan()
    if _t.get('aktif'): tiktok.sambung(_t.get('akun', ''), komentar_tiktok, gift)
    threading.Thread(target=pekerja, daemon=True).start()
    print(f'LIVE BOLO siap: http://127.0.0.1:{PORT}/  panel: http://127.0.0.1:{PORT}/panel', flush=True)
    srv = ThreadingHTTPServer(('127.0.0.1', PORT), H); srv.daemon_threads = True; srv.serve_forever()
