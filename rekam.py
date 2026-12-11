"""Rekam semua kalimat tetap sebelum siaran (sekali saja; yang sudah ada dilewati)."""
import otak, hadiah, server
from concurrent.futures import ThreadPoolExecutor
L = list(dict.fromkeys(list(otak.semua()) + [x[:2] for x in hadiah.semua()]))
with ThreadPoolExecutor(3) as P: H = list(P.map(lambda x: bool(server.suara(*x)['url']), L))
for x, ok in zip(L, H):
    if not ok: print('gagal:', *x)
print('REKAM', len(L), 'kalimat, gagal', H.count(False))
