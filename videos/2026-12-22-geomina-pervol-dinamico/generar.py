"""Genera index.html y las composiciones: un solo texto (palabras clave) e íconos sobre el dedo."""
import json
import subprocess
from pathlib import Path

from fondo import GUION

P = Path('.')
cuerpo, fin = 48.321, 3.5
total = round(cuerpo + fin, 3)
GIRO = """function giro(el,a,b,o){for(var k=0;a+k/24<b;k++){var f=(k+(o||0))%48;tl.set(el,{backgroundPosition:((f%8)/7*100)+"% "+(Math.floor(f/8)/5*100)+"%"},a+k/24);}}"""
CSS3D = '.i3{width:100%;height:100%;background-size:800% 600%;background-repeat:no-repeat}'


def i3(n):
    return f'<div class="i3" style="background-image:url(assets/i3d/{n}.webp)"></div>'


def pagina(nombre, css, cuerpo_html, js):
    (P / f'compositions/{nombre}.html').write_text(f'''<template>
<style>
{css}
</style>
<div id="root" data-composition-id="{nombre}" data-width="1080" data-height="1920">
{cuerpo_html}
</div>
<script>
(function(){{
  var tl=gsap.timeline({{paused:true}});
  {GIRO}
{js}
  window.__timelines=window.__timelines||{{}};window.__timelines["{nombre}"]=tl;
}})();
</script>
</template>''', encoding='utf-8')


# ---- palabras clave: el único texto en pantalla ----
T = [(0.0, 4.75, ['PERFORACIÓN', 'Y VOLADURA <em>4.0</em>']), (7.04, 8.65, ['CERRANDO', '<em>MATRÍCULAS</em>']),
     (8.68, 10.7, ['ÚLTIMOS', '<em>CUPOS</em>']), (12.38, 13.95, ['MALLAS DE', '<em>PERFORACIÓN</em>']),
     (14.0, 15.75, ['OPTIMIZAR', '<em>VOLADURA</em>']), (15.78, 16.98, ['<em>SUPERFICIAL</em>']),
     (17.0, 17.7, ['<em>SUBTERRÁNEA</em>']), (17.73, 19.1, ['<em>VIBRACIONES</em>']), (19.15, 20.4, ['<em>COSTOS</em>']),
     (20.45, 23.3, ['<em>RESULTADOS</em>']), (23.4, 25.7, ['<em>HERRAMIENTAS</em>']), (34.25, 36.8, ['BENEFICIO', '<em>GRATIS</em>']),
     (36.85, 38.9, ['<em>FORMACIÓN</em>']), (39.2, 41.5, ['PERFIL', '<em>PROFESIONAL</em>']), (41.55, 44.95, ['SECTOR', '<em>MINERO</em>']),
     (45.0, 46.7, ['EL <em>MOMENTO</em>']), (46.75, 48.32, ['¿ASEGURAMOS', 'TU <em>MATRÍCULA?</em>'])]
bloques = ''.join(f'<div class="t" id="t{i}">' + ''.join(f'<p class="l">{l}</p>' for l in ls) + '</div>' for i, (_, _, ls) in enumerate(T))
pagina('escena', '''  #root{position:absolute;inset:0;overflow:hidden;font-family:"Montserrat",sans-serif;color:#fff;pointer-events:none}
  .t{position:absolute;left:30px;right:30px;top:236px;text-align:center;visibility:hidden}
  .l{font-size:88px;font-weight:900;font-style:italic;line-height:1.02;white-space:nowrap;-webkit-text-stroke:14px #092a60;paint-order:stroke fill;text-shadow:0 8px 0 rgba(5,22,52,.55)}
  .l em{color:#4dc4d3;font-style:inherit}''', bloques, f'''  {json.dumps([[a, b] for a, b, _ in T])}.forEach(function(x,i){{
    var el=document.getElementById("t"+i),a=x[0],b=x[1],l=el.querySelectorAll(".l");
    tl.set(el,{{visibility:"visible"}},a);
    if(i>0) tl.fromTo(l,{{opacity:0,y:50,scale:1.5}},{{opacity:1,y:0,scale:1,duration:0.28,ease:"back.out(2)",stagger:0.08,immediateRender:false}},a);
    else tl.fromTo(l,{{scale:1.1}},{{scale:1,duration:0.4,ease:"power3.out"}},0);
    if(b<48){{ tl.to(el,{{opacity:0,y:-40,duration:0.1}},b-0.1); tl.set(el,{{visibility:"hidden"}},b); }}
  }});''')

# ---- íconos: uno distinto por gesto, sobre la punta del dedo y siguiéndola ----
M = json.loads((P / 'manos.json').read_text())
marcas = ''.join(f'<div class="m" id="m{i}" data-layout-allow-overflow><i></i><b>{i3(e["ic"])}</b></div>' for i, e in enumerate(M))
pagina('manos', f'''  #root{{position:absolute;inset:0;overflow:hidden;pointer-events:none}}
  .m{{position:absolute;left:-110px;top:-110px;width:220px;height:220px;visibility:hidden}} {CSS3D}
  .m i{{position:absolute;inset:-5px;background:radial-gradient(circle,rgba(5,22,52,.55) 0%,rgba(5,22,52,.3) 40%,rgba(5,22,52,0) 70%)}}
  .m b{{position:absolute;inset:0;filter:drop-shadow(0 12px 12px rgba(5,22,52,.7))}}''', marcas, f'''  {json.dumps([[e['a'], e['b'], e['camino']] for e in M])}.forEach(function(x,i){{
    var el=document.getElementById("m"+i),a=x[0],b=x[1],c=x[2],g=el.querySelector("b");
    tl.set(el,{{visibility:"visible",x:c[0][1],y:c[0][2]}},a);
    for(var k=1;k<c.length;k++) tl.to(el,{{x:c[k][1],y:c[k][2],duration:Math.max(c[k][0]-c[k-1][0],0.01),ease:"none"}},c[k-1][0]);
    giro(el.querySelector(".i3"),a,b,i*5);
    tl.fromTo(g,{{scale:0,rotation:-50}},{{scale:1,rotation:0,duration:0.3,ease:"back.out(2.6)",immediateRender:false}},a);
    if(b<48){{ tl.to(el,{{opacity:0,duration:0.1}},b-0.1); tl.set(el,{{visibility:"hidden"}},b); }}
  }});''')

# ---- cierre ----
logos = ''.join(f'<div class="lg">{i3(n)}</div>' for n in ['jk', 'sh', 'de', 'pb', 'py'])
pagina('cierre', f'''  #root{{position:absolute;inset:0;overflow:hidden;font-family:"Montserrat",sans-serif;color:#fff;background:#092a60}}
  #ci-fondo{{position:absolute;inset:-40px;background:url("assets/fondo-cierre.jpg") center/cover;filter:brightness(.34) blur(4px)}}
  #ci-velo{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(9,42,96,.8),rgba(9,42,96,.55) 50%,rgba(5,22,52,.95))}}
  #root p{{position:absolute;left:50px;right:50px;text-align:center}}
  #ci-logo{{position:absolute;left:220px;top:210px;width:640px}}
  #ci-pre{{top:470px;font-size:38px;font-weight:800;letter-spacing:.1em;color:#4dc4d3}}
  #ci-prog{{top:535px;font-size:84px;font-weight:900;font-style:italic;line-height:1.08}}
  #ci-sub{{top:830px;font-size:34px;font-weight:700}}
  #ci-logos{{position:absolute;left:40px;right:40px;top:930px;display:flex;justify-content:space-between}}
  .lg{{width:200px;height:200px;margin:-8px -6px}} {CSS3D}
  .dato{{position:absolute;top:1170px;width:440px;text-align:center}} .dato b{{display:block;font-size:130px;font-weight:900;line-height:1;color:#4dc4d3}} .dato span{{display:block;font-size:36px;font-weight:700}}
  #ci-cta{{top:1400px;font-size:74px;font-weight:900;font-style:italic;white-space:nowrap}}
  #ci-wa{{top:1520px;font-size:40px;font-weight:700;color:#4dc4d3}}
  #ci-cgb{{position:absolute;left:350px;top:1660px;width:380px}}
  #ci-barra{{position:absolute;left:-200px;top:0;width:1500px;height:1920px;background:#4dc4d3;transform:skewX(-12deg)}}''', f'''  <div id="ci-fondo" data-layout-allow-overflow data-layout-ignore></div><div id="ci-velo"></div>
  <img id="ci-logo" src="assets/marca/geomina-horizontal-blanco.png" alt="GEOMINA LATAM">
  <p id="ci-pre">ESPECIALÍZATE EN</p>
  <p id="ci-prog">PERFORACIÓN<br>Y VOLADURA 4.0</p>
  <p id="ci-sub">Diseño, simulación y optimización para minería</p>
  <div id="ci-logos">{logos}</div>
  <div class="dato" style="left:80px"><b>350</b><span>horas</span></div>
  <div class="dato" style="left:560px"><b>10</b><span>certificados</span></div>
  <p id="ci-cta">¡INSCRÍBETE AHORA!</p>
  <p id="ci-wa">Escríbenos por WhatsApp</p>
  <img id="ci-cgb" src="assets/marca/cgb-horizontal-blanco.png" alt="CGB Academy">
  <div id="ci-barra" data-layout-allow-overflow data-layout-ignore></div>''', '''  document.querySelectorAll("#ci-logos .i3").forEach(function(e,i){giro(e,0,3.5,i*9);});
  tl.fromTo("#ci-barra",{x:-1700},{x:1700,duration:0.55,ease:"power3.inOut"},0);
  tl.fromTo("#ci-fondo",{scale:1},{scale:1.12,duration:3.5,ease:"none"},0);
  tl.fromTo("#ci-logo",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:0.35,ease:"power4.out"},0.15);
  tl.fromTo("#ci-pre",{opacity:0,x:-80},{opacity:1,x:0,duration:0.25},0.25);
  tl.fromTo("#ci-prog",{opacity:0,y:60,scale:1.2},{opacity:1,y:0,scale:1,duration:0.35,ease:"back.out(2)"},0.32);
  tl.fromTo("#ci-sub",{opacity:0},{opacity:1,duration:0.25},0.55);
  tl.fromTo(".lg",{scale:0,rotation:-30},{scale:1,rotation:0,duration:0.3,ease:"back.out(2.5)",stagger:0.08},0.6);
  tl.fromTo(".dato",{opacity:0,y:50},{opacity:1,y:0,duration:0.3,ease:"back.out(2)",stagger:0.12},1.0);
  tl.fromTo("#ci-cta",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:0.3,ease:"power4.out"},1.3);
  tl.fromTo("#ci-wa",{opacity:0,y:20},{opacity:1,y:0,duration:0.25},1.2);
  tl.fromTo("#ci-cgb",{opacity:0},{opacity:1,duration:0.3},1.6);
  tl.to("#ci-cta",{scale:1.06,duration:0.35,yoyo:true,repeat:3,ease:"sine.inOut"},1.85);''')


# ---- cámara: zoom a cada gesto ----
def foco(t, z, fx, fy, icono_y):
    x = max(1080 * (1 - z), min(0, 540 - z * fx))
    # el ícono queda bajo el texto y la cabeza no sube hasta él
    y = max(1920 * (1 - z), min(0, 930 - z * fy), min(0, 560 - z * (icono_y - 100)), min(0, 520 - 630 * z))
    return [round(t, 3), z, round(x, 1), round(y, 1)]


zooms = [[0.0, 1.0, 0, 0]]
for k, e in enumerate(M):
    medio = e['camino'][len(e['camino']) // 2]
    ix, iy = medio[1], medio[2]
    cara = 540, 800
    z = 1.3 if iy > 950 else 1.4
    fx, fy = ix * 0.75 + cara[0] * 0.25, iy * 0.75 + cara[1] * 0.25
    zooms.append(foco(e['a'], z, fx, fy, iy))
    sig = M[k + 1]['a'] if k + 1 < len(M) else cuerpo
    if sig - e['b'] > 0.45:
        zooms.append([round(e['b'], 3), 1.03, -16.2, -28.8])
        hueco = sig - e['b']
        if hueco > 2.6:                                       # tramos sin gestos: un acercamiento suave
            zooms.append([round(e['b'] + hueco / 2, 3), 1.14, -75.6, -110])

# ---- principal ----
cortes = [a for a, _, _ in GUION] + [cuerpo]
barridos = [10.72, 32.5, 39.0]
sfx = [('swoosh-texto-1', 0.0, .12), ('swoosh-texto-3', 4.8, .10), ('check-suave', 35.0, .16), ('whoosh-medio-1', 48.15, .18), ('ding-2', 49.6, .12)]
sfx += [('whoosh-medio-1', t - 0.06, .16) for t in (10.72, 32.5, 39.0)]
sfx += [(['pop-5', 'pop-2', 'pop-4'][i % 3], e['a'], .17) for i, e in enumerate(M)]
dur = {n: float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                f'assets/sfx/{n}.wav'], capture_output=True, text=True).stdout) for n, _, _ in sfx}
au = ''.join(f'<audio id="s{i}" class="clip" src="assets/sfx/{n}.wav" data-start="{t:.3f}" data-duration="{min(dur[n], total-t):.2f}" data-track-index="{10+i}" data-volume="{v}"></audio>\n'
             for i, (n, t, v) in enumerate(sfx))


def comp(i, d, start=0, track=2):
    return f'<div id="{i}" data-composition-id="{i}" data-composition-src="compositions/{i}.html" data-start="{start}" data-duration="{d}" data-track-index="{track}" data-track-kind="graphics" data-width="1080" data-height="1920"></div>'


(P / 'index.html').write_text(f'''<!doctype html>
<html lang="es" data-resolution="portrait">
<head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
  @font-face{{font-family:"Montserrat";src:url("assets/fonts/Montserrat-Variable.ttf") format("truetype");font-weight:100 900}}
  *{{margin:0;padding:0;box-sizing:border-box}}
  html,body{{width:1080px;height:1920px;overflow:hidden;background:#092a60}}
  #root{{position:relative;width:100%;height:100%;font-family:"Montserrat",sans-serif;overflow:hidden}}
  #camara{{position:absolute;inset:0;transform-origin:0 0;z-index:1}}
  #camara video{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
  #base{{z-index:1;filter:brightness(.8) saturate(1.05)}} #persona{{z-index:3}} #manos{{position:absolute;inset:0;z-index:4}}
  #velo{{position:absolute;inset:0;z-index:2;background:linear-gradient(180deg,rgba(5,22,52,.92) 0%,rgba(5,22,52,.72) 20%,rgba(5,22,52,0) 33%,rgba(5,22,52,0) 76%,rgba(5,22,52,.45) 100%)}}
  #barrido{{position:absolute;left:0;top:-100px;width:520px;height:2120px;z-index:2;background:linear-gradient(90deg,rgba(77,196,211,0),#4dc4d3 35%,#fff 50%,#4dc4d3 65%,rgba(77,196,211,0));transform:translateX(-900px) skewX(-14deg);opacity:.9}}
  #escena{{position:absolute;inset:0;z-index:3}} #logo{{position:absolute;left:330px;top:80px;width:420px;z-index:4}}
  #cierre{{position:absolute;inset:0;z-index:7}}
</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
  <div id="camara">
    <video id="base" class="clip" src="assets/mina.mp4" data-start="0" data-duration="{cuerpo}" data-track-index="0" muted playsinline></video>
    <div id="velo" data-layout-ignore></div>
    <div id="barrido" data-layout-allow-overflow data-layout-ignore></div>
    <video id="persona" class="clip" src="assets/persona.webm" data-start="0" data-duration="{cuerpo}" data-track-index="3" muted playsinline></video>
    {comp('manos', cuerpo, track=2)}
  </div>
  {comp('escena', cuerpo, track=6)}
  <img id="logo" class="clip" src="assets/marca/geomina-horizontal-blanco.png" alt="GEOMINA LATAM" data-start="0" data-duration="{cuerpo}" data-track-index="4">
  <audio id="voz" class="clip" src="assets/presentador.mp4" data-start="0" data-duration="{cuerpo}" data-track-index="5" data-volume="1"></audio>
  <audio id="musica" class="clip" src="assets/musica.wav" data-start="0" data-duration="{total}" data-track-index="8" data-volume="0.11"></audio>
  {au}
  {comp('cierre', fin, start=cuerpo, track=9)}
</div>
<script>
  window.__timelines=window.__timelines||{{}};
  var m=(window.__timelines["main"]=gsap.timeline({{paused:true}}));
  var Z={zooms};
  Z.forEach(function(k,i){{
    var t=k[0],z=k[1],x=k[2],y=k[3],fin=i+1<Z.length?Z[i+1][0]:{cuerpo},d=fin-t,r=Math.min(0.3,d*0.6);
    var z2=z*1.03,c=1.03,x2=Math.max(1080*(1-z2),Math.min(0,540-(540-x)*c)),y2=Math.max(1920*(1-z2),Math.min(0,960-(960-y)*c));
    if(i===0) m.set("#camara",{{scale:z,x:x,y:y}},0); else m.to("#camara",{{scale:z,x:x,y:y,duration:r,ease:"expo.out"}},t);
    var t0=i===0?0:t+r;
    m.to("#camara",{{scale:z2,x:x2,y:y2,duration:Math.max(fin-t0-0.001,0.01),ease:"none"}},t0);
  }});
  var tm={cortes};
  for(var j=0;j<tm.length-1;j++){{m.fromTo("#base",{{scale:j%2?1.16:1.03,x:j%2?-24:0}},{{scale:j%2?1.04:1.15,x:j%2?0:22,duration:tm[j+1]-tm[j],ease:"none",immediateRender:j===0}},tm[j]);}}
  {barridos}.forEach(function(t){{m.fromTo("#barrido",{{x:-900,skewX:-14}},{{x:1600,skewX:-14,duration:0.42,ease:"power2.inOut",immediateRender:false}},t);}});
</script>
</body></html>''', encoding='utf-8')
print('ok', len(M), 'gestos', len(zooms), 'movimientos de cámara')
