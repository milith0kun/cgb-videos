"""Escribe index.html (marcado estático; el movimiento está en assets/escena.js)."""
import pathlib
P = pathlib.Path(__file__).parent
ic = lambda g, s, a="#4dc4d3", b="#146287": f'data-icono="{g},{s},{a},{b}"'

orbes = "".join(f'<div class="orb" {ic(g,170)}></div>' for g in ["bars","brain","db","chat","bolt","spark","cert","rocket"])

barras = "".join(f'<rect class="barra" x="{60+i*70}" y="{340-h}" width="48" height="{h}" rx="12" fill="{c}"/>'
                 for i,(h,c) in enumerate([(90,"#146287"),(140,"#146287"),(120,"#146287"),(200,"#146287"),(260,"#4dc4d3")]))
ventas = f'<svg viewBox="0 0 440 420" width="440" height="420">{barras}<path class="linea" d="M60 230 L150 170 L225 190 L300 105 L400 40" fill="none" stroke="#092a60" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="700"/><path d="M350 30 L412 28 L405 90" fill="none" stroke="#092a60" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/><path d="M40 352 H420" stroke="#092a60" stroke-width="10" stroke-linecap="round"/></svg>'

nodos = [(80,90),(230,40),(370,120),(150,220),(310,260),(70,340),(240,380),(390,350)]
red = f'<svg viewBox="0 0 440 440" width="440" height="440"><path class="linea" d="M80 90 L230 40 L370 120 L310 260 L150 220 L80 90 M150 220 L70 340 L240 380 L310 260 L390 350" fill="none" stroke="#146287" stroke-width="9" stroke-linejoin="round" stroke-dasharray="1400"/>' + "".join(
    f'<circle class="nodo" cx="{x}" cy="{y}" r="{38 if i in (3,4) else 27}" fill="{"#092a60" if i in (3,4) else "#4dc4d3"}" stroke="#fff" stroke-width="8"/>' for i,(x,y) in enumerate(nodos)) + \
    '<g class="nodo" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><path d="M130 205h8l7 24h22l6-18h-32"/><path d="M148 238h1M164 238h1"/><path d="M292 248l12 12 22-24"/></g></svg>'

doc = '<svg viewBox="0 0 440 440" width="440" height="440"><rect x="60" y="30" width="270" height="360" rx="30" fill="#fff" stroke="#092a60" stroke-width="12"/>' + "".join(
    f'<rect class="renglon" x="100" y="{y}" width="{w}" height="22" rx="11" fill="{c}"/>' for y,w,c in [(84,190,"#092a60"),(136,150,"#146287"),(188,180,"#4dc4d3"),(240,120,"#146287")]) + \
    '<g class="engrane"><circle cx="340" cy="320" r="62" fill="none" stroke="#146287" stroke-width="30" stroke-dasharray="26 22.7"/><circle cx="340" cy="320" r="46" fill="#146287"/><circle cx="340" cy="320" r="18" fill="#fff"/></g></svg>' + \
    f'<div class="ok" style="position:absolute;left:-10px;top:270px" {ic("bolt",170,"#4dc4d3","#092a60")}></div>'

bot = '<svg viewBox="0 0 440 440" width="440" height="440"><path d="M220 80V30" stroke="#092a60" stroke-width="12" stroke-linecap="round"/><circle cx="220" cy="28" r="22" fill="#4dc4d3"/><rect x="70" y="80" width="300" height="240" rx="80" fill="#146287"/><rect x="110" y="125" width="220" height="150" rx="55" fill="#092a60"/><ellipse class="ojo" cx="170" cy="190" rx="22" ry="28" fill="#4dc4d3"/><ellipse class="ojo" cx="270" cy="190" rx="22" ry="28" fill="#4dc4d3"/><path d="M180 240q40 28 80 0" fill="none" stroke="#4dc4d3" stroke-width="10" stroke-linecap="round"/><rect x="34" y="160" width="36" height="90" rx="18" fill="#4dc4d3"/><rect x="370" y="160" width="36" height="90" rx="18" fill="#4dc4d3"/><path d="M110 420c5-60 50-80 110-80s105 20 110 80z" fill="#146287"/></svg>' + \
    f'<div class="msj" style="position:absolute;left:-60px;top:250px" {ic("chat",150)}></div><div class="msj" style="position:absolute;left:340px;top:0px" {ic("spark",140,"#146287","#092a60")}></div><div class="msj" style="position:absolute;left:340px;top:300px" {ic("cert",140)}></div>'

def caso(n, titulo, arte, x):
    return f'<div id="c{n}" class="capa"><div class="tit">{titulo}</div><div class="arte" style="left:{x}px"><div class="flot">{arte}</div></div></div>'

herr = [("power-bi.svg","Power BI"),("python.svg","Python"),("azure.svg","Azure Cloud"),("copilot-recorte.png","Copilot"),("n8n.svg","n8n")]
grandes = "".join(f'<div id="h{i}" class="capa"><div class="onda"></div><img class="logo{" ancho" if n=="n8n" else ""}" src="assets/software/{f}" alt="{n}"><b>{n}</b></div>' for i,(f,n) in enumerate(herr))
fila = "".join(f'<div id="r{i}" class="mini" style="left:{110+i*180}px"><img src="assets/software/{f}" alt="" style="{"width:118px" if n=="n8n" else ""}"></div>' for i,(f,n) in enumerate(herr))

sfx = [("whoosh/whoosh-medio-1",4.62,.5),("pop/pop-1",.35,.35),("pop/pop-2",1.15,.35),("pop/pop-3",1.95,.35),("pop/pop-doble",3.7,.5),
       ("swoosh/swoosh-texto-1",6.3,.45),("whoosh/whoosh-corto-1",7.52,.45),("whoosh/whoosh-corto-2",9.52,.45),("whoosh/whoosh-corto-3",11.28,.45),
       ("whoosh/whoosh-grave",14.05,.55),("pop/pop-4",15.6,.5),("whoosh/whoosh-medio-2",16.45,.45),("pop/pop-1",19.39,.4),("pop/pop-2",20.59,.4),("pop/pop-3",21.63,.4),
       ("swoosh/swoosh-texto-2",24.1,.45),("click/click-1",24.48,.5),("click/click-2",25.36,.5),("click/click-3",26.0,.5),("click/click-1",27.52,.5),("click/click-2",28.48,.5),
       ("whoosh/whoosh-medio-3",29.3,.45),("pop/pop-5",30.24,.55),("pop/pop-burbuja",32.32,.5),("whoosh/whoosh-largo-1",33.25,.45),("pop/pop-6",34.55,.5)]
audios = "".join(f'<audio id="sfx{i}" class="clip" src="assets/sfx/{f}.wav" data-start="{t}" data-duration="0.3" data-track-index="{10+i}" data-volume="{v}"></audio>\n' for i,(f,t,v) in enumerate(sfx))

html = f'''<!doctype html>
<html lang="es" data-resolution="portrait">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=1080, height=1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face {{ font-family:"Montserrat"; src:url("assets/fonts/Montserrat-Variable.ttf") format("truetype"); font-weight:100 900; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html,body {{ width:1080px; height:1920px; overflow:hidden; background:#092a60; }}
#root {{ position:relative; width:100%; height:100%; overflow:hidden; font-family:"Montserrat",sans-serif; color:#092a60; }}
.capa {{ position:absolute; left:0; top:0; width:1080px; height:1920px; opacity:0; visibility:hidden; pointer-events:none; }}
#camara {{ position:absolute; inset:0; }}
#f-claro {{ background:radial-gradient(900px 700px at 85% 22%,rgba(77,196,211,.34),transparent 70%),radial-gradient(800px 800px at 5% 78%,rgba(20,98,135,.20),transparent 70%),#f9fafb; }}
#f-noche {{ background:radial-gradient(900px 900px at 50% 48%,#146287,transparent 72%),#092a60; }}
.rejilla {{ position:absolute; left:0; top:-240px; width:1080px; height:2400px; background-image:linear-gradient(rgba(20,98,135,.10) 2px,transparent 2px),linear-gradient(90deg,rgba(20,98,135,.10) 2px,transparent 2px); background-size:90px 90px; }}
#f-noche .rejilla {{ background-image:linear-gradient(rgba(77,196,211,.16) 2px,transparent 2px),linear-gradient(90deg,rgba(77,196,211,.16) 2px,transparent 2px); }}
.particulas {{ position:absolute; inset:0; }} .particulas i {{ position:absolute; border-radius:50%; background:#4dc4d3; opacity:.45; }}
#persona {{ position:absolute; left:0; top:0; width:1080px; height:1920px; }}
.logo-top {{ position:absolute; left:330px; top:56px; width:420px; height:auto; opacity:0; }}
.abs {{ position:absolute; left:0; width:1080px; text-align:center; white-space:nowrap; }}
.t {{ font-weight:900; line-height:1; letter-spacing:-1px; }}
.blanco {{ color:#fff; }} .cian {{ color:#4dc4d3; }} .acero {{ color:#146287; }}
.tit {{ position:absolute; left:40px; top:300px; width:1000px; text-align:center; font-size:88px; font-weight:900; line-height:1.02; letter-spacing:-1px; }}
.tit em {{ font-style:normal; color:#146287; display:block; }}
.arte {{ position:absolute; top:610px; width:440px; height:440px; }} .flot {{ position:relative; }}
.burbuja {{ position:absolute; width:250px; height:130px; border-radius:60px; display:flex; gap:22px; align-items:center; justify-content:center; box-shadow:0 18px 40px rgba(9,42,96,.22); }}
.punto {{ width:26px; height:26px; border-radius:50%; background:#fff; display:block; }}
#gpt {{ position:absolute; left:820px; top:640px; width:200px; height:202px; border-radius:46px; box-shadow:0 24px 50px rgba(9,42,96,.35); }}
#anillo {{ position:absolute; left:790px; top:611px; width:260px; height:260px; border-radius:50%; border:12px solid #4dc4d3; opacity:0; }}
.orb {{ position:absolute; left:455px; top:1000px; width:170px; height:170px; }}
#halo {{ position:absolute; left:0; top:500px; width:1080px; height:1080px; }}
.sat {{ position:absolute; }}
.pilar {{ position:absolute; top:590px; width:340px; text-align:center; }} .pilar .ico {{ height:250px; }}
.pilar b {{ display:block; margin-top:18px; font-size:44px; font-weight:900; line-height:1.05; }}
#h0 .logo,#h1 .logo,#h2 .logo,#h3 .logo,#h4 .logo {{ position:absolute; left:400px; top:485px; width:280px; height:280px; object-fit:contain; }}
#h4 .logo.ancho {{ left:240px; width:600px; }}
.capa > b {{ position:absolute; left:0; top:800px; width:1080px; text-align:center; font-size:92px; font-weight:900; }}
.onda {{ position:absolute; left:370px; top:455px; width:340px; height:340px; border-radius:50%; border:12px solid #4dc4d3; opacity:0; }}
.mini {{ position:absolute; top:925px; width:140px; height:110px; display:flex; align-items:center; justify-content:center; }}
.mini img {{ width:96px; height:96px; object-fit:contain; }}
.diploma {{ position:absolute; top:710px; width:180px; height:180px; }}
#cta {{ position:absolute; left:130px; top:1250px; width:820px; height:170px; border-radius:90px; background:#4dc4d3; color:#092a60; display:flex; align-items:center; justify-content:center; font-size:58px; font-weight:900; box-shadow:0 20px 50px rgba(0,0,0,.35); }}
#velo {{ position:absolute; left:0; bottom:0; width:1080px; height:470px; background:linear-gradient(transparent,rgba(9,42,96,.6)); }}
#cintas i {{ position:absolute; top:-200px; width:900px; height:2320px; transform-origin:50% 50%; }}
#persianas i {{ position:absolute; top:0; width:136px; height:1920px; }}
#circulo {{ position:absolute; left:-640px; top:-220px; width:2360px; height:2360px; border-radius:50%; background:#4dc4d3; opacity:0; visibility:hidden; }}
#flash {{ position:absolute; inset:0; background:#fff; opacity:0; pointer-events:none; }}
#subtitulos {{ position:absolute; inset:0; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="37" data-width="1080" data-height="1920">
<audio id="voz" class="clip" src="assets/presentador.mp4" data-start="0" data-duration="34.08" data-track-index="3" data-volume="0.8"></audio>
<audio id="musica" class="clip" src="assets/musica.wav" data-start="0" data-duration="37" data-track-index="5" data-volume="0.11"></audio>
{audios}
<div id="camara" data-layout-allow-overflow>
 <div id="f-claro" class="capa" data-layout-ignore><div class="rejilla"></div><div class="particulas"></div></div>
 <div id="f-noche" class="capa" data-layout-ignore><div class="rejilla"></div><div class="particulas"></div></div>

 <div id="s4" class="capa">
  <svg id="halo" viewBox="0 0 1080 1080" data-layout-ignore><circle cx="540" cy="540" r="300" fill="none" stroke="#4dc4d3" stroke-width="10" stroke-dasharray="60 26"/><circle cx="540" cy="540" r="405" fill="none" stroke="#4dc4d3" stroke-width="5" opacity=".7" stroke-dasharray="4 30" stroke-linecap="round"/><circle cx="540" cy="540" r="500" fill="none" stroke="#146287" stroke-width="7"/></svg>
  <div id="t4a" class="abs t blanco" style="top:310px;font-size:104px">ESO SÍ ES</div>
  <div id="t4b" class="abs t cian" style="top:430px;font-size:118px;line-height:1.02">INTELIGENCIA<br>ARTIFICIAL</div>
  <div class="sat" style="left:40px;top:760px" {ic("brain",190)}></div><div class="sat" style="left:850px;top:760px" {ic("db",190)}></div>
  <div class="sat" style="left:50px;top:1150px" {ic("bars",170)}></div><div class="sat" style="left:860px;top:1150px" {ic("bolt",170)}></div>
 </div>
 <div id="s2" class="capa">{orbes}<div id="t2" class="abs t blanco" style="top:310px;font-size:122px;line-height:1.02">MIRA TODO<br><span class="cian">ESTO</span></div></div>

 <video id="persona" class="clip" src="assets/presentador-alpha.webm" data-start="0" data-duration="34.08" data-track-index="0" muted playsinline></video>

 <div id="s1" class="capa">
  <div class="abs t" style="top:300px;font-size:92px">¿LA IA ES</div>
  <div id="t1b" class="abs t acero" style="top:400px;font-size:92px">SOLO</div>
  <div id="t1c" class="abs t acero" style="top:496px;font-size:128px">CHATEAR?</div>
  <div id="b1" class="burbuja" style="left:40px;top:660px;background:#146287"><span class="punto"></span><span class="punto"></span><span class="punto"></span></div>
  <div id="b2" class="burbuja" style="left:40px;top:830px;background:#092a60"><span class="punto"></span><span class="punto"></span><span class="punto"></span></div>
  <div id="b3" style="position:absolute;left:850px;top:930px" {ic("chat",180)}></div>
  <div id="anillo"></div><img id="gpt" src="assets/software/chatgpt.png" alt="ChatGPT">
 </div>
 {caso(1,"PREDECIR<em>VENTAS</em>",ventas,70)}
 {caso(2,"DETECTAR PATRONES<em>DE CONSUMO</em>",red,570)}
 {caso(3,"AUTOMATIZAR<em>INFORMES</em>",doc,80)}
 {caso(4,"ASISTENTES<em>EMPRESARIALES</em><span style='display:block;font-size:68px'>INTELIGENTES</span>",bot,560)}

 <div id="s5" class="capa">
  <div id="t5a" class="abs t" style="top:300px;font-size:86px">APRENDE A</div>
  <div id="t5b" class="abs t acero" style="top:394px;font-size:104px">DESARROLLARLAS</div>
  <div id="cohete" style="position:absolute;left:465px;top:500px" {ic("rocket",150,"#146287","#092a60")}></div>
   <div id="p1" class="pilar" style="left:10px"><div class="ico" {ic("bars",250)}></div><b>BUSINESS<br>INTELLIGENCE</b></div>
  <div id="p2" class="pilar" style="left:370px;top:650px"><div class="ico" {ic("db",250,"#146287","#092a60")}></div><b>CIENCIA<br>DE DATOS</b></div>
  <div id="p3" class="pilar" style="left:730px"><div class="ico" {ic("brain",250)}></div><b>INTELIGENCIA<br>ARTIFICIAL</b></div>
 </div>

 <div id="s6" class="capa">
  <div id="t6" class="abs t" style="top:292px;font-size:68px">CON ESTAS <span class="acero">HERRAMIENTAS</span></div>
  {grandes}
  {fila}
 </div>

 <div id="s7" class="capa">
  <div id="t7a" class="abs t blanco" style="top:290px;font-size:92px">ESPECIALÍZATE</div>
  <div id="n550" class="abs t cian" style="top:385px;font-size:240px">550</div>
  <div id="t7b" class="abs t blanco" style="top:625px;font-size:52px">HORAS ACADÉMICAS</div>
  {"".join(f'<div class="diploma" style="left:{50+i*200}px" {ic("cert",180)}></div>' for i in range(5))}
  <div id="t7c" class="abs t blanco" style="top:910px;font-size:72px">5 CERTIFICADOS</div>
 </div>
</div>

<div id="velo" data-layout-ignore></div>
<img id="logo-color" class="logo-top" src="assets/marca/ciip-horizontal-color.png" alt="CIIP LATAM">
<img id="logo-blanco" class="logo-top" style="top:64px" src="assets/marca/ciip-horizontal-blanco.png" alt="CIIP LATAM">

<div id="s8" class="capa" style="background:radial-gradient(900px 900px at 50% 35%,#146287,transparent 72%),#092a60">
 <img id="logo-fin" src="assets/marca/ciip-horizontal-blanco.png" alt="CIIP LATAM" style="position:absolute;left:160px;top:250px;width:760px">
 <div id="fin-1" class="abs t blanco" style="top:660px;font-size:66px;line-height:1.25">BUSINESS INTELLIGENCE<br><span class="cian">CIENCIA DE DATOS</span><br>INTELIGENCIA ARTIFICIAL</div>
 <div id="fin-2" class="abs blanco" style="top:980px;font-size:44px;font-weight:700;line-height:1.6">550 horas académicas · 5 certificados<br>Clases 100% en vivo</div>
 <div id="cta">SOLICITA EL TEMARIO</div>
 <div id="firma" class="abs blanco" style="top:1470px"><img src="assets/marca/cgb-horizontal-blanco.png" alt="CGB Academy" style="width:390px"></div>
</div>

<div id="cintas" class="capa" data-layout-ignore><i style="left:0;background:#4dc4d3;transform:skewX(-14deg)"></i><i style="left:90px;background:#146287;transform:skewX(-14deg)"></i><i style="left:180px;background:#092a60;transform:skewX(-14deg)"></i></div>
<div id="persianas" class="capa" data-layout-ignore>{"".join(f'<i style="left:{i*135}px;background:{["#092a60","#146287"][i%2]}"></i>' for i in range(8))}</div>
<div id="circulo" data-layout-ignore></div>
<div id="flash" data-layout-ignore></div>

<div id="subtitulos" data-composition-id="subtitulos" data-composition-src="compositions/subtitulos.html" data-start="0" data-duration="37" data-track-index="4" data-track-kind="captions" data-width="1080" data-height="1920"></div>
</div>
<script src="assets/escena.js"></script>
</body>
</html>
'''
(P / "index.html").write_text(html, encoding="utf-8")
