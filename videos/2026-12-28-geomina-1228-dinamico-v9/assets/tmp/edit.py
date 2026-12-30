def cambia(f, a, b, n=1):
    s = open(f, encoding='utf-8').read(); assert a in s, (f, a[:70]); open(f, 'w', encoding='utf-8').write(s.replace(a, b, n))
p = 'preparar.py'
cambia(p, "    rgb = np.clip(rgb + (tono - rgb) * piel, 0, 255)\n", """    tono = 255 * (np.clip(tono, 0, 255) / 255) ** .83   # piel más clara, sin quemar luces
    rgb = np.clip(rgb + (tono - rgb) * piel, 0, 255)
""")
cambia(p, "tinte = np.array([.90, .955, 1.05], np.float32)", """tinte = np.array([.875, .985, 1.13], np.float32)
        gp = (rgb @ np.array([.2126, .7152, .0722], np.float32))[..., None]
        rgb = rgb + (gp - rgb) * (.28 * m[..., None])   # pared de ladrillo/madera: menos naranja antes de azular""")
cambia(p, "    sal.stdin.write(np.clip(out, 0, 255)", """    # tono frío en todo el video: menos cálidos fuera de la piel y balance hacia azul/celeste
    gr = (out @ np.array([.2126, .7152, .0722], np.float32))[..., None]
    calido = np.clip((out[..., :1] - out[..., 2:]) / 90, 0, 1) * (1 - piel)
    out = out + (gr - out) * (.20 * calido)
    frio = np.array([.915, .995, 1.085], np.float32)
    out = out * (1 + (frio - 1) * (1 - .55 * piel)) + np.array([0, 2, 7], np.float32) * (1 - piel) * np.clip(1 - gr / 190, 0, 1)
    sal.stdin.write(np.clip(out, 0, 255)""")
for s_ in ('#logo{position:absolute;left:750px;top:52px', '#logoC{position:absolute;left:750px;top:52px'):
    cambia('plantilla.tpl', s_, s_.replace('top:52px', 'top:140px'))
