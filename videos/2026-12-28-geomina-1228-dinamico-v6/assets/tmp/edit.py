def cambia(f, a, b):
    s = open(f, encoding='utf-8').read(); assert a in s, (f, a[:60]); open(f, 'w', encoding='utf-8').write(s.replace(a, b, 1))
def bloque(f, ini, fin, nuevo):
    s = open(f, encoding='utf-8').read(); i = s.index(ini); j = s.index(fin, i); open(f, 'w', encoding='utf-8').write(s[:i] + nuevo + s[j:])
p = 'preparar.py'
cambia(p, '"""Video original sin recorte visible: tono azul muy sutil y luces celestes solo en la pared."""', '"""Video original mejorado (ruido, nitidez, color) y pared en azul muy sutil. Uso: preparar.py [parte total]."""')
cambia(p, 'import subprocess\n', 'import subprocess, sys\n')
cambia(p, "def lee(args, c):", "PARTE, TOTAL = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (0, 1)\nN = int(round(DUR * 30)); INI, FIN = N * PARTE // TOTAL, N * (PARTE + 1) // TOTAL\nSALIDA = f'assets/tmp/parte{PARTE}.mp4'\ndef lee(args, c):")
cambia(p, "base = lee(['-i', 'assets/presentador.mp4'], 'rgb24')", "base = lee(['-i', 'assets/presentador.mp4', '-vf', 'hqdn3d=1.6:1.2:4:3,cas=0.55,unsharp=5:5:0.35:5:5:0'], 'rgb24')")
cambia(p, "'-crf', '16', '-pix_fmt', 'yuv420p', '-g', '30', 'assets/fondo.mp4']", "'-crf', '14', '-pix_fmt', 'yuv420p', '-g', '30', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', SALIDA]")
bloque(p, 'yy, xx = np.mgrid', 'x = np.linspace', 'yy = np.arange(H, dtype=np.float32)[:, None]\n')
cambia(p, "x + 0.022 * np.sin", "x + 0.050 * np.sin")
cambia(p, "    k = next(", "    if n > FIN: break\n    if n <= INI: continue\n    k = next(")
cambia(p, "    a = np.frombuffer(p, np.uint8)", """    gr = (rgb @ np.array([.2126, .7152, .0722], np.float32))[..., None]
    croma = rgb.max(2, keepdims=True) - rgb.min(2, keepdims=True)
    rgb = np.clip(gr + (rgb - gr) * (1.05 + .12 * np.clip(1 - croma / 140, 0, 1)), 0, 255)   # viveza: más en lo apagado, poco en piel
    a = np.frombuffer(p, np.uint8)""")
bloque(p, "    nucleo, halo, ancho = L[k]", "    sal.stdin.write", "")
g = 'plantilla.tpl'
cambia(g, '#pie{', '#pie{') if False else None
cambia(g, '#logo{position', '''#marcoluz{position:absolute;inset:0;z-index:3;pointer-events:none;box-shadow:inset 0 0 70px 18px rgba(120,225,255,.62),inset 0 0 160px 44px rgba(40,170,245,.42),inset 0 0 320px 70px rgba(20,100,220,.22)}
#logo{position''')
cambia(g, '.pal{position:absolute;', '.pal{z-index:5;position:absolute;')
cambia(g, '  <div id="flash">', '  <div id="marcoluz"></div>\n  <div id="flash">')
cambia(g, '  cam.style.transform=', '  $("marcoluz").style.opacity=(0.9+0.1*Math.sin(t*1.8))*(1-paso(t,X.CORTE,0.2));\n  cam.style.transform=')
