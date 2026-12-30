import re
def cambia(f, a, b, n=1):
    s = open(f, encoding='utf-8').read(); assert s.count(a) >= 1, (f, a[:50]); open(f, 'w', encoding='utf-8').write(s.replace(a, b, n))
def bloque(f, ini, fin, nuevo):
    s = open(f, encoding='utf-8').read(); i = s.index(ini); j = s.index(fin, i); open(f, 'w', encoding='utf-8').write(s[:i] + nuevo + s[j:])
g = 'generar.py'
cambia(g, 'ancho = min(960, max(360, int(len(b) * 130)))', 'ancho = min(880, max(300, int(len(b) * 100)))')
cambia(g, 'class="pal {e}"', 'class="pal {e}{" osc" if PALABRAS[i][0] < 5.47 or PALABRAS[i][0] >= 17.4 else ""}"')
cambia(g, 'y="168"', 'y="1400"'); cambia(g, 'y="424"', 'y="1600"'); cambia(g, 'height="760" viewBox="0 0 1080 760"', 'height="1920" viewBox="0 0 1080 1920"')
# íconos a los costados, sobre la pared y sin tapar las manos
s = open(g, encoding='utf-8').read()
i = s.index('ICONOS = ['); j = s.index('CORTES =')
blo = re.sub(r'"(\w+)",(\d+),(\d+),(\d+)\]', lambda m: f'"{m[1]}",{125 if int(m[2])<540 else 955},{ {790:420,1060:620,1330:870}[int(m[3])] },230]', s[i:j])
open(g, 'w', encoding='utf-8').write(s[:i] + blo + s[j:])
p = 'plantilla.tpl'
bloque(p, '#luces{', '.pal{', '')
bloque(p, '.pal{', '#grupo{', '''.pal{position:absolute;left:0;top:0;opacity:0;transform-origin:540px 1500px;filter:drop-shadow(0 0 4px rgba(14,22,52,.85)) drop-shadow(0 6px 22px rgba(14,22,52,.7))}
.pal text{fill:#fff}
.pal .s{font-family:"CartelSerif";font-size:68px}
.pal .g{font-family:"Cartel";font-size:184px}
.pal.osc{filter:drop-shadow(0 0 5px rgba(255,255,255,.95)) drop-shadow(0 0 16px rgba(255,255,255,.8)) drop-shadow(0 8px 18px rgba(14,22,52,.25))}
.pal.osc text{fill:#1a213f}
''')
bloque(p, '#pie{', '#logo{', '')
cambia(p, 'z-index:6;filter:drop-shadow(0 4px 12px rgba(6,10,28,.45))}', 'z-index:6}\n#logo{filter:drop-shadow(0 3px 10px rgba(6,10,28,.55))}\n#logoC{position:absolute;left:750px;top:52px;width:284px;z-index:6;filter:drop-shadow(0 0 10px rgba(255,255,255,.9))}')
bloque(p, '    <div id="luces">', '    %%PALABRAS%%', '')
bloque(p, '      <div id="marco">', '    </div>\n  </div>\n  <canvas', '')
cambia(p, '  <div id="pie"></div>\n', '')
cambia(p, '  <div id="flash">', '  <img id="logoC" src="assets/marca/geomina-horizontal-color.png" alt="GEOMINA LATAM">\n  <div id="flash">')
cambia(p, '#fondoZ{position:absolute;inset:0;transform-origin:540px 640px}', '#fondoZ{position:absolute;inset:0;transform-origin:540px 520px}')
cambia(p, '#grupo{position:absolute;inset:0;transform-origin:540px 640px}', '#grupo{position:absolute;inset:0;transform-origin:540px 520px}')
bloque(p, 'function estrella', 'function dibuja', '')
cambia(p, '  $("marco").style.transform="translateY(200px)";\n', '')
bloque(p, '  // luces:', '  X.C.forEach(function(c){\n    var d=t-c[0], tipo', '')
cambia(p, 'flash=Math.max(flash,0.22*Math.exp(-d*24)); ', '')
cambia(p, 'flash=Math.max(flash,0.85*Math.exp(-Math.abs(d)*16))', 'flash=Math.max(flash,0.35*Math.exp(-Math.abs(d)*16))')
cambia(p, ' flash=Math.max(flash,0.3*Math.exp(-(t-18.46)*18))', '')
cambia(p, 'saturate("+(1.04-1.04*gris)+") contrast("+(1.04+0.14*gris)+")', 'saturate("+(1-gris)+") contrast("+(1+0.12*gris)+")')
bloque(p, '  fx.clearRect', '  $("logo").style.opacity', '')
cambia(p, '$("logo").style.opacity=1-paso(t,X.CORTE,0.1);', 'var claro=t<5.47||t>=17.4, vis=1-paso(t,X.CORTE,0.1); $("logo").style.opacity=claro?0:vis; $("logoC").style.opacity=claro?vis:0;')
cambia(p, 'fx=$("fx").getContext("2d");', 'x0=0;')
cambia(p, '  <canvas id="fx" width="1080" height="1920"></canvas>\n', '')
bloque(p, '#fx{', '#logo{', '')
bloque(p, 'function azar', '// planos', '')
a = 'audio.py'
bloque(a, 'def brillos', 'def campana', '')
cambia(a, '; pon(c - .14, brillos(), .2, -.3 if i % 2 else .3)', '')
cambia(a, "for t in ev['palabras']: pon(t + .02, brillos(.35, 4), .075)\n", '')
for q in ('; pon(18.5, metal(), .22)', 'pon(30.0, metal(), .13); ', '; pon(38.65, metal(), .16)'): cambia(a, q, '')
