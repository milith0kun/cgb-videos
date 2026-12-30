"""v11: cada foto en una nube difuminada colocada hacia donde mira la presentadora."""
from pathlib import Path
import re
g = Path('generar.py').read_text(encoding='utf-8')
g, n = re.subn(r'(?m)^fotos = "".join\(.*$', '''# centro de la nube según la mirada en cada frase (medida en los fotogramas)
MIRADA = {0.0:(270,650), 3.57:(250,750), 5.24:(280,560), 6.24:(260,350), 7.2:(260,350), 7.89:(260,370), 8.8:(260,450), 12.29:(320,400)}
def globo(i, f):
    cx, cy = MIRADA[f[0]]
    return (f'<div class="globo" id="f_{i}" style="left:{cx-320}px;top:{cy-267}px"><img class="halo" src="assets/halo.png" alt="">'
            f'<div class="foto f-{f[2]}"><img src="assets/fotos/{f[2]}.jpg" alt=""></div></div>')
fotos = "".join(globo(i, f) for i, f in enumerate(FOTOS))''', g); assert n == 1
Path('generar.py').write_text(g, encoding='utf-8')
t = Path('plantilla.tpl').read_text(encoding='utf-8')
a = t.index('.foto,#halo{'); b = t.index('.foto img{')
t = t[:a] + '''.globo{position:absolute;width:640px;height:534px;opacity:0}
.globo .halo,.globo .foto{position:absolute;left:0;top:0;width:640px;height:534px}
.foto{overflow:hidden;background:#f4f3f1;-webkit-mask-image:url(assets/nube.png);mask-image:url(assets/nube.png);-webkit-mask-size:100% 100%;mask-size:100% 100%}
.foto.f-anonuevo img{object-position:50% 74%}
''' + t[b:]
assert '<img id="halo" src="assets/halo.png" alt="">' in t
t = t.replace('<img id="halo" src="assets/halo.png" alt="">', '')
a = t.index('  var hal=paso('); b = t.index('  X.F.forEach'); t = t[:a] + t[b:]
assert 'el.firstChild.style.transform' in t
t = t.replace('el.firstChild.style.transform', 'el.style.transform="translateY("+(Math.sin(real*1.5)*7)+"px)";\n    el.lastChild.firstChild.style.transform')
Path('plantilla.tpl').write_text(t, encoding='utf-8')
