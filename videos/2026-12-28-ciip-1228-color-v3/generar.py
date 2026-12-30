"""Genera index.html. Todo se dibuja en función de t, así cada fotograma es reproducible."""
import json
D, CORTE = 43.5, 40.47
# [inicio, fin, línea 1, línea 2, estilo]
PALABRAS = [
 [0.0,1.14,"¡Feliz","AÑO NUEVO!",""], [1.17,2.12,"para","TODOS",""], [2.15,3.52,"menos para los que","TODAVÍA",""], [3.57,5.2,"estamos pagando","LA NAVIDAD",""],
 [5.24,6.22,"Llega","DICIEMBRE",""], [6.24,7.18,"los","REGALOS",""], [7.2,7.86,"la","ROPA NUEVA",""], [7.89,8.76,"la","CHOCOLATADA",""],
 [8.8,11.45,"cena y fiesta de","AÑO NUEVO",""], [11.5,12.28,"Y en","ENERO…",""], [12.29,13.5,"arroz con","HUEVO",""],
 [13.57,15.24,"Y esto pasa","MUCHAS VECES",""], [15.26,16.03,"porque","CONFUNDIMOS",""], [16.05,17.0,"capacidad de","COMPRA",""],
 [17.02,18.6,"con capacidad de","PAGO",""], [18.93,20.19,"Que tengas una","TARJETA",""], [20.21,22.03,"con línea de crédito de","S/ 5000",""],
 [22.05,23.32,"no significa que","TENGAS",""], [23.34,25.32,"5000 soles","DISPONIBLES",""], [25.34,26.62,"para gastar sin","CONSECUENCIAS",""],
 [27.98,29.32,"Organiza tus","INGRESOS",""], [29.34,30.28,"registra tus","DEUDAS",""], [30.3,32.12,"y establece un","PRESUPUESTO",""],
 [32.14,33.64,"Y si vas a","GASTAR",""], [33.66,35.0,"que sea en","APRENDER",""], [35.02,36.1,"como","POR EJEMPLO",""],
 [36.14,37.32,"en","CIIP LATAM",""], [37.34,38.6,"Perdón, se me salió","LO DE ASESORA",""], [38.62,40.3,"lo de asesora","COMERCIAL",""]]
# [inicio, fin, ícono, x, y, tamaño]
ICONOS = [
 [0.3,2.12,"estrella",170,620,230], [1.2,2.12,"chat",920,570,230], [3.6,5.2,"regalo",920,570,230], [4.0,5.2,"tarjeta",165,650,230],
 [5.26,8.76,"calendario_dic",920,570,230], [6.24,8.76,"regalo",170,620,230], [7.22,7.86,"polo",170,900,230],
 [7.9,8.78,"taza",920,880,230], [8.82,11.45,"estrella",170,620,230], [9.45,11.45,"estrella",920,570,200],
 [11.52,13.5,"calendario_ene",920,570,230], [12.3,13.5,"huevo",170,640,250],
 [13.7,16.0,"pregunta",170,620,230], [16.06,18.6,"bolsa",170,640,230], [17.35,18.6,"billetes",915,640,230],
 [19.73,22.03,"tarjeta",170,640,250], [20.25,22.03,"moneda",910,640,230], [23.36,25.32,"billetes",170,640,230],
 [25.36,26.62,"alerta",910,640,230], [28.0,30.28,"moneda",170,540,230], [29.4,30.28,"libreta",915,540,230],
 [30.65,32.12,"barras",915,540,230], [32.5,33.64,"bolsa",170,540,230], [33.7,37.32,"birrete",915,540,250], [37.4,38.9,"chat",170,540,230]]
CORTES = [[5.22,"golpe"],[11.47,"barridoX"],[12.7,"giro"],[18.63,"barridoY"],[26.63,"giro"],[32.14,"golpe"],[36.14,"golpe"],[38.93,"barridoX"],[40.47,"zoom"]]

def cartel(i, a, b, e):
    ancho = min(900, max(300, int(len(b) * 92)))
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
