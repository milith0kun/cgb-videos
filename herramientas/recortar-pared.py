"""Recorta a una persona grabada frente a una pared clara y lisa (sin pantalla verde).

    .venv/Scripts/python -I herramientas/recortar-pared.py entrada.mp4 salida.webm [--ancho 1080]
        [--segmentos corte.json] [--fotograma T salida.png]

Alfa = persona si el píxel es saturado (piel, pelo, cuello celeste) u oscuro (polo, pantalón); la pared y su sombra
suave son grises claros y poco saturados. Después: componente principal, relleno de huecos (dientes, ojos), suavizado y
descontaminación del borde. Sin IA ni servicios de pago.
"""
import argparse, json, subprocess, sys
import numpy as np, cv2


def alfa_duro(fr):
    f = fr.astype(np.float32)
    b, g, r = f[..., 0], f[..., 1], f[..., 2]
    mx = np.maximum(np.maximum(r, g), b); mn = np.minimum(np.minimum(r, g), b)
    sat = mx - mn; lum = (r + g + b) / 3
    s1 = np.clip((sat - 26) / 16, 0, 1)
    s2 = np.clip((88 - lum) / 24, 0, 1)
    a = np.maximum(s1, s2)
    H, W = a.shape
    # zócalo y suelo: solo se conserva lo oscuro (pantalón)
    y0 = int(H * 0.962)
    a[y0:] = np.minimum(a[y0:], s2[y0:]); a[int(H * 0.985):] = 0
    a = (a > 0.5).astype(np.uint8)
    k = max(3, W // 360)
    a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((k, k), np.uint8))
    a = cv2.morphologyEx(a, cv2.MORPH_CLOSE, np.ones((k * 3, k * 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(a, 8)
    if n > 1:
        keep = np.zeros(n, bool)
        big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
        for i in range(1, n):
            if i == big or st[i, cv2.CC_STAT_AREA] > st[big, cv2.CC_STAT_AREA] * 0.004:
                keep[i] = True
        a = keep[lab].astype(np.uint8)
    # rellenar huecos interiores pequeños solo si están rodeados de cara/piel clara (dientes, ojos), no de pelo
    inv = (1 - a).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(inv, 4)
    for i in range(1, n):
        x, y, w, h, ar = st[i]
        if x > 0 and y > 0 and x + w < W and y + h < H and ar < 0.0022 * W * H:
            m = (lab[y:y + h, x:x + w] == i).astype(np.uint8)
            anillo = cv2.dilate(m, np.ones((9, 9), np.uint8)) - m
            ll = lum[y:y + h, x:x + w][anillo > 0]
            hl = lum[y:y + h, x:x + w][m > 0].mean()
            if ll.size and (ll.mean() > 105 or y + h / 2 > 0.40 * H or hl < 165):
                a[y:y + h, x:x + w][m > 0] = 1
    return a.astype(np.float32)


def matte(fr):
    """Matte de bordes: con la pared estimada B y el color de primer plano F (extendido desde el interior) se resuelve
    I = aF + (1-a)B en la franja desconocida: el pelo conserva sus hebras y pierde el halo blanco."""
    H, W = fr.shape[:2]
    hard = alfa_duro(fr)
    h8 = hard.astype(np.uint8)
    r = max(4, W // 150)
    core = cv2.erode(h8, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
    outer = cv2.dilate(h8, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
    band = (outer > 0) & (core == 0)
    f = fr.astype(np.float32)
    hs, ws = H // 2, W // 2
    fs = cv2.resize(f, (ws, hs), interpolation=cv2.INTER_AREA)
    cs = cv2.resize(core.astype(np.float32), (ws, hs), interpolation=cv2.INTER_AREA)
    sg = W / 160.0
    num = cv2.GaussianBlur(fs * cs[..., None], (0, 0), sg)
    den = cv2.GaussianBlur(cs, (0, 0), sg)[..., None]
    F = num / np.maximum(den, 1e-3)
    F = cv2.resize(F, (W, H), interpolation=cv2.INTER_LINEAR)
    # pared B: se rellena lo que ocupa la persona a partir de la pared visible
    qs = 4
    sm = cv2.resize(fr, (W // qs, H // qs), interpolation=cv2.INTER_AREA)
    mk = cv2.dilate(cv2.resize(outer, (W // qs, H // qs), interpolation=cv2.INTER_NEAREST), np.ones((7, 7), np.uint8))
    B = cv2.inpaint(sm, mk, 7, cv2.INPAINT_TELEA).astype(np.float32)
    B = cv2.GaussianBlur(cv2.resize(B, (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), W / 90.0)
    d = F - B
    dd = (d * d).sum(-1)
    am = ((f - B) * d).sum(-1) / np.maximum(dd, 1.0)
    am = np.clip((am - 0.03) / 0.68, 0, 1)
    am = np.where(dd < 1400, hard * 0.0 + np.clip(cv2.GaussianBlur(hard, (0, 0), 1.5) , 0, 1), am)
    a = np.where(core > 0, 1.0, np.where(band, am, 0.0)).astype(np.float32)
    # bolsillos de pared entre los rizos (blancos, cerca del contorno y en la zona de la cabeza): transparentes
    dist = cv2.distanceTransform(h8, cv2.DIST_L2, 5)
    sat = f.max(-1) - f.min(-1); lm = f.mean(-1)
    wall = (((np.abs(f - B).sum(-1) < 46) & (sat < 30) & (lm > 150) & (dist < W / 30.0)) | ((sat < 48) & (lm > 168) & (dist < W / 75.0)))
    wall[int(H * 0.44):] = False
    wall = cv2.dilate(wall.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(np.float32)
    a *= 1 - cv2.GaussianBlur(wall, (0, 0), 1.2)
    a = cv2.GaussianBlur(a, (0, 0), W / 1100.0)
    Fc = np.where((core > 0)[..., None], f, F)
    return a, np.clip(Fc, 0, 255).astype(np.uint8)


def limpiar(fr, a, pared):
    # descontaminación: el borde parcialmente transparente pierde el tinte de la pared
    f = fr.astype(np.float32)
    m = (a > 0.02) & (a < 0.98)
    aa = np.maximum(a, 0.35)[..., None]
    c = (f - (1 - aa) * pared) / aa
    out = np.where(m[..., None], c, f)
    return np.clip(out, 0, 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('entrada'); ap.add_argument('salida')
    ap.add_argument('--ancho', type=int, default=1080)
    ap.add_argument('--segmentos'); ap.add_argument('--rango'); ap.add_argument('--fotograma'); ap.add_argument('--fps', type=float, default=30)
    o = ap.parse_args()
    W = o.ancho; H = W * 16 // 9
    vf = f'scale={W}:{H}'
    pre = ['ffmpeg', '-v', 'error', '-i', o.entrada]
    if o.fotograma:
        t = o.fotograma.split(',')
        cmd = ['ffmpeg', '-v', 'error', '-ss', t[0], '-i', o.entrada, '-frames:v', '1', '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-']
        fr = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.uint8).reshape(H, W, 3)
        a, rgb = matte(fr)
        bg = np.zeros_like(fr); bg[:] = (96, 42, 9)
        comp = (rgb * a[..., None] + bg * (1 - a[..., None])).astype(np.uint8)
        cv2.imwrite(t[1], np.hstack([comp, (a * 255).astype(np.uint8)[..., None].repeat(3, 2)]))
        return
    seg = json.load(open(o.segmentos, encoding='utf-8-sig'))['segmentos'] if o.segmentos else None
    filt = vf + f',fps={o.fps}'
    if o.rango:
        ra, rb = o.rango.split(',')
        filt += f',trim={ra}:{rb},setpts=PTS-STARTPTS'
    if seg:
        parts = ''.join(f'[0:v]trim={s}:{e},setpts=PTS-STARTPTS[v{i}];' for i, (s, e) in enumerate(seg))
        cat = ''.join(f'[v{i}]' for i in range(len(seg))) + f'concat=n={len(seg)}:v=1:a=0,{filt}[o]'
        dec = ['ffmpeg', '-v', 'error', '-i', o.entrada, '-filter_complex', parts + cat, '-map', '[o]']
    else:
        dec = ['ffmpeg', '-v', 'error', '-i', o.entrada, '-vf', filt]
    dec += ['-f', 'rawvideo', '-pix_fmt', 'bgr24', '-']
    enc = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(o.fps), '-i', '-',
           '-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p', '-b:v', '0', '-crf', '17', '-auto-alt-ref', '0', '-row-mt', '1', o.salida]
    pd = subprocess.Popen(dec, stdout=subprocess.PIPE); pe = subprocess.Popen(enc, stdin=subprocess.PIPE)
    n = 0; sz = W * H * 3
    pared = np.array([228, 232, 234], np.float32)
    prev = None
    while True:
        buf = pd.stdout.read(sz)
        if len(buf) < sz: break
        fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        a, rgb = matte(fr)
        if prev is not None:  # estabilidad temporal ligera
            a = 0.75 * a + 0.25 * prev
        prev = a
        out = np.dstack([rgb, (a * 255).astype(np.uint8)])
        pe.stdin.write(out.tobytes()); n += 1
    pe.stdin.close(); pe.wait(); pd.wait()
    print('fotogramas', n)


main()
