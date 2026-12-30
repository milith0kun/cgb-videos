from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
def put(file,data):
    (root/file).write_text(data.strip()+'\n',encoding='utf8')
W=json.loads((root/'assets/transcript.json').read_text(encoding='utf8'))
def T(i):return W[i]['start']
ciip='<img class="identidad" src="assets/marca/ciip-horizontal-cian-blanco.png" alt="CIIP LATAM">'
stages=[
('gancho',0,4,ciip+'''
<div class="encabezado" style="top:349px">
 <div class="linea a" style="font-size:72px;font-weight:700;letter-spacing:1px">¡ESTA NAVIDAD,</div>
 <div class="linea b" style="font-size:92px;letter-spacing:-3px">INVIERTE EN</div>
 <div class="linea c celeste" style="font-size:116px;letter-spacing:-5px">TU FUTURO!</div>
</div>''','''
tl.fromTo(".a",{scale:.89},{scale:1,duration:.67,ease:"expo.out"},0)
tl.fromTo(".b",{y:5,opacity:1},{y:0,opacity:1,duration:.54,ease:"power4.out"},0)
tl.fromTo(".c",{scale:.93},{scale:1,duration:.75,ease:"back.out(1.8)"},0)
tl.to(".c",{scale:1.067,duration:.145,ease:"power2.out"},1.295).to(".c",{scale:1,duration:.41,ease:"power3.out"},1.44)
tl.to(".encabezado",{y:-7,scale:.927,duration:.7,ease:"power2.inOut"},1.36)
'''),
('marca',4,4,ciip+'''
<div class="encabezado" style="top:348px">
 <div class="linea a" style="font-size:63px;font-weight:750;letter-spacing:3px">POR CIERRE DE</div>
 <div class="linea b celeste" style="font-size:108px;letter-spacing:-4px">MATRÍCULAS</div>
</div>''','''
enter(".a",.35,.48,-75)
enter(".b",.49,.62,75)
tl.to(".b",{scale:1.042,duration:.22,ease:"sine.inOut",repeat:1,yoyo:true},2.63)
'''),
('beneficios',8,5,'''
<div class="encabezado uno" style="top:178px">
 <div class="linea a celeste" style="font-size:165px;line-height:.95">5</div>
 <div class="linea b" style="font-size:79px;letter-spacing:-3px">CERTIFICACIONES</div>
 <div class="linea c" style="font-size:71px;letter-spacing:-2px">INTERNACIONALES</div>
 <div class="linea d" style="font-size:42px;font-weight:650;margin-top:18px">Al aprobar el programa</div>
</div>
<div class="encabezado dos" style="top:211px">
 <div class="linea cifra celeste" style="font-size:227px;letter-spacing:-7px;line-height:1;font-variant-numeric:tabular-nums">350</div>
 <div class="linea" style="font-size:71px;letter-spacing:-2px">HORAS ACADÉMICAS</div>
</div>''','''
enter(".a",.125,.56,0,.2)
enter(".b",.33,.51,-67)
enter(".c",.46,.54,66)
enter(".d",.69,.42,0)
tl.to(".uno",{scale:.91,y:-60,opacity:0,duration:.20,ease:"power2.in"},2.31)
enter(".dos",2.51,.4,0,.76)
const contador={valor:0},cifra=document.querySelector(".cifra")
tl.fromTo(contador,{valor:0},{valor:350,duration:.70,ease:"power2.out",onUpdate:()=>{cifra.textContent=String(Math.round(contador.valor))}},2.52)
tl.to(".cifra",{scale:1.076,duration:.15,repeat:1,yoyo:true},3.26)
'''),
('practica',13,5,'''
<div class="encabezado" style="top:188px">
 <div class="linea a" style="font-size:60px;letter-spacing:6px;font-weight:700">CLASES</div>
 <div class="linea b celeste" style="font-size:110px;letter-spacing:-4px">100% EN VIVO</div>
 <div class="linea c" style="font-size:55px;letter-spacing:0;margin-top:14px">APRENDIZAJE PRÁCTICO</div>
</div>''','''
enter(".a",.012,.44,0)
enter(".b",.15,.57,0,.53)
enter(".c",.77,.54,-80)
'''),
('mensual',18,5,'''
<div class="encabezado" style="top:207px">
 <div class="linea a" style="font-size:47px;letter-spacing:2.5px;font-weight:720">BENEFICIO EXCLUSIVO</div>
 <div class="linea b celeste" style="font-size:103px;letter-spacing:-4px;margin-top:16px">PROGRAMA 360</div>
 <div class="relevo" style="position:absolute;top:77px;width:100%">
  <div class="linea c" style="font-size:60px;letter-spacing:-1px">1 CURSO ESPECIALIZADO</div>
  <div class="linea d celeste" style="font-size:103px;letter-spacing:-3px">CADA MES</div>
 </div>
</div>''','''
enter(".a",.09,.46,0)
enter(".b",.56,.62,0,.66)
tl.to(".b",{opacity:0,y:-32,duration:.16,ease:"power2.in"},2.48)
enter(".c",2.65,.38,62)
enter(".d",2.85,.49,0,.76)
'''),
('cierre',23,7,'''
<div class="velo" data-layout-ignore></div>
<div class="instituciones"><img class="principal" style="width:360px" src="assets/marca/ciip-horizontal-cian-blanco.png" alt="CIIP LATAM">
<img class="firma" style="width:263px" src="assets/marca/cgb-horizontal-blanco.png" alt="CGB Academy"></div>
<div class="encabezado" style="top:433px">
 <div class="linea a" style="font-size:39px;letter-spacing:.55px;font-weight:700">PROGRAMA DE ALTA ESPECIALIZACIÓN</div>
 <div class="nombre" style="margin-top:29px">
 <div class="linea b" style="font-size:78px;letter-spacing:-2.8px">INGENIERÍA DE</div>
 <div class="linea c" style="font-size:91px;letter-spacing:-3.3px">SOFTWARE Y</div>
 <div class="linea d celeste" style="font-size:77px;letter-spacing:-2.4px">AUTOMATIZACIÓN</div>
 <div class="linea e celeste" style="font-size:74px;letter-spacing:-2.3px">INTELIGENTE CON IA</div>
 </div>
 <div class="linea fecha" style="margin-top:48px;font-size:55px;font-weight:800;letter-spacing:-1px">INICIO: 27 DE DICIEMBRE</div>
</div>
<div class="boton"><div class="accion"><div class="reflejo" data-layout-ignore><div class="destello"></div></div><span style="position:relative">¡MATRICÚLATE AHORA!</span></div></div>
''','''
enter(".instituciones",.02,.56,0,.86)
enter(".a",.09,.5,0)
for(const [j,c] of [".b",".c",".d",".e"].entries()) enter(c,.18+.088*j,.61,j%2?70:-70)
enter(".fecha",1.09,.54,0,.83)
enter(".boton",3.33,.56,0,.63)
tl.to(".accion",{scale:1.046,duration:.42,repeat:5,yoyo:true,ease:"sine.inOut"},3.93)
tl.fromTo(".destello",{x:-250},{x:960,duration:.87,repeat:1,repeatDelay:.91,ease:"sine.inOut"},3.9)
tl.to(".principal",{scale:1.092,duration:.38,ease:"back.out(1.5)"},5.58)
''')]
common="""
#root { position:absolute;inset:0;color:white;font-family:Montserrat,sans-serif; }
.encabezado {text-align:center;position:absolute;left:0;width:100%;font-weight:850;text-shadow:0 5px 15px #021a40aa,0 1px 3px #092a60}
.linea {line-height:1.046;white-space:nowrap}
.celeste {color:#74e6f3;font-weight:900;text-shadow:0 4px 0 #13618a,0 8px 18px #061f4e}
.identidad {position:absolute;top:169px;width:278px;left:401px}
.velo{position:absolute;inset:0;background:linear-gradient(180deg,rgba(4,23,57,.25),rgba(4,23,57,.49) 26%,rgba(4,23,57,.63) 48%,rgba(4,23,57,0) 67%)}
.instituciones{position:absolute;top:180px;left:0;width:100%;height:177px;display:flex;align-items:center;justify-content:center;gap:84px}
.boton{position:absolute;top:1044px;left:151px;width:778px;text-align:center}
.accion{position:relative;line-height:130px;color:#092a60;font-size:55px;letter-spacing:-1px;font-weight:900;background:linear-gradient(#fff 25%,#e4f7ff 90%);border:4px solid white;border-radius:68px;box-shadow:0 8px 0 #4dc4d3,0 18px 28px #01204ab0}
.reflejo{position:absolute;inset:0;overflow:hidden;border-radius:65px}.destello{position:absolute;left:0;top:-22px;width:177px;height:201px;background:linear-gradient(115deg,#4dc4d300,#4dc4d353,#4dc4d300)}
"""
def host(name,start,duration,idx=2,kind='graphics'):
    return f'<div id="{name}" data-composition-id="{name}" data-composition-src="compositions/{name}.html" data-start="{start}" data-duration="{duration}" data-track-index="{idx}" data-track-kind="{kind}" data-width="1080" data-height="1920" style="position:absolute;inset:0;z-index:{idx}"></div>'
def comp(name,duration,html,css,js):
    put('compositions/'+name+'.html',f'''<template>
<style>{css}</style>
<div id="root" data-composition-id="{name}" data-width="1080" data-height="1920" data-duration="{duration}">{html}</div>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
function enter(s,at,duration,x=0,scale=.94){{
 tl.fromTo(s,{{opacity:0,x,y:scale<.9?0:26,scale}},{{x:0,y:0,scale:1,opacity:1,duration,ease:scale<.9?"back.out(1.36)":"power4.out",immediateRender:true}},at)
}}
{js}
window.__timelines["{name}"]=tl;
</script></template>''')
hosts=''
for name,start,dur,html,js in stages:
    comp(name,dur,html,common,js)
    hosts+=host(name,start,dur)+'\n'

# Se omiten subtítulos únicamente mientras el titular ya transcribe la idea.
cues=[(0,3,0),(3,7,4),(7,11,9),(11,15,0),(15,19,18),(19,24,22),(24,27,0),(27,30,0),(30,33,0),(33,36,35),(36,39,0),(39,42,0),(42,46,45),(46,48,0),(48,53,50),(53,56,55),(56,58,0),(58,61,0)]
SIN_SUBS=[11,15,19,39,42,46]
def stamp(s):
    sec,ms=divmod(round(s*1000),1000)
    return f'00:00:{sec:02d},{ms:03d}'
sr='';captions='';anim=''
for j,(a,b,br) in enumerate(cues):
    begin=max(0,T(a)-.045)
    end=min(T(b)-.052 if b<len(W) else 29.97,W[b-1]['end']+.19)
    if a==7:end=5.96
    line=' '.join(w['text'] for w in W[a:b])
    if br:line=' '.join(w['text'] for w in W[a:br])+'\n'+' '.join(w['text'] for w in W[br:b])
    line=line.replace('veintisiete','27').replace('trescientos sesenta','360').replace('trescientas cincuenta','350').replace('cinco certificaciones','5 certificaciones').replace('con inteligencia\nartificial.', 'con inteligencia artificial.').replace('y 350\nhoras académicas.', 'y 350 horas académicas.').replace('beneficios\nespeciales para ti!', 'beneficios especiales para ti!').replace('con un curso\nespecializado','con un curso especializado')
    sr+=f'{j+1}\n{stamp(begin)} --> {stamp(end)}\n{line}\n\n'
    if a in SIN_SUBS:continue
    size=55 if a==33 else (59 if a!=27 else 57)
    if a==3:br=5
    if a==33:br=0
    if a==48:br=50
    texts=''
    for i in range(a,b):
        if i==br and br:texts+='<br>'
        elif i>a:texts+=' '
        texts+=f'<span class="w{i}">{"27" if i==50 else W[i]["text"]}</span>'
        anim+=f'tl.set(".w{i}",{{color:"#70e6f2"}},{T(i)});\n'
        if i+1<b:anim+=f'tl.set(".w{i}",{{color:"#ffffff"}},{T(i+1)});\n'
    captions+=f'<div id="frase{a}" class="clip subtitulo" data-start="{begin:.3f}" data-duration="{end-begin:.3f}" data-track-index="{1 if a<24 else 2 if a<36 else 3 if a<48 else 4}"><div class="fr{a}" style="font-size:{size}px">{texts}</div></div>\n'
    anim+=f'tl.fromTo(".fr{a}",{{opacity:0}},{{opacity:1,duration:.063,ease:"none"}},{begin:.3f});\n'
put('guion/locucion.srt',sr)
comp('subtitulos',30,captions,'''#root{position:absolute;inset:0}
.subtitulo{position:absolute;top:1500px;left:0;width:100%;height:148px;display:flex;justify-content:center;text-align:center;font-family:Montserrat,sans-serif;font-weight:800;color:white;line-height:1.12;letter-spacing:-1px;text-shadow:0 4px 5px #031b45,0 4px 12px #001838;paint-order:stroke fill;-webkit-text-stroke:9px #071f46;white-space:nowrap}
.subtitulo span{paint-order:stroke fill}''',anim)
hosts+=host('subtitulos',0,30,3,'captions')
# Cintas de raso que cruzan el objetivo, cambiando de dirección en los cortes
wipes='';motion=''
for i,t in enumerate([4,8,13,18,23]):
    direction=[1,-1,1,1,-1][i]
    angle=[-29,32,-13,42,24][i]
    width=[1490,1410,1430,1480,1460][i]
    dur=[.52,.48,.43,.58,.6][i]
    wipes+=f'<div class="corte" style="transform:rotate({angle}deg)" data-layout-ignore><div class="cinta paso{i}" style="width:{width}px;left:{(1080-width)//2}px"><div class="ribete"></div></div></div>\n'
    motion+=f'tl.fromTo(".paso{i}",{{x:{direction*-2070}}},{{x:{direction*2070},duration:{dur},ease:"power1.inOut"}},{t-dur/2});\n'
    motion+=f'tl.fromTo(".luz",{{opacity:0}},{{opacity:.26,duration:.104,repeat:1,yoyo:true,ease:"power2.in",immediateRender:false}},{t-.104});\n'
title='''<!doctype html><html lang="es" data-resolution="portrait"><head><meta charset="utf-8"><title>CIIP LATAM · Navidad</title>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{font-family:Montserrat;src:url("assets/fonts/Montserrat-Variable.ttf") format("truetype");font-style:normal;font-weight:100 900}
*{box-sizing:border-box;margin:0;padding:0}
html,body,#root{width:1080px;height:1920px;overflow:hidden;background:#092a60}
#root{position:relative;font-family:Montserrat,sans-serif}
video{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}
.luz,.corte,.tinte{position:absolute;inset:0;pointer-events:none}
.tinte{z-index:1;background:linear-gradient(180deg,#061a3f55 0%,#07205562 19%,#061a3f00 36%,#061a3f00 69%,#061a3f9c 80%,#061b40b8 100%)}
.luz{background:white;opacity:0;z-index:8}
.corte{z-index:9}
.cinta{height:3800px;position:absolute;top:-940px;background:linear-gradient(89deg,#6e94bd 0%,white 2%,#abd3f7 4%,#135689 6%,#071e43 35%,#295c8b 70%,#c8efff 80%,white 85%,#6797c1 94%,#e1f6ff);box-shadow:0 0 40px #06265355}
.ribete{position:absolute;left:8%;top:0;height:100%;width:59%;border-left:7px solid #d7efff;border-right:4px solid #93c7e1;background:linear-gradient(165deg,#123c82 31%,#48adc9 41%,#174787 48%,#00215b 76%)}
</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="30" data-width="1080" data-height="1920">
<video id="estudio" src="assets/estudio.mp4" class="clip" muted playsinline data-start="0" data-duration="30" data-track-index="0"></video>
<div class="tinte" data-layout-ignore></div>
'''+hosts+'\n'+wipes+'''
<div class="luz" data-layout-ignore></div>
<audio id="voz" src="assets/voz.mp3" class="clip" data-start="0" data-duration="30" data-volume=".91" data-track-index="4"></audio>
<audio id="musica" src="assets/musica.wav" class="clip" data-start="0" data-duration="30" data-volume=".265" data-track-index="5"></audio>
</div>
<script>
window.__timelines=window.__timelines||{};
const tl=gsap.timeline({paused:true});
'''+motion+'''
window.__timelines.main=tl;
</script></body></html>'''
put('index.html',title)
brief=json.loads((root/'brief.json').read_text(encoding='utf-8-sig'))
brief.update(estado='listo',duracionObjetivo=30,organizacion='CGB Academy',institucion='CIIP LATAM',motor='HyperFrames + Three.js',voz='Angélica, ElevenLabs eleven_v3, misma locución original del guion navideño del 18/12. Nova-3 para comprobación.',hechosConfirmados=['Inicio 27 de diciembre de 2026','5 certificaciones internacionales al aprobar el programa','350 horas académicas','Clases 100% en vivo','Programa 360 con un curso especializado cada mes, folleto p. 20'],supuestos=['El precio preferencial por cierre proviene del pedido. Se omiten monto, descuento y fecha límite.','Las certificaciones se ilustran con modelos sin datos de alumnos. El código y diagrama en la laptop ilustran una automatización.'],cortes=[0,4,8,13,18,23,30],fuentes=['Folleto del usuario, primer inicio','https://cgbacademy.com/catalogo/cursos/programa-de-alta-especializacion-ingenieria-de-software-y-automatizacion-inteligente-con-ia-2gwy','COMPARATIVA.md','assets/logos/fuentes.json'])
brief['entorno']['recursos']['voz']='ElevenLabs'
put('brief.json',json.dumps(brief,ensure_ascii=False,indent=2))



