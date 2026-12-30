from pathlib import Path
import re
def ed(f, a, b):
    s = Path(f).read_text(encoding='utf-8'); assert a in s, a; Path(f).write_text(s.replace(a, b, 1), encoding='utf-8')
g = Path('generar.py').read_text(encoding='utf-8')
a = g.index('FOTOS = [['); b = g.index('FOTOS = [f for f')
g = g[:a] + '''FOTOS = [[0.0,3.55,"anonuevo"], [3.57,5.22,"pila"], [5.24,6.22,"arbol"], [6.24,7.18,"regalo"], [7.2,7.87,"ropa"],
         [7.89,8.78,"chocolatada"], [8.8,11.45,"cena"], [12.29,13.57,"huevo"], [18.93,23.32,"tarjeta"],
         [27.98,32.12,"presupuesto"], [33.66,37.32,"aprender"]]
''' + g[b:]
g, n = re.subn(r'(?m)^ICONOS = .*$', 'ICONOS = []', g); assert n == 1
Path('generar.py').write_text(g, encoding='utf-8')
t = Path('plantilla.tpl').read_text(encoding='utf-8')
i = t.index('    <div id="personaZ">'); t = t[:i] + t[t.index('\n', i) + 1:]
i = t.index('    <div id="fotos">'); j = t.index('\n', i) + 1; fotos = t[i:j]; t = t[:i] + t[j:]
t = t.replace('    %%PALABRAS%%', fotos + '    %%PALABRAS%%', 1)
t = t.replace(' $("personaZ").style.transform="scale("+zp+")";', '').replace('  $("personaZ").style.filter=$("fondoZ").style.filter;\n', '')
assert 'personaZ").' not in t
t = t.replace('top:860px;width:1080px;height:1060px', 'top:980px;width:1080px;height:940px')
t = t.replace('transparent 0,rgba(0,0,0,.55) 14%,#000 34%', 'transparent 0,rgba(0,0,0,.6) 16%,#000 36%')
Path('plantilla.tpl').write_text(t, encoding='utf-8')
