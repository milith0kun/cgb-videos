def cambia(f, a, b, n=1):
    s = open(f, encoding='utf-8').read(); assert a in s, (f, a[:70]); open(f, 'w', encoding='utf-8').write(s.replace(a, b) if n == 0 else s.replace(a, b, n))
p = 'preparar.py'
cambia(p, 'Video original mejorado (ruido, nitidez, color)', 'Original sin filtros: piel suave y natural, enfoque fuera de la piel')
cambia(p, 'W, H, DUR = 1080, 1920, 38.6', 'W, H, DUR = 1080, 1920, 36.6')
cambia(p, "base = lee(['-i', 'assets/presentador.mp4', '-vf', 'hqdn3d=1.6:1.2:4:3,cas=0.55,unsharp=5:5:0.35:5:5:0'], 'rgb24')",
"""R = 'hqdn3d=1.4:1.0:3:2'
base = lee(['-i', 'assets/presentador.mp4', '-vf', R], 'rgb24')
nitida = lee(['-i', 'assets/presentador.mp4', '-vf', R + ',cas=0.4'], 'rgb24')
suave = lee(['-i', 'assets/presentador.mp4', '-vf', R + ',format=gbrp,bilateral=sigmaS=5:sigmaR=0.07:planes=7'], 'rgb24')""")
cambia(p, "x + 0.050 * np.sin", "x + 0.028 * np.sin")
cambia(p, "    b = base.stdout.read(W * H * 3); p = alfa.stdout.read(W * H)\n", "    b = base.stdout.read(W * H * 3); p = alfa.stdout.read(W * H)\n    bn = nitida.stdout.read(W * H * 3); bs = suave.stdout.read(W * H * 3)\n")
s = open(p, encoding='utf-8').read()
i = s.index("    rgb = curva["); j = s.index("    piso = np.clip")
s = s[:i] + """    a = np.frombuffer(p, np.uint8).reshape(H, W).astype(np.float32) / 255
    o = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    # piel: por color (YCbCr) y solo dentro de la persona, para no confundirla con ladrillo o madera
    f = o.astype(np.float32)
    lu = f @ np.array([.299, .587, .114], np.float32)
    cb = 128 + (f[..., 2] - lu) * .564; cr = 128 + (f[..., 0] - lu) * .713
    piel = np.clip((cr - 133) / 8, 0, 1) * np.clip((182 - cr) / 8, 0, 1) * np.clip((cb - 80) / 8, 0, 1) * np.clip((134 - cb) / 8, 0, 1) * np.clip((lu - 45) / 30, 0, 1)
    piel = gaussian_filter(piel * a, 2.0)[..., None]
    n_ = np.frombuffer(bn, np.uint8).reshape(H, W, 3); s_ = np.frombuffer(bs, np.uint8).reshape(H, W, 3)
    rgb = n_ * (1 - piel) + (f * .4 + s_ * .6) * piel
    rgb = curva[np.clip(rgb + .5, 0, 255).astype(np.uint8)]
    gr = (rgb @ np.array([.2126, .7152, .0722], np.float32))[..., None]
    croma = rgb.max(2, keepdims=True) - rgb.min(2, keepdims=True)
    rgb = gr + (rgb - gr) * (1 + .09 * np.clip(1 - croma / 120, 0, 1) * (1 - piel))
    # piel: brillos más suaves y tono cálido natural (menos rosado)
    tono = rgb * np.array([.995, 1.008, .975], np.float32)
    tono = np.where(tono > 196, 196 + (tono - 196) * .72, tono)
    rgb = np.clip(rgb + (tono - rgb) * piel, 0, 255)
""" + s[j:]
i = s.index("    gr = (rgb @ np.array([.2126, .7152, .0722], np.float32))[..., None]\n    croma = rgb.max(2, keepdims=True) - rgb.min(2, keepdims=True)\n    rgb = np.clip(")
j = s.index("    a = np.frombuffer(p, np.uint8)", i); j = s.index("\n", j) + 1
s = s[:i] + s[j:]
s = s.replace("(5.47, 'blanca', 1250", "(5.47, 'blanca', 1250", 1)
open(p, 'w', encoding='utf-8').write(s)
g = 'generar.py'
cambia(g, 'D, CORTE = 41.3, 38.6', 'D, CORTE = 39.3, 36.6')
cambia(g, '[35.32,38.55,"¡Chau,"', '[35.32,36.56,"¡Chau,"')
cambia(g, '[38.6,"zoom"]', '[36.6,"zoom"]')
a = 'audio.py'
cambia(a, "'-t', '38.6'", "'-t', '36.6'")
cambia(a, 'afade=t=out:st=38.3:d=0.3', 'afade=t=out:st=36.4:d=0.2')
cambia(a, '[0, 32.3, 32.45, 35.2, 35.5, 38.4, 38.8, 40.5, 41.3]', '[0, 32.3, 32.45, 35.2, 35.5, 36.4, 36.8, 38.5, 39.3]')
cambia(a, 'pon(38.6, boom(), .3)', 'pon(36.6, boom(), .3)')
