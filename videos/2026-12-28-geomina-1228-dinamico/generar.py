"""Genera index.html. Todo se dibuja en función de t, así cada fotograma es reproducible."""
import json
D, CORTE = 41.3, 38.6
# [inicio, fin, línea 1, línea 2, estilo]
PALABRAS = [
 [0.0,1.64,"¿USAS","ChatGPT?",""], [1.68,2.22,"","¿MINERÍA?",""], [2.24,3.46,"","¿NADA QUE VER?","tacha"],
 [3.55,5.44,"TENGO","NOTICIAS",""], [5.62,7.8,"INTELIGENCIA","ARTIFICIAL",""], [7.84,9.72,"CENTROS","DE DATOS",""],
 [9.76,10.68,"","SERVIDORES",""], [10.72,11.66,"","ELECTRICIDAD",""], [11.68,13.16,"","REFRIGERACIÓN",""],
 [14.4,17.36,"¿QUÉ METAL","ES CLAVE?",""], [18.46,19.42,"EL","COBRE","cobre"], [19.45,22.2,"FUTURO","DIGITAL",""],
 [22.24,24.44,"RECURSOS","MINERALES","cobre"], [24.48,26.6,"HASTA LA","IA",""], [26.64,30.0,"INGENIERÍA","MINERA",""],
 [32.44,35.2,"MI JEFE","ME DIJO…",""], [35.32,38.55,"¡CHAU","CHAU!",""]]
# [inicio, fin, ícono, x, y, tamaño]
ICONOS = [
 [0.3,2.2,"chat",850,640,320], [1.7,3.46,"camion",235,700,360], [6.3,9.7,"chip",850,620,340],
 [8.3,13.16,"servidor",235,680,360], [10.75,13.16,"rayo",850,600,330], [11.72,13.16,"ventilador",850,1010,310],
 [14.4,17.36,"pregunta",850,620,340], [15.0,17.36,"engranaje",235,720,310],
 [18.46,22.2,"catodos",235,780,390], [18.75,22.2,"cu",850,640,330],
 [22.3,24.44,"roca",235,720,360], [22.9,24.44,"camion",850,700,350], [24.5,26.6,"chip",850,640,350],
 [26.7,30.0,"casco",235,650,350], [27.6,30.0,"engranaje",850,720,330]]
CORTES = [[3.5,"golpe"],[5.47,"barridoX"],[13.2,"giro"],[17.4,"barridoY"],[18.93,"zoom"],[24.48,"golpe"],[26.64,"giro"],[32.4,"golpe"],[35.32,"barridoX"],[38.6,"zoom"]]

def linea(txt, cls):
    if not txt: return ""
    px = int(min(128 if cls == "g" else 60, 930 / (0.76 * len(txt))))
    return f'<div class="{cls}" style="font-size:{px}px">{txt}</div>'

palabras = "".join(f'<div class="pal {e}" id="p{i}">{linea(a,"c")}{linea(b,"g")}<i></i></div>' for i,(_,_,a,b,e) in enumerate(PALABRAS))
iconos = "".join(f'<div class="ico" id="i{i}" style="width:{s}px;height:{s}px;background-image:url(assets/i3d/{n}.webp);background-size:{s*8}px {s*6}px"></div>' for i,(_,_,n,_,_,s) in enumerate(ICONOS))
datos = json.dumps(dict(D=D, CORTE=CORTE, P=[[p[0],p[1]] for p in PALABRAS], I=ICONOS, C=CORTES))
html = open("plantilla.tpl", encoding="utf-8").read()
for k, v in dict(PALABRAS=palabras, ICONOS=iconos, DATOS=datos, D=str(D), CORTE=str(CORTE)).items():
    html = html.replace("%%" + k + "%%", v)
open("index.html", "w", encoding="utf-8").write(html)
json.dump(dict(dur=D, cortes=[c[0] for c in CORTES], palabras=[p[0] for p in PALABRAS], iconos=[i[0] for i in ICONOS]), open("eventos.json","w"))
print("index.html listo")
