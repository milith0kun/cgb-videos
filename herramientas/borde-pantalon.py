"""Traza el borde izquierdo real del pantalón (pared con sombra del mismo tono) para recortar-pared-ia.py.

    .venv/Scripts/python -I herramientas/borde-pantalon.py video_1440x2560.mp4 borde.npz [--prueba N1,N2 salida.jpg]

Por fotograma: esquina izquierda del polo (ancla) + camino de máxima transición sombra→tela por programación dinámica,
en una banda estrecha bajo el ancla. Después suaviza en el tiempo respecto del ancla.
"""
import sys, subprocess
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cv2
from scipy import ndimage as ndi
cv2.setNumThreads(1)
W, H, Y0, Y1 = 1440, 2560, 1300, 2200
N, IZ, DE = 440, 80, 70   # filas bajo el ancla; banda a izquierda y derecha del ancla


def ancla(f):
    b, g, r = [f[..., i].astype(np.float32) for i in range(3)]
    navy = ((b > r + 6) & (f.mean(-1) < 85)).astype(np.uint8)
    navy = cv2.morphologyEx(navy, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
    navy = cv2.morphologyEx(navy, cv2.MORPH_CLOSE, np.ones((25, 25), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(navy)
    m = lab == 1 + st[1:, 4].argmax()
    yb = np.flatnonzero(m.sum(1) > 150)[-1]          # punto más bajo del polo
    tira = m[max(0, yb - 130):yb + 1]
    x0 = np.flatnonzero(tira.sum(0) > 12)[0]         # costado izquierdo junto al dobladillo
    ys = np.flatnonzero(m[:, x0 + 14:x0 + 34].any(1))[-1]
    x0 = np.flatnonzero(m[max(0, ys - 26):ys - 8].any(0))[0]   # esquina del dobladillo, sin contar pliegues del polo
    ys = np.flatnonzero(m[:, x0 + 10:x0 + 30].any(1))[-1]
    return x0, ys


def camino(f, x0, ys):
    y = min(ys + 4, f.shape[0] - N - 1); x = x0 - IZ
    c = cv2.GaussianBlur(f, (0, 0), 2.0).astype(np.float32)[y:y + N, x - 12:x0 + DE + 12]
    L = c @ np.array([.2, .4, .4], np.float32)
    k = 7
    d = np.zeros_like(L); d[:, k:-k] = L[:, 2 * k:] - L[:, :-2 * k]      # sombra oscura → tela clara
    d = cv2.GaussianBlur(d, (0, 0), sigmaX=1.5, sigmaY=9)[:, 12:-12]
    e = np.clip(d, 0, 34) / 34
    xx = np.arange(e.shape[1], dtype=np.float32)
    # forma natural: sale de la esquina del polo, abre en la cadera y baja casi recta; se desplaza si ella se inclina
    guia = np.interp(np.arange(N), [0, 45, 95, 200, 330, N], [8, -10, -22, -22, -17, -12])
    mejor = None
    for desp in (-8, 0, 10, 20, 30, 40):
        z = (xx[None] - IZ - guia[:, None] - desp) / 13
        cost = 1 - e + .22 * z * z
        D = cost.copy(); P = np.zeros(D.shape, np.int16); pas = np.arange(-2, 3); pen = np.array([.8, .25, 0, .25, .8])
        M = D.shape[1]
        for j in range(1, len(D)):
            op = np.full((5, M), 1e9)
            for i, q in enumerate(pas):
                a, b = max(0, -q), min(M, M - q); op[i, a:b] = D[j - 1, a + q:b + q] + pen[i]
            o = op.argmin(0); P[j] = pas[o]; D[j] += op[o, np.arange(M)]
        v = D[-1].min() + abs(desp) * .35
        if mejor is None or v < mejor[0]: mejor = (v, D, P)
    _, D, P = mejor
    p = np.zeros(len(D)); p[-1] = D[-1].argmin()
    for j in range(len(D) - 1, 0, -1): p[j - 1] = p[j] + P[j, int(p[j])]
    return ndi.gaussian_filter1d(p, 14, mode='nearest') - IZ


def recorre(v, fn, pr=(), cuadros=None):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', v, '-vf', f'crop={W}:{Y1-Y0}:0:{Y0}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    sz = W * (Y1 - Y0) * 3; R = []
    with ThreadPoolExecutor(5) as ex:
        while True:
            L = []
            while len(L) < 20 and len(b := p.stdout.read(sz)) == sz: L.append(b)
            for i, b in enumerate(L):
                if len(R) + i in pr: cuadros[len(R) + i] = b
            R += ex.map(lambda t: fn(np.frombuffer(t[1], np.uint8).reshape(Y1 - Y0, W, 3), t[0]), enumerate(L, len(R)))
            if len(L) < 20: return R


def segura(f, n):
    try: return ancla(f)
    except IndexError: return np.nan, np.nan


def main():
    v, sal = sys.argv[1:3]
    pr = [int(t) for t in sys.argv[4].split(',')] if '--prueba' in sys.argv else []; cuadros = {}
    A = np.array(recorre(v, segura), float)
    # un brazo sobre el polo parte la mancha y mueve el ancla: esos fotogramas se interpolan con los vecinos fiables
    t = np.arange(len(A)); ok = ~np.isnan(A[:, 0])
    A = np.stack([np.interp(t, t[ok], A[ok, i]) for i in (0, 1)], 1)
    med = ndi.median_filter(A, (61, 1), mode='nearest')
    ok &= (np.abs(A[:, 0] - med[:, 0]) < 55) & (np.abs(A[:, 1] - med[:, 1]) < 42)
    print('ancla interpolada en', t[~ok].tolist())
    x, y = [ndi.gaussian_filter1d(ndi.median_filter(np.interp(t, t[ok], A[ok, i]), 5, mode='nearest'), 1.0) for i in (0, 1)]
    rel = np.array(recorre(v, lambda f, n: camino(f, int(round(x[n])), int(round(y[n]))), pr, cuadros))
    rel += np.round(x)[:, None] - x[:, None]
    rel = ndi.gaussian_filter1d(ndi.median_filter(rel, (11, 1), mode='nearest'), 2.0, axis=0); c = rel + x[:, None]
    np.savez(sal, ancla=x, dobladillo=y + Y0, borde=c)
    T = []
    for n in pr:
        f = np.frombuffer(cuadros[n], np.uint8).reshape(Y1 - Y0, W, 3).copy()
        for j in range(N):
            yy = int(y[n]) + 4 + j; xx = int(c[n, j])
            if yy < len(f): f[yy, xx - 1:xx + 1] = (0, 0, 255)
        cv2.circle(f, (int(x[n]), int(y[n])), 6, (0, 255, 0), 2); T.append(f[150:850, int(x[n]) - 150:int(x[n]) + 330])
    if T: cv2.imwrite(sys.argv[5], np.hstack(T))
    print(len(c), 'fotogramas · salto máximo entre cuadros', np.abs(np.diff(c - x[:, None], axis=0)).max().round(1))


main()
