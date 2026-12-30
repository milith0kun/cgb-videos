import re
s = open('base.py', encoding='utf-8').read()
# tomas: se conserva la primera parte; después solo cobre y una vista de mina
ini, fin = s.index('P = ['), s.index('FINES =')
filas = s[ini:fin]
a, b = filas.index(" (26.64, 'ing'"), filas.index(" (30.52, 'p'")
filas = filas[:a] + " (26.64, 'p', None, (1.06, 1.16), (.50, .46), (.52, .38), (0, 0), ''),\n (28.45, 'p', None, (1.28, 1.20), (.50, .34), (.52, .36), (0, 0), ''),\n" + filas[b:]
# sin giros ni golpes: solo acercamientos y alejamientos suaves
filas = re.sub(r"\([-\d.]+, [-\d.]+\), '(?:punch|whipx|whipy|golpe|)'\),", "(0, 0), ''),", filas)
s = s[:ini] + filas + s[fin:]
s = s.replace("V9 = '../2026-12-28-geomina-1228-dinamico-v9/assets/fondo.mp4'", "V9 = 'assets/presentador.mp4'")
s = re.sub(r"# tono frío por toma.*?\n\n\ndef sale", "\n\ndef sale", s, flags=re.S)
s = s.replace("1 - (1 - k) ** 2.2", "k * k * (3 - 2 * k) * .35 + k * .65")
# cámara firme (sin pulso ni látigos)
a, b = s.index("    dx = 5 * np.sin"), s.index("    if 32.44 <= t < 35.32:")
s = s[:a] + "    im = camara(toma.cuadro(t), z, cx, cy, rot, 0, 0)\n" + s[b:]
# fundido corto solo cuando entra o sale una toma de apoyo
s = s.replace("    toma, claros = None, []", "    toma, previa, claros = None, None, []")
s = s.replace("""            toma = Toma(i)
        im = pinta(toma, t)
""", """            toma, previa = Toma(i), None
        im = pinta(toma, t)
        d = f - int(round(toma.t0 * FPS))
        if i and d < FUNDIDO and (P[i][1] != 'p' or P[i - 1][1] != 'p'):
            previa = previa or Toma(i - 1)
            a = (d + 1) / (FUNDIDO + 1)
            im = cv2.addWeighted(im, a, pinta(previa, t), 1 - a, 0)
""")
s = s.replace("def main(parte, total):", "FUNDIDO = 8\n\n\ndef main(parte, total):")
open('base.py', 'w', encoding='utf-8').write(s)

h = open('plantilla.tpl', encoding='utf-8').read()
h = h.replace('<div id="halo"></div>', '').replace('  $("halo").style.opacity=(0.88+0.12*Math.sin(t*1.7))*vis;\n', '')
h = re.sub(r"#halo\{[^}]*\}\n", "", h)
h = re.sub(r"#velo\{[^}]*\}", "#velo{position:absolute;left:0;top:1240px;width:1080px;height:680px;z-index:2;background:linear-gradient(rgba(0,0,0,0),rgba(0,0,0,.34) 45%,rgba(0,0,0,.44) 68%,rgba(0,0,0,.18))}", h)
h = re.sub(r"(\.pal \.s\{[^\n]*\n\s*)text-shadow:[^}]*\}", r"\1text-shadow:0 0 2px rgba(0,0,0,.85),0 2px 8px rgba(0,0,0,.85),0 0 16px rgba(255,255,255,.45)}", h)
h = re.sub(r"(\.pal \.g\{[^\n]*\n\s*)text-shadow:[^}]*\}", r"\1text-shadow:0 0 2px #fff,0 0 12px rgba(255,255,255,.6),0 0 30px rgba(255,255,255,.4),0 5px 18px rgba(0,0,0,.75)}", h)
h = h.replace('.pal.marca .g{color:#c9f4f8}', '.pal.marca .g{color:#fff}')
h = h.replace('rgba(26,33,63,.8)) drop-shadow(0 0 16px rgba(26,33,63,.75))', 'rgba(0,0,0,.7)) drop-shadow(0 0 16px rgba(0,0,0,.6))')
h = h.replace('text-shadow:0 1px 6px #1a213f,0 0 10px #1a213f', 'text-shadow:0 1px 6px #000,0 0 10px #000')
open('plantilla.tpl', 'w', encoding='utf-8').write(h)

g = open('generar.py', encoding='utf-8').read()
g = g.replace("dict(dur=D, cortes=cortes[1:] + [CORTE]", "dict(dur=D, cortes=[1.68, 7.84, 13.3, 18.45, 19.45, 21.77, 24.48, CORTE]")
open('generar.py', 'w', encoding='utf-8').write(g)
u = open('audio.py', encoding='utf-8').read().replace("pon(c - .22, whoosh(), .1,", "pon(c - .22, whoosh(), .05,")
open('audio.py', 'w', encoding='utf-8').write(u)
