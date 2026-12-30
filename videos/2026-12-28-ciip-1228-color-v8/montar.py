"""v8: color natural, fotos reales en la media pantalla inferior detrás de la persona, sin íconos, Montserrat."""
from pathlib import Path
def ed(s, a, b):
    assert a in s, a
    return s.replace(a, b, 1)
def cortar(s, a, b, nuevo):
    i, j = s.index(a), s.index(b); return s[:i] + nuevo + s[j:]

g = Path('generar.py').read_text(encoding='utf-8')
g = cortar(g, 'def cartel(', 'palabras = "".join(', '''# [desde, hasta, foto] en la media pantalla inferior
FOTOS = [[0.0,3.55,"anonuevo"], [3.57,5.22,"pila"], [5.24,6.22,"arbol"], [6.24,7.18,"regalo"], [7.2,7.87,"ropa"],
         [7.89,8.78,"chocolatada"], [8.8,11.45,"anonuevo"], [12.29,13.57,"huevo"], [27.98,32.12,"presupuesto"], [33.66,37.32,"aprender"]]
FOTOS = [f for f in FOTOS if Path(f"assets/fotos/{f[2]}.jpg").is_file()]
def cartel(i, a, b, e):
    tam = min(150, int(940 / (len(b) * 0.70)))
    return (f'<div class="pal {e}" id="p{i}"><svg width="1080" height="1920" viewBox="0 0 1080 1920">'
            f'<text class="s" x="540" y="1440" text-anchor="middle">{a}</text>'
            f'<text class="g" x="540" y="{1470 + tam}" text-anchor="middle" style="font-size:{tam}px">{b}</text></svg></div>')
''')
g = ed(g, 'import json', 'import json\nfrom pathlib import Path')
g = ed(g, 'datos = json.dumps(dict(', 'fotos = "".join(f\'<div class="foto" id="f_{i}"><img src="assets/fotos/{f[2]}.jpg" alt=""></div>\' for i, f in enumerate(FOTOS))\ndatos = json.dumps(dict(F=FOTOS, ')
g = ed(g, 'DATOS=datos, ', 'DATOS=datos, FOTOS=fotos, ')
Path('generar.py').write_text(g, encoding='utf-8')

t = Path('plantilla.tpl').read_text(encoding='utf-8')
# fuera nube, huevo dibujado, íconos y marco azul
t = cortar(t, '    <svg id="nube"', '    <div id="personaZ">', '    <div id="fotos">%%FOTOS%%</div>\n')
t = ed(t, 'data-duration="11.45" data-track-index="1"', 'data-duration="%%CORTE%%" data-track-index="1"')
i = t.index('    <img id="huevo"'); t = t[:i] + t[t.index('\n', i) + 1:]
i, j = t.index('    <div id="cortes">'), 0; j = t.index('\n', i) + 1; cortes = t[i:j]; t = t[:i] + t[j:]
t = ed(t, '    %%PALABRAS%%', cortes + '    %%PALABRAS%%')
t = ed(t, '  <div id="marcoluz"></div>\n', '')
t = cortar(t, '  $("marcoluz").style.opacity', '  var gris=', '')
t = cortar(t, '  // nube de pensamientos', '  X.P.forEach', '''  X.F.forEach(function(f,n){
    var el=$("f_"+n), huevo=f[2]==="huevo", tt=huevo?real:t, a=f[0], b=huevo?X.PE+X.PA:f[1];
    if(tt<a||tt>=b){el.style.opacity=0;return}
    el.style.opacity=(n===0?1:paso(tt,a,0.28))*(1-paso(tt,b-0.18,0.18))*0.97;
    el.firstChild.style.transform="scale("+(1.04+0.07*paso(tt,a,b-a))+") translateY("+((1-sale(paso(tt,a,0.45)))*40)+"px)";
  });
''')
# tipografía de marca, mismo borde difuminado
t = ed(t, '.pal .s{font-family:"CartelSerif";font-size:76px}', '.pal .s{font-family:"Montserrat";font-weight:700;font-size:58px}')
t = ed(t, '.pal .g{font-family:"Cartel";font-size:184px}', '.pal .g{font-family:"Montserrat";font-weight:900}')
t = ed(t, '#marco{', '''#fotos{position:absolute;inset:0}
.foto{position:absolute;left:0;top:860px;width:1080px;height:1060px;overflow:hidden;opacity:0;
 -webkit-mask-image:linear-gradient(to bottom,transparent 0,rgba(0,0,0,.55) 14%,#000 34%);mask-image:linear-gradient(to bottom,transparent 0,rgba(0,0,0,.55) 14%,#000 34%)}
.foto img{width:100%;height:100%;object-fit:cover;transform-origin:50% 60%}
#marco{''')
t = ed(t, 'var CUTS=', 'var CUTS=')
Path('plantilla.tpl').write_text(t, encoding='utf-8')
