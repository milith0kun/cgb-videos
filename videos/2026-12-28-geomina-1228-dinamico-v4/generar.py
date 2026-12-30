"""Genera index.html. Todo se dibuja en función de t, así cada fotograma es reproducible."""
import json
D, CORTE = 41.3, 38.6
# [inicio, fin, línea 1, línea 2, estilo]
PALABRAS = [
 [0.0,1.64,"¿Usas","CHATGPT?",""], [1.68,2.22,"¿La","MINERÍA?",""], [2.24,3.46,"¿Nada que","VER?",""],
 [3.55,5.44,"Tengo","NOTICIAS",""], [5.62,7.8,"Inteligencia","ARTIFICIAL",""], [7.84,9.72,"Centros de","DATOS",""],
 [9.76,10.68,"Necesitan","SERVIDORES",""], [10.72,11.66,"Mucha","ENERGÍA",""], [11.68,13.16,"Sistemas de","FRÍO",""],
 [14.4,17.36,"¿Qué","METAL?",""], [18.46,19.42,"El","COBRE","cobre"], [19.45,22.2,"El futuro","DIGITAL",""],
 [22.24,24.44,"Recursos","MINERALES",""], [24.48,26.6,"Hasta la","IA",""], [26.64,30.0,"Ingeniería","MINERA",""],
 [30.05,32.38,"Geomina","LATAM",""], [32.44,35.2,"Mi jefe","ME DIJO…",""], [35.32,38.55,"¡Chau,","CHAU!",""]]
# [inicio, fin, ícono, x, y, tamaño]
ICONOS = [
 [0.3,2.2,"chat",930,620,230], [1.7,3.46,"camion",145,620,230], [6.3,9.7,"chip",930,620,230],
 [8.3,13.16,"servidor",145,620,230], [10.75,13.16,"rayo",930,620,230], [11.72,13.16,"ventilador",930,870,230],
 [14.4,17.36,"pregunta",930,420,230], [15.0,17.36,"engranaje",145,620,230],
 [18.46,22.2,"catodos",145,620,230], [18.75,22.2,"cu",930,620,230],
 [22.3,24.44,"roca",145,620,230], [22.9,24.44,"camion",930,620,230], [24.5,26.6,"chip",930,620,230],
 [26.7,30.0,"casco",145,620,230], [27.6,30.0,"engranaje",930,620,230]]
CORTES = [[3.5,"golpe"],[5.47,"barridoX"],[13.2,"giro"],[17.4,"barridoY"],[18.93,"golpe"],[24.48,"golpe"],[26.64,"giro"],[32.4,"golpe"],[35.32,"barridoX"],[38.6,"zoom"]]

def cartel(i, a, b, e):
    ancho = min(880, max(300, int(len(b) * 100)))
    return (f'<div class="pal {e}" id="p{i}"><svg width="1080" height="1920" viewBox="0 0 1080 1920">'
            f'<text class="s" x="540" y="1400" text-anchor="middle">{a}</text>'
            f'<text class="g" x="540" y="1600" text-anchor="middle" textLength="{ancho}" lengthAdjust="spacingAndGlyphs">{b}</text></svg></div>')
palabras = "".join(cartel(i,a,b,e) for i,(_,_,a,b,e) in enumerate(PALABRAS))
iconos = "".join(f'<div class="ico" id="i{i}" style="width:{s}px;height:{s}px;background-image:url(assets/i3d/{n}.webp);background-size:{s*8}px {s*6}px"></div>' for i,(_,_,n,_,_,s) in enumerate(ICONOS))
datos = json.dumps(dict(D=D, CORTE=CORTE, P=[[p[0],p[1]] for p in PALABRAS], I=ICONOS, C=CORTES))
html = open("plantilla.tpl", encoding="utf-8").read()
for k, v in dict(PALABRAS=palabras, ICONOS=iconos, DATOS=datos, D=str(D), CORTE=str(CORTE)).items():
    html = html.replace("%%" + k + "%%", v)
open("index.html", "w", encoding="utf-8").write(html)
json.dump(dict(dur=D, cortes=[c[0] for c in CORTES], palabras=[p[0] for p in PALABRAS], iconos=[i[0] for i in ICONOS]), open("eventos.json","w"))
print("index.html listo")
