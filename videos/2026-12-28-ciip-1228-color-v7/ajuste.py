from pathlib import Path
def ed(f, a, b):
    s = Path(f).read_text(encoding='utf-8'); assert a in s, a; Path(f).write_text(s.replace(a, b, 1), encoding='utf-8')
g = Path('generar.py').read_text(encoding='utf-8')
a = g.index('PENSAR = ['); b = g.index(']]', a) + 2
g = g[:a] + '''PENSAR = [
 [0.25,3.5,"estrella",170,250,240], [1.2,3.5,"chat",420,185,210], [2.2,3.5,"estrella",135,470,170],
 [3.6,5.2,"regalo",180,270,270], [4.0,5.2,"tarjeta",440,190,240],
 [5.3,11.45,"calendario_dic",340,180,200], [6.24,11.45,"regalo",140,280,230], [7.2,11.45,"polo",540,190,190],
 [7.9,11.45,"taza",125,490,210], [8.85,11.45,"estrella",215,120,140], [9.96,11.45,"estrella",460,100,120]]''' + g[b:]
g = g.replace('[12.29,13.5,"arroz con","HUEVO",""]', '[12.29,13.57,"arroz con","HUEVO",""]')
assert '13.57,"arroz' in g
g = g.replace('ico = [i for i', 'ico = [i for i') 
import re
g, n = re.subn(r"\[11\.52, 13\.5, 'calendario_ene'", "[11.52, 13.3, 'calendario_ene'", g); assert n == 1
Path('generar.py').write_text(g, encoding='utf-8')
ed('plantilla.tpl', 'id="ng" x1="0" y1="0" x2="0" y2="1"', 'id="ng" gradientUnits="userSpaceOnUse" x1="0" y1="160" x2="0" y2="800"')
ed('plantilla.tpl', '<g id="globo">', '<g transform="translate(0,-125)"><g id="globo">')
ed('plantilla.tpl', '</g><g id="burbujas"', '</g></g><g id="burbujas" transform="translate(0,-110)"')
ed('plantilla.tpl', 'cx=700-160*z, cy=520+90*z, sc=(0.25+0.75*rebote(paso(e,0,0.35)))*(0.82+0.3*z)', 'cx=560-160*z, cy=350+10*z, sc=(0.25+0.75*rebote(paso(e,0,0.35)))*(0.62+0.1*z)')
