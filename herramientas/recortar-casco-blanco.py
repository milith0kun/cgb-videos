"""Recorte de una persona con casco blanco ante pared blanca (sin modelo de IA, sin descargas).

    .venv/Scripts/python -I herramientas/recortar-casco-blanco.py contorno video.mp4 casco.npz
    .venv/Scripts/python -I herramientas/recortar-casco-blanco.py alfa video.mp4 casco.npz salida.mkv DESDE HASTA
    .venv/Scripts/python -I herramientas/recortar-casco-blanco.py ver video.mp4 casco.npz salida.jpg N1,N2,...

El cuerpo se separa por color frente a la pared estimada; el casco, por su borde más externo, trazado con
programación dinámica sobre rayos desde su centro y suavizado en el tiempo. Video vertical de 1440x2560.
"""
import sys, subprocess
import numpy as np, cv2
from scipy import ndimage as ndi
cv2.setNumThreads(1)
W, H, Y0, Y1 = 1440, 2560, 560, 2040
TH = np.radians(np.linspace(-228, 40, 322)); RR = np.arange(40, 262, dtype=np.float32)   # rayos y radios desde el centro del casco


def leer(v, a, b):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', v, '-vf', f'trim=start_frame={a}:end_frame={b},crop={W}:{Y1-Y0}:0:{Y0}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE, bufsize=W * 3 * (Y1 - Y0))
    while True:
        x = p.stdout.read(W * 3 * (Y1 - Y0))
        if len(x) < W * 3 * (Y1 - Y0): return
        yield np.frombuffer(x, np.uint8).reshape(Y1 - Y0, W, 3)


def logo(fr):
    """Centro del logo del casco: mancha oscura/cian aislada encima del pelo."""
    g = fr[:420, 380:1080].astype(np.float32); m = ((g.mean(-1) < 125) | (g[..., 0] - g[..., 2] > 45)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    n, lab, st, ce = cv2.connectedComponentsWithStats(m); mejor = None
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if 35 < w < 90 and 35 < h < 90 and a > 900 and (mejor is None or y < mejor[1]): mejor = (x + w / 2 + 380, y, h)
    return None if mejor is None else (mejor[0], mejor[1] + mejor[2] / 2)


MARCAS = [(552, 178, 614, 213)]   # rayas de la pared de esta toma (x0, y0, x1, y1 en la franja recortada)
GR = np.degrees(TH); LAM = np.linspace(.66, 1.16, 51)


def borde(g, c):
    """Fuerza del borde en coordenadas polares alrededor del centro; la piel (manos) no cuenta."""
    X = (c[0] + np.cos(TH)[:, None] * RR).astype(np.float32); Y = (c[1] + np.sin(TH)[:, None] * RR).astype(np.float32)
    v = cv2.remap(g, X, Y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); k = 3
    d = np.zeros(v.shape[:2], np.float32); d[:, k:-k] = np.abs(v[:, 2 * k:] - v[:, :-2 * k]).sum(-1)
    piel = cv2.dilate(((v[..., 2] - v[..., 0] > 34) & (v.mean(-1) > 60)).astype(np.uint8), np.ones((3, 15), np.uint8)); d[piel > 0] = 0
    for x0, y0, x1, y1 in MARCAS: d[(X > x0) & (X < x1) & (Y > y0) & (Y < y1)] = 0
    return v, cv2.GaussianBlur(d, (0, 0), sigmaX=.8, sigmaY=1.2)


def cupulas(Rs, Ds):
    """Guía por fotograma: lado derecho medido y su reflejo a la izquierda, con un ancho que se elige por Viterbi en el tiempo."""
    de = (GR > -90) & (GR < 4); iz = np.flatnonzero((GR > -181) & (GR <= -90)); x = (GR + 90) / 94; B = []
    for r in Rs:
        w = np.ones(de.sum()); A = np.vander(x[de], 5)
        for _ in range(10): k = np.linalg.lstsq(A * w[:, None], r[de] * w, rcond=None)[0]; w = 1 / (1 + ((r[de] - A @ k) / 4) ** 2)
        B.append(k)
    B = ndi.gaussian_filter1d(ndi.median_filter(B, (9, 1), mode='nearest'), 1.5, axis=0); E = np.zeros((len(Rs), len(LAM)))
    esp = np.array([np.vander(-x[iz], 5) @ k for k in B]); u = np.clip(-(GR[iz] + 90) / 60, 0, 1); u = u * u * (3 - 2 * u)
    for t, d in enumerate(Ds):
        fu = np.maximum.accumulate(d[:, ::-1], axis=1)[:, ::-1]; mx = ndi.maximum_filter1d(d, 7, axis=1); m = np.arange(len(iz)); z = (GR[iz] > -176) & (GR[iz] < -108)
        for l, lam in enumerate(LAM):
            q = np.clip(np.round(esp[t] * (1 + (lam - 1) * u) - RR[0]).astype(int), 0, len(RR) - 13)
            E[t, l] = (np.minimum(mx[iz, q], 24) - .9 * np.minimum(fu[iz, q + 11], 24))[z].mean()
    # el casco es rígido: su ancho en píxeles casi no cambia aunque gire la cabeza
    i0 = np.abs(GR + 178).argmin() - iz[0]; der = np.array([np.vander([85 / 94], 5) @ k for k in B])[:, 0]; ancho = der[:, None] + esp[:, i0, None] * LAM[None]
    pen = 1.1 * np.abs(LAM[:, None] - LAM[None]) / .01
    def viterbi(E):
        D = E.copy(); P = np.zeros(D.shape, int)
        for t in range(1, len(D)): q = D[t - 1][None] - pen; P[t] = q.argmax(1); D[t] = E[t] + q.max(1)
        l = D[-1].argmax(); L = [l]
        for t in range(len(D) - 1, 0, -1): l = P[t][l]; L.append(l)
        return L[::-1]
    L = viterbi(E); W0 = np.percentile(ancho[np.arange(len(L)), L], 60); L = viterbi(E - 1.6 * np.maximum(np.abs(ancho - W0) - 4, 0)); U = np.full((len(Rs), len(TH)), np.nan)
    for t, l in enumerate(L): U[t, iz] = esp[t] * (1 + (LAM[l] - 1) * u); U[t, de] = np.vander(x[de], 5) @ B[t]
    print('ancho del casco', W0.round(1))
    print('ancho izquierdo', LAM[min(L)].round(2), LAM[max(L)].round(2)); return ndi.gaussian_filter1d(U, 1.5, axis=0)


def contorno(g, c, guia=None):
    """g: franja superior suavizada. Radio del borde más externo por rayo y rayos válidos (sobre el ala, sin pelo)."""
    v, d = borde(g, c); n = len(RR); m = 60.
    fu = np.maximum.accumulate(d[:, ::-1], axis=1)[:, ::-1]; fu = np.pad(fu[:, 9:], ((0, 0), (0, 9)))
    cost = 1 - np.minimum(d, m) / m + 1.3 * np.clip(fu - 13, 0, 45) / 45
    if guia is not None:
        t = np.degrees(TH)[:, None]; an = np.where(t < -92, 4.5, 14.); cost = cost + np.nan_to_num(np.minimum(((RR[None] - guia[:, None]) / an) ** 2, 9) * .5)
    D = cost.copy(); P = np.zeros(D.shape, np.int16); Z = np.arange(-7, 8); pen = .055 * np.abs(Z) ** 1.0
    for j in range(1, len(D)):
        q = np.pad(D[j - 1], 7, constant_values=9e9); op = np.lib.stride_tricks.sliding_window_view(q, 15) + pen; P[j] = op.argmin(1) - 7; D[j] = cost[j] + op.min(1)
    i = int(D[-1].argmin()); r = np.zeros(len(D), int)
    for j in range(len(D) - 1, -1, -1): r[j] = i; i = i + P[j][i] if j else i
    den = v.mean(-1)[np.arange(len(D)), np.clip(r - 9, 0, n - 1)]; osc = den < 105; q = len(D); a = 0; b = q
    for j in range(int(q * .30), -1, -1):
        if osc[max(j - 2, 0):j + 1].all(): a = j + 1; break
    for j in range(int(q * .70), q):
        if osc[j:j + 3].all(): b = j; break
    return RR[r], a, b


def pared(f, k):
    s = cv2.resize(f, (W // 8, (Y1 - Y0) // 8), interpolation=cv2.INTER_AREA); k = (cv2.resize(k, (W // 8, (Y1 - Y0) // 8), interpolation=cv2.INTER_AREA) > .98).astype(np.float32)
    out = np.zeros_like(s); pes = np.zeros(k.shape + (1,), np.float32)
    for sg in (2.5, 7, 20, 70):
        n = cv2.GaussianBlur(s * k[..., None], (0, 0), sg); d = cv2.GaussianBlur(k, (0, 0), sg)[..., None]
        q = np.clip(d * 6, 0, 1) * (1 - pes); out += q * n / np.maximum(d, 1e-4); pes += q
    return cv2.resize(out / np.maximum(pes, 1e-4), (W, Y1 - Y0), interpolation=cv2.INTER_CUBIC)


el = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1,) * 2)
mayor = lambda s, r=.004: (lambda n, lab, st: np.r_[False, st[1:, 4] > st[1:, 4].max() * r][lab].astype(np.uint8))(*cv2.connectedComponentsWithStats(s, connectivity=8)[:3])


PA, PB = 1540, 2240      # filas del video en que se trazan los costados del pantalón


def talle(f, y0):
    """Centro y dobladillo del polo azul marino (filas relativas a f)."""
    navy = cv2.morphologyEx((f.mean(-1) < 70).astype(np.uint8), cv2.MORPH_OPEN, el(6)); navy[:y0] = 0; col = navy.sum(0) > 60
    if not col.any(): return np.nan, np.nan
    cx = int(np.flatnonzero(col).mean()); fil = np.flatnonzero(navy[:, max(cx - 120, 0):cx + 120].sum(1) > 120); return cx, fil[-1] if fil.size else np.nan


def costados(f, cx):
    """Camino de cada costado por programación dinámica. f empieza en el dobladillo.
    Izquierda: la sombra de la pared recibe el color de la tela; la delata que es más oscura. Derecha: cambio de color."""
    g = cv2.GaussianBlur(f, (0, 0), 2.); lab = cv2.cvtColor((g / 255).astype(np.float32), cv2.COLOR_BGR2LAB); lab = cv2.GaussianBlur(lab, (1, 9), 0); l, bb = lab[..., 0], lab[..., 2]
    t = lab[:, cx - 60:cx + 60].reshape(-1, 3); med = np.median(t, axis=0); sal = []
    for sg, a, b in ((-1, 120, 330), (1, 120, 300)):
        xs = np.clip(cx + sg * np.arange(a, b), 10, W - 11); k = 6; de = lambda z: z[:, xs - sg * k] - z[:, xs + sg * k]
        if sg < 0:
            e = np.clip(de(l), 0, 9) / 9 * .75 + np.clip(de(bb), 0, 3) / 3 * .45; claro = np.clip((l[:, xs] - 47) / 5, 0, 1) * np.clip((bb[:, xs] - 10.3) / 1.5, 0, 1); osc = np.clip((47 - l[:, xs]) / 3, 0, 1) * np.clip((10.6 - bb[:, xs]) / 1.5, 0, 1)
            fuera = np.cumsum(claro[:, ::-1], 1)[:, ::-1] / 22; dentro = np.cumsum(osc, 1) / 14
        else:
            ab = bb + .1 * l; e = np.clip(de(ab), 0, 9) / 9; m0 = med[2] + .1 * med[0]
            fuera = np.cumsum(np.clip(ab[:, xs] - m0 + 7, 0, 7)[:, ::-1], 1)[:, ::-1] / 420; dentro = np.cumsum(np.clip((med[2] - 5 - bb[:, xs]) / 4, 0, 1), 1) / 26
        e = cv2.GaussianBlur(e.astype(np.float32), (0, 0), sigmaX=1.2, sigmaY=8); c = 1 - e + np.minimum(fuera, 1.2) + np.minimum(dentro, 1.2); D = c.copy(); P = np.zeros(D.shape, int); n = D.shape[1]
        for j in range(1, len(D)):
            op = np.stack([np.pad(D[j - 1], (2, 2), constant_values=9e9)[2 + z:n + 2 + z] + .22 * abs(z) for z in (-2, -1, 0, 1, 2)]); P[j] = op.argmin(0) - 2; D[j] = c[j] + op.min(0)
        i = D[-1].argmin(); q = np.zeros(len(D))
        for j in range(len(D) - 1, -1, -1): q[j] = xs[i]; i = i + P[j][i] if j else i
        sal.append(ndi.gaussian_filter1d(ndi.median_filter(q, 25, mode='nearest'), 9))
    return sal


def pantalon(f, s, esp, yh, lim):
    """Aplica los costados ya trazados: lim = x izquierda y derecha por fila desde yh-6."""
    h = len(f); y0 = yh - 6; out = s.copy()
    # sobre el dobladillo (donde manda el polo) los costados siguen la recta de las primeras filas de tela
    k = 100; ya = y0 - k; L = []
    for q in lim:
        c = np.polyfit(np.arange(14, 80), q[14:80], 1); q = q.copy(); q[:14] = np.polyval(c, np.arange(14)); L.append(ndi.gaussian_filter1d(np.r_[np.polyval(c, np.arange(-k, 0)), q], 4))
    X = np.arange(W)[None]; piel = cv2.morphologyEx(((esp[ya:] > .40) & (f[ya:, :, 2] > 70) & (f[ya:, :, 2] > f[ya:, :, 0] + 34)).astype(np.uint8), cv2.MORPH_OPEN, el(5))
    # la tela nace en la esquina del dobladillo: por encima de ella, fuera del polo no hay pantalón
    z = cv2.morphologyEx((f[yh - 90:yh + 12].mean(-1) < 62).astype(np.uint8), cv2.MORPH_OPEN, el(4)); z = mayor(z, .5); Y = np.arange(ya, h)
    for k2, sg in ((0, 1), (1, -1)):
        e = [np.flatnonzero(t)[0 if sg > 0 else -1] for t in z[8:34] if t.any()]
        if not e: continue
        x0 = int(np.median(e)); fr2 = np.sort([x0 + sg * 8, x0 + sg * 30]); t = np.flatnonzero(z[:, fr2[0]:fr2[1]].sum(1) > 8)
        if not t.size: continue
        yc = yh - 90 + t[-1]; w = np.clip((Y - yc + 4) / 46, 0, 1); w = np.sin(w * np.pi / 2); esq = x0 + sg * 5; q = L[k2]
        L[k2] = np.where(Y < yc - 4, x0 + sg * 40, np.where(sg * (q - esq) < 0, esq + (q - esq) * w, q))
    lados = np.clip((X - L[0][:, None]) / 2.6, 0, 1) * np.clip((L[1][:, None] - X) / 2.6, 0, 1); polo = f[ya:].mean(-1) < 62
    dentro = (lados > .5) | (piel > 0) | (polo & (np.arange(len(lados))[:, None] < k + 16)); out[ya:] = np.where(dentro, out[ya:] | (np.arange(len(lados))[:, None] > k), 0)
    return mayor(out, .003), ya, lados.astype(np.float32), piel


def ala(fr, v, k2=None):
    """Borde inferior del ala, y(x) relativo al logo: donde el blanco pasa a pelo o piel. Bajo esa línea ya no manda el casco."""
    x0, y0 = int(v[0]), int(v[1]); q = fr[y0 + 58:y0 + 215, x0 - 125:x0 + 126].astype(np.float32); m = (q.mean(-1) < 118) | (q.max(-1) - q.min(-1) > 40)
    run = ndi.minimum_filter1d(m.astype(np.uint8), 15, axis=0, origin=-7); hay = run.any(0); y = run.argmax(0) + 58.; x = np.arange(-125, 126.); ok = hay & (y > 60)
    if ok.sum() < 60: return [np.nan] * 3
    z = y - (0 if k2 is None else k2 * x * x); g = 2 if k2 is None else 1
    for _ in range(6):
        c = np.polyfit(x[ok], z[ok], g); e = np.abs(z - np.polyval(c, x)); ok = hay & (e < max(2.5, 1.8 * np.median(e[ok])))
        if ok.sum() < 40: return [np.nan] * 3
    return list(c) if g == 2 else [k2, *c]


def alfa(fr, v, pol, co, cos, yh):
    f = fr.astype(np.float32); h = Y1 - Y0
    # casco: polígono suave, cerrado por debajo dentro del pelo
    cas = np.zeros((h, W), np.uint8); q = np.r_[pol, [(pol[-1][0] - 40, pol[-1][1] + 12), (pol[0][0] + 40, pol[0][1] + 12)]]
    cv2.fillPoly(cas, [np.round(q * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); cas = cv2.GaussianBlur(cas.astype(np.float32) / 255, (0, 0), 1.1)
    linea = np.polyval(co, np.clip(np.arange(W) - v[0], -190, 190))[None] + v[1]; bajo = np.clip((linea + 5 - np.arange(h)[:, None]) / 3, 0, 1).astype(np.float32); cas = cas * bajo
    hs = f.max(-1) - f.min(-1); mm = f.mean(-1)
    ini = ((mm < 95) | (hs > 30) | (cas > .3)).astype(np.uint8); ini = cv2.dilate(mayor(cv2.morphologyEx(ini, cv2.MORPH_CLOSE, el(7)), .02), el(16))
    # bajo el dobladillo del polo la sombra se parece a la tela: toda esa franja queda fuera de la pared estimada
    cx = int(cos[60].mean()); lim = [np.r_[cos[:, k], np.full(400, cos[-1, k])][max(yh - 6 - (PA - Y0), 0):][:h - yh + 6] for k in (0, 1)]
    ini[yh - 25:, max(cx - 330, 0):cx + 300] = 1
    B = pared(f, 1 - ini.astype(np.float32)); c = f / np.maximum(B, 1); mc = c.mean(-1)
    esp = cv2.GaussianBlur((c.max(-1) - c.min(-1)) / np.maximum(mc, .12), (0, 0), 1.1)
    yy = np.arange(h)[:, None]; codo = np.clip((yy - v[1] - 330) / 40, 0, 1) * (yy < yh - 95)   # junto a los codos la sombra recibe luz de la piel
    # franja de los codos: la pared en sombra llega a gris medio; tela solo si es de verdad oscura
    fra = (yy > v[1] + 430) & (yy < yh - 12); fs = cv2.GaussianBlur(f, (0, 0), 1.5); gris = fra & (esp < .29) & (mm > 34) & (fs[..., 2] > fs[..., 0] - 1)   # la tela azul marino tira a azul; la sombra, a gris cálido
    duro = (esp > .20 + .11 * codo) | ((mc < .45) & ~(gris & (mm > 46))); s = mayor(cv2.morphologyEx(duro.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)))
    s = cv2.morphologyEx(s, cv2.MORPH_CLOSE, el(3)); s |= (cas > .5)
    if yh < h - 60: s, ya, lados, bra = pantalon(f, s, esp, yh, lim)
    # huecos interiores: se tapan salvo los de pared (entre brazo y cuerpo, rizos)
    n, lab, st, _ = cv2.connectedComponentsWithStats(1 - s, connectivity=4); xc = v[0]
    cuerpo = (np.arange(h)[:, None] > v[1] + 330) & (np.arange(h)[:, None] < yh) & (np.abs(np.arange(W)[None] - xc) < 190)
    chico = st[:, 4] < 40; chico[0] = False; s |= chico[lab].astype(np.uint8)
    for i in np.flatnonzero((st[:, 4] >= 40) & (st[:, 4] < 26000)):
        if i == 0: continue
        x, y, w, q, ar = st[i]; x0, y0, x1, y1 = max(x - 9, 0), max(y - 9, 0), x + w + 9, y + q + 9; z = lab[y0:y1, x0:x1] == i; v2 = s[y0:y1, x0:x1]
        if y > v[1] + 270 and y + q < v[1] + 615 and x > xc - 40:   # logo del polo: rodeado solo de tela oscura
            an = (cv2.dilate(z.astype(np.uint8), el(6)) > 0) & ~z; g = f[y0:y1, x0:x1][an]
            if (g.mean(-1) < 85).mean() > (.8 if ar > 2500 else .45) and (g[:, 0] - g[:, 2]).mean() > 0: v2[z] = 1; continue
        if ar < 9000 and y < v[1] + 110 and abs(x + w / 2 - xc) < 110: v2[z] = 1
    # pared que asoma entre los rizos: clara, sin color y rodeada de pelo oscuro rojizo
    cl = ((esp < .16) & (mc > .62) & (cas < .02) & (yy > v[1] + 60) & (yy < v[1] + 420)).astype(np.uint8) * s; n, lab, st, _ = cv2.connectedComponentsWithStats(cl, connectivity=8)
    for i in range(1, n):
        x, y, w, q, ar = st[i]
        if ar < 6: continue
        x0, y0, x1, y1 = max(x - 7, 0), max(y - 7, 0), x + w + 7, y + q + 7; z = (lab[y0:y1, x0:x1] == i).astype(np.uint8); an = (cv2.dilate(z, el(5)) > 0) & (z == 0); g = f[y0:y1, x0:x1][an]
        if (g.mean(-1) < 105).mean() > .6 and (g[:, 2] - g[:, 0]).mean() > -3: s[y0:y1, x0:x1][z > 0] = 0
    core = cv2.erode(s, el(5)); fuera = cv2.dilate(s, el(9)); 
    c2 = cv2.resize(core.astype(np.float32), (W // 4, h // 4), interpolation=cv2.INTER_AREA); f2 = cv2.resize(f, (W // 4, h // 4), interpolation=cv2.INTER_AREA)
    num = np.zeros_like(f2); pes = np.zeros(c2.shape + (1,), np.float32)
    for sg in (1.5, 5, 16):
        a = cv2.GaussianBlur(f2 * c2[..., None], (0, 0), sg); d = cv2.GaussianBlur(c2, (0, 0), sg)[..., None]; w = np.clip(d * 5, 0, 1) * (1 - pes); num += w * a / np.maximum(d, 1e-4); pes += w
    F = cv2.resize(num / np.maximum(pes, 1e-4), (W, h), interpolation=cv2.INTER_LINEAR)
    # junto al pantalón la pared está en sombra: allí el fondo es el color real de al lado, no el estimado
    l2 = cv2.resize(1 - cv2.dilate(s, el(3)).astype(np.float32), (W // 4, h // 4), interpolation=cv2.INTER_AREA); l2 = np.where(l2 > .9, l2, 0).astype(np.float32); num = np.zeros_like(f2); pes = np.zeros(l2.shape + (1,), np.float32)
    for sg in (1.5, 4):
        q = cv2.GaussianBlur(f2 * l2[..., None], (0, 0), sg); d = cv2.GaussianBlur(l2, (0, 0), sg)[..., None]; w = np.clip(d * 8, 0, 1) * (1 - pes); num += w * q / np.maximum(d, 1e-4); pes += w
    kb = cv2.resize(pes[..., 0], (W, h))[..., None] * np.clip((yy - yh + 14) / 8, 0, 1)[..., None]; L = cv2.resize(num / np.maximum(pes, 1e-4), (W, h)); B = (B * (1 - kb) + L * kb).astype(np.float32)
    d = F - B; dd = (d * d).sum(-1); am = np.clip((((f - B) * d).sum(-1) / np.maximum(dd, 1) - .36) / .58, 0, 1)
    am = np.where(dd < 900, cv2.GaussianBlur(s.astype(np.float32), (0, 0), 1.5), am)
    # borde del antebrazo: la piel se mide por su color, no por su brillo, para que salga liso
    pb = cv2.morphologyEx(((esp > .34) & (f[..., 2] > f[..., 0] + 22) & (mm > 60)).astype(np.uint8), cv2.MORPH_OPEN, el(6)); jp = (cv2.dilate(pb, el(10)) > 0) & fra & (mm > 58)
    am = np.where(gris & ~jp, np.minimum(am, np.clip((58 - mm) / 26, 0, 1)), am); am = np.where(jp, np.clip((cv2.GaussianBlur(esp, (0, 0), 1.6) - .19) / .17, 0, 1), am)
    core = np.where(jp & (cv2.erode(pb, el(3)) == 0), 0, core); fuera = np.maximum(fuera, jp.astype(np.uint8))
    a = np.where(core > 0, 1., np.where(fuera > 0, am, 0)).astype(np.float32)
    a = a * cv2.GaussianBlur(cv2.dilate(mayor((a > .35).astype(np.uint8), .002), el(4)).astype(np.float32), (0, 0), 1)   # sin motas sueltas
    # costados del pantalón: borde trazado y suave, no estimado por color; los brazos que cuelgan conservan el suyo
    if yh < h - 60:
        jb = cv2.GaussianBlur(cv2.dilate(bra, el(5)).astype(np.float32), (0, 0), 1.5); yr = np.arange(len(lados))[:, None]; q = a[ya:]
        tela = np.where(yr > 118, lados, np.maximum(lados, np.clip((78 - mm[ya:]) / 30, 0, 1) * q)); piel_a = np.clip((cv2.GaussianBlur(esp[ya:], (0, 0), 1.2) - .24) / .16, 0, 1) * jb; piel_a = np.where(yr < 80, q * jb, piel_a)
        a[ya:] = np.where(yr < 6, q, np.maximum(tela, piel_a)).astype(np.float32)
    # en la zona del casco manda su contorno; el pelo que sale por debajo conserva su propio borde
    zc = np.zeros((h, W), np.float32); yb = int(linea.max()); zc = np.clip((linea - 1 - np.arange(h)[:, None]) / 5, 0, 1).astype(np.float32)
    piel = cv2.morphologyEx(((esp > .26) & (f[..., 2] > f[..., 0] + 24) & (f[..., 2] > f[..., 1] + 10) & (mm > 70)).astype(np.uint8), cv2.MORPH_OPEN, el(5)); piel[yb - 20:] &= piel[yb - 20:]
    manos = cv2.dilate(cv2.morphologyEx(piel, cv2.MORPH_CLOSE, el(12)), el(9)).astype(np.float32)   # manos levantadas junto al casco
    zz = zc * (1 - manos); a = np.maximum(a * (1 - zz), cas); a = cv2.GaussianBlur(a, (0, 0), .7)
    aa = np.maximum(a, .3)[..., None]; C = np.where(((a > .01) & (a < .985))[..., None], (f - (1 - aa) * B) / aa, f)
    m = np.clip((a - .25) / .55, 0, 1)[..., None]; C = C * m + F * (1 - m)
    kc = np.clip(cas * zc, 0, 1)[..., None]; er = cv2.erode(cas, el(3))[..., None]; G = cv2.GaussianBlur(f * er, (0, 0), 4) / np.maximum(cv2.GaussianBlur(er[..., 0], (0, 0), 4)[..., None], 1e-3)
    C = C * (1 - kc) + (f * er + G * (1 - er)) * kc
    return a, np.clip(C, 0, 255), B


def color(C, B):
    """Balance por la pared, más luz y color vivo; protege la piel y el blanco del casco."""
    wb = np.array([226, 226, 226], np.float32) / np.median(B[60:500, 60:300].reshape(-1, 3), axis=0); x = np.clip(C * wb / 255, 0, 1) ** .87
    x = x - .05 * np.sin(x * 2 * np.pi); Y = (x @ np.array([.0722, .7152, .2126], np.float32))[..., None]; sat = x.max(-1, keepdims=True) - x.min(-1, keepdims=True)
    x = Y + (x - Y) * (1 + .24 * np.clip(sat / .10, 0, 1) * (1 - .5 * sat)); return np.clip(x * np.array([1.05, 1, 1.0], np.float32) * 255, 0, 255)


def main():
    m, v = sys.argv[1:3]
    if m == 'contorno':     # toda la toma de una vez
        G = []; c = []
        for fr in leer(v, 0, 10 ** 6): c.append(logo(fr) or (np.nan, np.nan)); G.append(cv2.GaussianBlur(fr[:520], (0, 0), 1.3))
        c = np.array(c); i = np.arange(len(c)); lleno = lambda: np.c_[[np.interp(i, i[~np.isnan(c[:, k])], c[~np.isnan(c[:, k]), k]) for k in (0, 1)]].T
        for _ in range(2): c[np.hypot(*(c - ndi.median_filter(lleno(), (31, 1), mode='nearest')).T) > 60] = np.nan
        lg = lleno(); ce = lg + (0, 6)
        for _ in range(2):      # el centro se corrige con el propio contorno: el logo se desplaza al girar la cabeza
            K = [contorno(g.astype(np.float32), q) for g, q in zip(G, ce)]; med = []
            for (r, a, b), q in zip(K, ce): x = q[0] + np.cos(TH[a:b]) * r[a:b]; med.append((np.percentile(x, 4) + np.percentile(x, 96)) / 2)
            ce = np.c_[ndi.gaussian_filter1d(ndi.median_filter(med, 7), 1.5), ndi.gaussian_filter1d(ndi.median_filter(lg[:, 1] + 6, 5), 1.2)]
        K = [contorno(g.astype(np.float32), q) for g, q in zip(G, ce)]
        U = cupulas([k[0].astype(float) for k in K], [borde(g.astype(np.float32), q)[1] for g, q in zip(G, ce)])
        K = [contorno(g.astype(np.float32), q, u) for g, q, u in zip(G, ce, U)]
        R = np.array([k[0] for k in K]).astype(float); m = (GR > -178) & (GR < -98); R[:, m] = np.clip(R[:, m], U[:, m] - 6, U[:, m] + 6); L = np.array([k[1:] for k in K], float)
        S = ndi.gaussian_filter1d(ndi.median_filter(R, (5, 5), mode='nearest'), 1.0, axis=0); S = ndi.gaussian_filter1d(S, 1.5, axis=1); L = ndi.median_filter(L, (7, 1), mode='nearest')
        print(v, len(R), 'temblor px', np.abs(np.diff(R, axis=0)).mean().round(2), np.abs(np.diff(S, axis=0)).mean().round(2))
        np.savez(sys.argv[3], P=ce[:, None] + S[..., None] * np.c_[np.cos(TH), np.sin(TH)][None], L=L.astype(int), c=lg)
    elif m == 'costados':  # costados del pantalón en toda la toma, suavizados en el tiempo; se añaden al .npz
        global Y0, Y1; Y0, Y1 = 1100, PB; Z = dict(np.load(sys.argv[3])); fs = [fr.copy() for fr in leer(v, 0, 10 ** 6)]; i = np.arange(len(fs))
        T = np.array([talle(f, 250) for f in fs], float); lle = lambda q, n: ndi.gaussian_filter1d(ndi.median_filter(np.interp(i, i[~np.isnan(q)], q[~np.isnan(q)]), n, mode='nearest'), 1.2)
        cx, yh = lle(T[:, 0], 15), lle(T[:, 1], 7); S = np.zeros((len(fs), PB - PA, 2), np.float32)
        for n, f in enumerate(fs):
            y = int(yh[n]) - 6; q = costados(f[y:].astype(np.float32), int(cx[n])); k = PB - PA - len(q[0])
            for z in (0, 1): c = np.polyfit(np.arange(14, 80), q[z][14:80], 1); w = q[z].copy(); w[:14] = np.polyval(c, np.arange(14)); S[n, :, z] = np.r_[np.polyval(c, np.arange(-k, 0)), w] if k >= 0 else w[-k:]
        Z['S'] = ndi.gaussian_filter1d(ndi.median_filter(S, (7, 1, 1), mode='nearest'), 1.3, axis=0); Z['H'] = yh + Y0; np.savez(sys.argv[3], **Z)
        print(v, 'dobladillo', Z['H'].min().round(), Z['H'].max().round(), 'corrección media', np.abs(S - Z['S']).mean((0, 1)).round(1), 'máx', np.abs(S - Z['S']).mean(1).max(0).round())
    elif m == 'ala':       # línea inferior del ala en cada fotograma; se añade al .npz
        Z = dict(np.load(sys.argv[3])); fs = [fr[:460].copy() for fr in leer(v, 0, 10 ** 6)]; k = np.nanmedian([ala(f, c)[0] for f, c in zip(fs, Z['c'])])
        A = np.array([ala(f, c, k) for f, c in zip(fs, Z['c'])]); i = np.arange(len(A))
        for j in (1, 2): q = ~np.isnan(A[:, j]); A[:, j] = ndi.gaussian_filter1d(ndi.median_filter(np.interp(i, i[q], A[q, j]), 9, mode='nearest'), 1.2)
        A[:, 0] = k; Z['A'] = A; np.savez(sys.argv[3], **Z); print(v, 'curva', k.round(5), 'inclinación', A[:, 1].min().round(2), A[:, 1].max().round(2), 'altura', A[:, 2].min().round(), A[:, 2].max().round())
    elif m == 'ver':       # hoja con el contorno final dibujado
        Z = np.load(sys.argv[3]); N = list(map(int, sys.argv[5].split(','))); o = []
        for i, fr in enumerate(leer(v, 0, N[-1] + 1)):
            if i in N: z = fr[60:420, 480:960].copy(); cv2.polylines(z, [np.round((Z['P'][i][Z['L'][i][0]:Z['L'][i][1]] - (480, 60)) * 16).astype(np.int32)], False, (0, 0, 255), 1, cv2.LINE_AA, 4); o.append(z)
        cv2.imwrite(sys.argv[4], np.vstack([np.hstack(o[k:k + 6]) for k in range(0, len(o) - len(o) % 6, 6)]))
    elif m == 'alfa':
        dy = 180; Y0 -= dy; Y1 = Y0 + 1850          # más aire arriba: las manos suben por encima del casco
        a, b = map(int, sys.argv[5:7]); Z = np.load(sys.argv[3]); K, cc = [p[a:b] for p, (a, b) in zip(Z['P'], Z['L'])], Z['c']
        e = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{Y1-Y0}', '-r', '30', '-i', '-', '-c:v', 'ffv1', '-pix_fmt', 'bgra', sys.argv[4]], stdin=subprocess.PIPE)
        for i, fr in enumerate(leer(v, a, b)):
            A, C, B = alfa(fr, cc[a + i] + (0, dy), K[a + i] + (0, dy), Z['A'][a + i], Z['S'][a + i], int(round(Z['H'][a + i])) - Y0); e.stdin.write(np.dstack([color(C, B), A * 255]).round().astype(np.uint8).tobytes())
        e.stdin.close(); e.wait()


main()
