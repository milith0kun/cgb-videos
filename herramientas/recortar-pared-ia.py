"""Recorte de una persona ante una pared lisa: máscara gruesa del modelo local (hyperframes remove-background) +
matting de borde con la pared real estimada en cada fotograma, luz de fondo en el contorno y color vivo.

    .venv/Scripts/python -I herramientas/recortar-pared-ia.py video.mp4 mascara.webm salida.webm
        [--desde N --hasta M] [--luz r,g,b,r,g,b,fuerza] [--borde borde.npz] [--fotograma N salida.png]

El video y la máscara tienen los mismos fotogramas. Sin servicios de pago.
"""
import argparse, subprocess
import numpy as np, cv2
from scipy import ndimage as ndi
cv2.setNumThreads(1)
Y0, Y1 = 240, 2112  # franja con persona visible en los encuadres (de 2560); fuera queda transparente


def lector(cmd, sz):
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=sz)
    while True:
        b = p.stdout.read(sz)
        if len(b) < sz: return
        yield np.frombuffer(b, np.uint8)


def pared(fr, m):
    """Pared sin persona: relleno por promedio normalizado multiescala (rápido y suave)."""
    H, W = fr.shape[:2]; w, h = W // 8, H // 8
    s = cv2.resize(fr, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)
    k = 1 - cv2.dilate(cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA), np.ones((5, 5)))
    k = (k > .98).astype(np.float32); k[int(h * .975):] = 0
    out = np.zeros_like(s); pes = np.zeros((h, w, 1), np.float32)
    for sg in (3, 9, 27, 80):
        n = cv2.GaussianBlur(s * k[..., None], (0, 0), sg); d = cv2.GaussianBlur(k, (0, 0), sg)[..., None]
        q = np.clip(d * 6, 0, 1) * (1 - pes); out += q * n / np.maximum(d, 1e-4); pes += q
    return cv2.resize(out / np.maximum(pes, 1e-4), (W, H), interpolation=cv2.INTER_CUBIC)


def alfa(fr, gruesa, borde=None):
    H, W = fr.shape[:2]; f = fr.astype(np.float32); u = W / 1440.
    g = cv2.resize(gruesa, (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32) / 255
    B = pared(fr, np.clip(g, 0, 1))
    # razón persona/pared: una sombra baja los tres canales por igual; piel, pantalón y cuello cambian el color
    c = f / np.maximum(B, 1); mc = c.mean(-1); esp = (c.max(-1) - c.min(-1)) / np.maximum(mc, .12)
    esp = cv2.GaussianBlur(esp, (0, 0), 1.0 * u)
    duro = np.maximum(np.clip((esp - .19) / .09, 0, 1), np.clip((.38 - mc) / .10, 0, 1))
    if borde is not None:
        # brazos junto al cuerpo: la sombra rebotada llega a .27 de color y la piel empieza en .36
        y1 = int(1180 * u) - Y0; est = np.maximum(np.clip((esp - .285) / .06, 0, 1), np.clip((.30 - mc) / .08, 0, 1))
        w = np.clip((np.arange(H) - y1) / (80 * u), 0, 1)[:, None] * (np.arange(W)[None] < borde[1][0] + 200 * u); duro = duro * (1 - w) + est * w   # solo el lado con sombra
    # debajo del cinturón la sombra toma el tono del pantalón: ahí decide el brillo y se alisa el contorno
    azul = (f[..., 0] > f[..., 2] + 8) & (mc < .30) & (g > .6)
    filas = np.where(azul.sum(1) > 200 * u)[0]
    yb = int(filas[-1] - 30 * u) if filas.size else int(.65 * H)
    if borde is not None: yb = int(np.clip(borde[0], 0, H - 60))   # trazo de borde-pantalon.py
    R = cv2.GaussianBlur(f[yb:, :, 2], (0, 0), 2 * u); gg = g[yb:] > .8
    med = np.median(R[gg]) if gg.any() else 160
    pan = ((R > .77 * med) & (esp[yb:] > .20) & (esp[yb:] < .42) & (g[yb:] > .25)).astype(np.uint8)
    pan = cv2.morphologyEx(pan, cv2.MORPH_OPEN, np.ones((int(9 * u) | 1,) * 2, np.uint8))
    pan = cv2.morphologyEx(pan, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(41 * u) | 1,) * 2), borderType=cv2.BORDER_REPLICATE)
    izq = np.full(pan.shape[0], np.nan); der = izq.copy()
    for j in range(0, pan.shape[0]):
        x = np.flatnonzero(pan[j])
        if x.size > 200 * u: izq[j], der[j] = x[0], x[-1]
    ok = ~np.isnan(izq); iz = None
    if ok.sum() > 50:
        jj = np.arange(len(izq)); suave = lambda v: ndi.gaussian_filter1d(ndi.median_filter(np.interp(jj, jj[ok], v[ok]), int(121 * u) | 1, mode='nearest'), 26 * u)
        iz, de = suave(izq), suave(der)
        if borde is not None: iz = np.interp(jj + yb, borde[0] + np.arange(len(borde[1])), borde[1]) - 3
        xx = np.arange(W)[None]
        lleno = (xx >= iz[:, None] + 2) & (xx <= de[:, None] - 1)
        if borde is not None: lleno &= ~((xx > de[:, None] - 60 * u) & (esp[yb:] < .15) & (mc[yb:] > .6))   # pared clara junto al bolsillo derecho
        if borde is not None: lleno |= (esp[yb:] > .18) & (R > 60) & (g[yb:] > .6) & (xx > (iz + de)[:, None] / 2)   # a la derecha la pared está iluminada: basta el color
        piel = np.clip((esp[yb:] - .36) / .06, 0, 1) * (R > 60); neg = np.clip((.24 - mc[yb:]) / .06, 0, 1) * (np.arange(len(izq)) < 95 * u)[:, None]
        duro[yb:] = np.maximum(np.maximum(lleno, piel), neg)
        g = g.copy(); g[yb:] = np.where(lleno, 1, np.minimum(g[yb:], .55))
    cerca = cv2.dilate((g > .35).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(70 * u) | 1,) * 2))
    gq = cv2.resize(g, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    dentro = cv2.erode((gq > .6).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(37 * u) | 1,) * 2))
    dentro = cv2.resize(dentro, (W, H), interpolation=cv2.INTER_NEAREST)
    if borde is not None:
        # pared encerrada entre brazo y cuerpo que la máscara gruesa dio por persona (la apertura respeta las letras del polo)
        hueco = ((esp < .13) & (mc > .66)).astype(np.uint8); hueco[:int(1180 * u) - Y0] = 0
        hueco = cv2.morphologyEx(hueco, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (23, 23))); dentro = dentro & (1 - cv2.dilate(hueco, np.ones((21, 21), np.uint8)))
    s = ((duro > .5) & (cerca > 0)).astype(np.uint8) | dentro
    s = cv2.morphologyEx(s, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(s, 8)
    if n > 1:
        t = st[1:, cv2.CC_STAT_AREA]; ok = np.r_[False, t > max(t.max() * .002, 1)]; s = ok[lab].astype(np.uint8)
    # huecos pequeños dentro del cuerpo (logo del polo, uñas); en el pelo se respetan
    n, lab, st, _ = cv2.connectedComponentsWithStats(1 - s, 4)
    tapar = (st[:, 4] < 2500 * u * u) & (st[:, 1] > .446 * H) & (st[:, 1] + st[:, 3] < H - 2); tapar[0] = False
    s = s | tapar[lab].astype(np.uint8)
    r = int(9 * u) | 1; el = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))
    core = cv2.erode(s, el); fuera = cv2.dilate(s, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(17 * u) | 1,) * 2))
    # color de la persona extendido hacia el borde
    q = 4; c2 = cv2.resize(core.astype(np.float32), (W // q, H // q), interpolation=cv2.INTER_AREA)
    f2 = cv2.resize(f, (W // q, H // q), interpolation=cv2.INTER_AREA)
    num = np.zeros_like(f2); pes = np.zeros(c2.shape + (1,), np.float32)
    for sg in (2, 6, 18):
        a = cv2.GaussianBlur(f2 * c2[..., None], (0, 0), sg); d = cv2.GaussianBlur(c2, (0, 0), sg)[..., None]
        w = np.clip(d * 5, 0, 1) * (1 - pes); num += w * a / np.maximum(d, 1e-4); pes += w
    F = cv2.resize(num / np.maximum(pes, 1e-4), (W, H), interpolation=cv2.INTER_LINEAR)
    d = F - B; dd = (d * d).sum(-1); am = np.clip((((f - B) * d).sum(-1) / np.maximum(dd, 1) - .19) / .69, 0, 1)
    am = np.where(dd < 900, cv2.GaussianBlur(s.astype(np.float32), (0, 0), 1.6 * u), am)
    a = np.where(core > 0, 1., np.where(fuera > 0, am, 0.)).astype(np.float32)
    if borde is not None and iz is not None:
        # costado del pantalón: manda el trazo, no el color (la sombra de la pared tiene el tono de la tela)
        d = np.arange(W)[None] - iz[:, None]
        libre = 1 - np.clip(cv2.GaussianBlur(cv2.dilate(((esp[yb:] > .42) & (d < 30)).astype(np.float32), np.ones((15, 15))), (0, 0), 3) * 1.5, 0, 1)
        z = (d > -60) & (d < 14); rampa = np.clip((d + .5) / 3, 0, 1)
        a[yb:] = np.where(z, a[yb:] * (1 - libre) + rampa * libre, a[yb:])
        k = np.clip((10 - d) / 6, 0, 1) * (d > -8) * libre
        f = f.copy(); f[yb:] = f[yb:] * (1 - k[..., None]) + F[yb:] * k[..., None]
    a = cv2.GaussianBlur(a, (0, 0), .8 * u)
    aa = np.maximum(a, .25)[..., None]
    C = np.where(((a > .01) & (a < .985))[..., None], (f - (1 - aa) * B) / aa, f)
    m = np.clip((a - .2) / .6, 0, 1)[..., None]; C = C * m + F * (1 - m)
    return a, np.clip(C, 0, 255)


def color(C, wb):
    """Balance estable, contraste y color vivo sin quemar la piel. C en BGR 0-255."""
    x = np.clip(C * wb / 255, 0, 1); x = x ** .80
    x = x - .045 * np.sin(x * 2 * np.pi)
    Y = (x @ np.array([.0722, .7152, .2126], np.float32))[..., None]
    sat = x.max(-1, keepdims=True) - x.min(-1, keepdims=True)
    x = Y + (x - Y) * (1.42 - .30 * np.clip(sat, 0, 1))
    return np.clip(x * np.array([.975, 1.0, 1.035], np.float32) * 255, 0, 255)


def ambiente(C, A, izq, der, fuerza, u):
    """Envoltura de luz: el escenario ilumina el contorno (izquierda/derecha) y el cuerpo cae suavemente hacia abajo."""
    H, W = A.shape; q = 4
    b = cv2.resize(cv2.GaussianBlur(cv2.resize(A, (W // q, H // q), interpolation=cv2.INTER_AREA), (0, 0), 8 * u / q), (W, H))
    e = np.clip((1 - b) * 1.7, 0, 1) ** 1.6 * fuerza * .38
    x = np.linspace(0, 1, W, dtype=np.float32)[None, :, None]
    luz = (np.array(izq, np.float32) * (1 - x) + np.array(der, np.float32) * x)[..., ::-1]
    y = np.linspace(Y0 / 2560, Y1 / 2560, H, dtype=np.float32)[:, None, None]
    C = C * (1 - .20 * np.clip((y - .5) / .4, 0, 1))
    return 255 - (255 - C) * (255 - luz * e[..., None]) / 255


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('v'); ap.add_argument('m'); ap.add_argument('o')
    ap.add_argument('--desde', type=int, default=0); ap.add_argument('--hasta', type=int, default=10**9); ap.add_argument('--fotograma', type=int)
    ap.add_argument('--luz', help='r,g,b,r,g,b,fuerza: color ambiental a izquierda y derecha')
    ap.add_argument('--borde', help='npz de borde-pantalon.py: costado izquierdo del pantalón ante sombra del mismo tono')
    o = ap.parse_args(); W, H, mw, mh = 1440, 2560, 720, 1280
    a, b = (o.fotograma, o.fotograma + 1) if o.fotograma is not None else (o.desde, o.hasta)
    tr = f'trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS'
    L = lector(['ffmpeg', '-v', 'error', '-i', o.v, '-vf', tr, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], W * H * 3)
    M = lector(['ffmpeg', '-v', 'error', '-c:v', 'libvpx-vp9', '-i', o.m, '-vf', tr + ',alphaextract', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], mw * mh)
    enc = None
    if o.fotograma is None:
        cod = ['-c:v', 'ffv1', '-pix_fmt', 'bgra'] if o.o.endswith('.mkv') else ['-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p', '-auto-alt-ref', '0', '-b:v', '0', '-crf', '16', '-deadline', 'good', '-cpu-used', '4', '-row-mt', '1', '-threads', '4', '-g', '30']
        enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', '30', '-i', '-', *cod, o.o], stdin=subprocess.PIPE)
    bd = np.load(o.borde) if o.borde else None
    n = 0
    for fr, mk in zip(L, M):
        fr = fr.reshape(H, W, 3); mk = mk.reshape(mh, mw)
        lleno = fr; fr = fr[Y0:Y1]; mk = mk[Y0 // 2:Y1 // 2]
        A, C = alfa(fr, mk, None if bd is None else (bd['dobladillo'][a + n] + 4 - Y0, bd['borde'][a + n]))
        # exposición/balance por la pared: la cámara lo cambia sola durante la toma
        z = lleno[200:560, 100:-100].reshape(-1, 3).astype(np.float32).mean(0); wb = np.array([222, 222, 222], np.float32) / z
        C = color(C, wb.astype(np.float32))
        if o.luz:
            z = [float(v) for v in o.luz.split(',')]; C = ambiente(C, A, z[:3], z[3:6], z[6], W / 1440.)
        c0 = np.zeros((H, W, 3), np.float32); a0 = np.zeros((H, W), np.float32); c0[Y0:Y1] = C; a0[Y0:Y1] = A; C, A, fr = c0, a0, lleno
        if enc: enc.stdin.write(np.dstack([C, A * 255]).round().astype(np.uint8).tobytes())
        else:
            yy = np.linspace(0, 1, H)[:, None, None]; bg = np.array([70, 90, 190]) * (1 - yy) + np.array([120, 60, 20]) * yy
            k = A[..., None]; cv2.imwrite(o.o, np.hstack([C * k + bg * (1 - k), np.repeat(k * 255, 3, 2), fr]).astype(np.uint8))
        n += 1
    if enc: enc.stdin.close(); enc.wait()
    print(n, 'fotogramas')


main()
