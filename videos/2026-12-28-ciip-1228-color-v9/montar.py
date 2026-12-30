"""v9: fotos arriba y detrás de la persona solo durante la voz en off; un ícono por idea cuando ella habla."""
from pathlib import Path
import re
def ed(s, a, b):
    assert a in s, a
    return s.replace(a, b, 1)
g = Path('generar.py').read_text(encoding='utf-8')
a = g.index('FOTOS = [['); b = g.index('FOTOS = [f for f')
g = g[:a] + '''FOTOS = [[0.0,3.55,"anonuevo"], [3.57,5.22,"pila"], [5.24,6.22,"arbol"], [6.24,7.18,"regalo"], [7.2,7.87,"ropa"],
         [7.89,8.78,"chocolatada"], [8.8,11.45,"cena"], [12.29,13.57,"huevo"]]
''' + g[b:]
g, n = re.subn(r'(?m)^ICONOS = .*$', 'ICONOS = ' + repr([
    [13.7,16.0,"pregunta",170,560,260], [16.06,18.6,"bolsa",170,600,260], [19.73,22.03,"tarjeta",170,600,280],
    [23.36,25.32,"billetes",170,600,260], [25.36,26.62,"alerta",910,600,260], [28.0,30.28,"moneda",170,520,260],
    [30.65,32.12,"barras",910,520,260], [32.5,33.64,"bolsa",170,520,260], [33.7,37.32,"birrete",910,520,280],
    [37.4,38.9,"chat",170,520,260]]), g); assert n == 1
Path('generar.py').write_text(g, encoding='utf-8')
t = Path('plantilla.tpl').read_text(encoding='utf-8')
# fotos arriba, detrás de la persona
i = t.index('    <div id="fotos">'); j = t.index('\n', i) + 1; t = t[:i] + t[j:]
t = ed(t, '    <div id="cortes">', '''    <div id="fotos">%%FOTOS%%</div>
    <div id="personaZ"><video id="persona" class="clip" src="assets/persona.webm" data-start="0" data-duration="%%CORTE%%" data-track-index="1" muted playsinline></video></div>
    <div id="cortes">''')
t = ed(t, '#fotos{position:absolute;inset:0}', '#fotos{position:absolute;inset:0}\n#personaZ{position:absolute;inset:0;transform-origin:540px 520px}')
a = t.index('.foto{position'); b = t.index('.foto img{')
t = t[:a] + '''.foto{position:absolute;left:0;top:0;width:1080px;height:1120px;overflow:hidden;opacity:0;
 -webkit-mask-image:linear-gradient(to bottom,transparent 6%,#000 26%,#000 68%,transparent 100%);mask-image:linear-gradient(to bottom,transparent 6%,#000 26%,#000 68%,transparent 100%)}
''' + t[b:]
t = ed(t, '$("fondoZ").style.transform="scale("+zp+")";', '$("fondoZ").style.transform="scale("+zp+")"; $("personaZ").style.transform="scale("+zp+")";')
t = ed(t, '  X.F.forEach', '  $("personaZ").style.filter=$("fondoZ").style.filter;\n  X.F.forEach')
t, n = re.subn(r'\.ico\{([^}]*)filter:[^}]*\}', r'.ico{\1filter:drop-shadow(0 14px 18px rgba(0,0,0,.4))}', t); assert n == 1
Path('plantilla.tpl').write_text(t, encoding='utf-8')
