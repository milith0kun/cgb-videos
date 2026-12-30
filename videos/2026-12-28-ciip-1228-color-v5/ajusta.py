from pathlib import Path
def ed(s, a, b):
    assert a in s, a
    return s.replace(a, b, 1)
g = Path('generar.py').read_text(encoding='utf-8')
a, b = g.index('CORTES = ['), g.index('\n', g.index('CORTES = ['))
g = g[:a] + 'CORTES = [[12.7,"disolver"],[18.63,"disolver"],[26.63,"disolver"],[38.93,"disolver"],[40.47,"cierre"]]' + g[b:]
Path('generar.py').write_text(g, encoding='utf-8')
t = Path('plantilla.tpl').read_text(encoding='utf-8')
t = ed(t, '    %%PALABRAS%%', '''    <div id="cortes"><img id="c0" src="assets/cortes/c0.jpg" alt=""><img id="c1" src="assets/cortes/c1.jpg" alt=""><img id="c2" src="assets/cortes/c2.jpg" alt=""><img id="c3" src="assets/cortes/c3.jpg" alt=""></div>
    %%PALABRAS%%''')
t = ed(t, '.pal{z-index:5;', '#cortes img{position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0;transform-origin:540px 520px}\n.pal{z-index:5;')
a, b = t.index("  var p=PL[i], fin="), t.index('  $("marcoluz").style.opacity')
t = t[:a] + '''  var suave=function(k){return k*k*(3-2*k)};
  var p=PL[i], fin=i<PL.length-1?PL[i+1][0]:X.CORTE, k=paso(t,p[0],fin-p[0]);
  var esc=function(q){return 1+(q-1)*0.7}, zp=esc(p[1]+(p[2]-p[1])*k);
  var corte=CUTS.indexOf(p[0])>=0;
  // dentro de la misma toma, el cambio de encuadre se desliza en vez de saltar
  if(i&&!corte) zp=esc(PL[i-1][2])+(zp-esc(PL[i-1][2]))*suave(paso(t,p[0],0.6));
  if(corte) zp+=0.035*(1-sale(paso(t,p[0],0.8)));
  $("grupo").style.transform="scale("+zp+")"; $("fondoZ").style.transform="scale("+zp+")";
  CUTS.forEach(function(c,n){
    var el=$("c"+n), d=t-c, j=0; while(j<PL.length-1&&c-0.01>=PL[j+1][0]) j++;
    if(d<0||d>=0.5){el.style.opacity=0;return}
    el.style.opacity=1-suave(d/0.5);
    el.style.transform="scale("+(esc(PL[j][2])+0.03*suave(d/0.5))+")";
    el.style.filter=n===0?"saturate(0) contrast(1.12)":"none";
  });
''' + t[b:]
a, b = t.index('  cam.style.transform="translate('), t.index('  X.P.forEach')
t = t[:a] + '''  var gris=paso(t,11.5,0.3)*(t<12.7?1:0);
  $("fondoZ").style.filter="saturate("+(1-gris)+") contrast("+(1+0.12*gris)+")";
''' + t[b:]
t = ed(t, 'var cam=$("camara"), x0=0;', 'var CUTS=[12.7,18.63,26.63,38.93];')
t = ed(t, 'var fk=paso(t,X.CORTE,0.2);', 'var fk=paso(t,X.CORTE-0.1,0.55); fk=fk*fk*(3-2*fk);')
t = ed(t, '$("logoC").style.opacity=1-paso(t,X.CORTE,0.1);', '$("logoC").style.opacity=1-paso(t,X.CORTE-0.1,0.3);')
Path('plantilla.tpl').write_text(t, encoding='utf-8')
s = Path('audio.py').read_text(encoding='utf-8')
quita = [l for l in s.split('\n') if l.startswith('ff_m = ') or l.startswith("m = leer('assets/tmp/musica.wav')") or l.startswith('g = np.interp(')]
assert len(quita) == 3
s = '\n'.join(l for l in s.split('\n') if l not in quita)
s = ed(s, 'x = voz + fx * .8 + mus * g[:, None]', 'x = voz + fx * .8')
s = ed(s, 'whoosh(), .1,', 'whoosh(.55), .055,')
a, b = s.index('pon(.02, boom()'), s.index("v = leer('assets/tmp/voz.wav')")
s = s[:a] + s[b:]
s = s.replace('música baja', 'sin música')
Path('audio.py').write_text(s, encoding='utf-8')
