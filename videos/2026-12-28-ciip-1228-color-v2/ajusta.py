import re
from pathlib import Path
g = Path('generar.py').read_text(encoding='utf-8')
datos = '''D, CORTE = 43.07, 40.47
# [inicio, fin, línea 1, línea 2, estilo]
PALABRAS = [
 [0.0,1.08,"Para","TODOS",""], [1.12,2.54,"menos para los que","TODAVÍA",""], [2.56,4.55,"estamos pagando","LA NAVIDAD",""],
 [4.64,5.34,"Llega","DICIEMBRE",""], [5.36,6.3,"los","REGALOS",""], [6.32,6.94,"la","ROPA NUEVA",""], [6.96,7.82,"la","CHOCOLATADA",""],
 [7.84,10.12,"cena y fiesta de","AÑO NUEVO",""], [10.16,11.02,"Y en","ENERO…",""], [11.04,12.65,"arroz con","HUEVO",""],
 [13.57,15.24,"Y esto pasa","MUCHAS VECES",""], [15.26,16.03,"porque","CONFUNDIMOS",""], [16.05,17.0,"capacidad de","COMPRA",""],
 [17.02,18.6,"con capacidad de","PAGO",""], [18.93,20.19,"Que tengas una","TARJETA",""], [20.21,22.03,"con línea de crédito de","S/ 5000",""],
 [22.05,23.32,"no significa que","TENGAS",""], [23.34,25.32,"5000 soles","DISPONIBLES",""], [25.34,26.62,"para gastar sin","CONSECUENCIAS",""],
 [27.98,29.32,"Organiza tus","INGRESOS",""], [29.34,30.28,"registra tus","DEUDAS",""], [30.3,32.12,"y establece un","PRESUPUESTO",""],
 [32.14,33.64,"Y si vas a gastar,","TAMBIÉN",""], [33.66,35.0,"que sea en","APRENDER",""], [35.02,36.1,"algo nuevo, como","POR EJEMPLO",""],
 [36.14,37.32,"en","CIIP LATAM",""], [37.34,38.6,"Perdón, se me salió","LO DE ASESORA",""], [38.62,40.3,"lo de asesora","COMERCIAL",""]]
# [inicio, fin, ícono, x, y, tamaño]
ICONOS = [
 [0.35,2.5,"chat",170,620,230], [2.6,4.55,"regalo",920,570,230], [3.05,4.55,"tarjeta",165,650,230],
 [4.66,7.82,"calendario_dic",920,570,230], [5.36,7.82,"regalo",170,620,230], [6.34,6.96,"polo",170,900,230],
 [6.98,7.84,"taza",920,880,230], [7.86,10.12,"estrella",170,620,230], [8.5,10.12,"estrella",920,570,200],
 [10.3,12.65,"calendario_ene",920,570,230], [11.06,12.65,"huevo",170,640,250],
 [13.7,16.0,"pregunta",170,620,230], [16.06,18.6,"bolsa",170,640,230], [17.35,18.6,"billetes",915,640,230],
 [19.73,22.03,"tarjeta",170,640,250], [20.25,22.03,"moneda",910,640,230], [23.36,25.32,"billetes",170,640,230],
 [25.36,26.62,"alerta",910,640,230], [28.0,30.28,"moneda",170,540,230], [29.4,30.28,"libreta",915,540,230],
 [30.65,32.12,"barras",915,540,230], [32.5,33.64,"bolsa",170,540,230], [33.7,37.32,"birrete",915,540,250], [37.4,38.9,"chat",170,540,230]]
CORTES = [[4.6,"golpe"],[10.14,"barridoX"],[12.7,"giro"],[18.63,"barridoY"],[26.63,"giro"],[32.14,"golpe"],[36.14,"golpe"],[38.93,"barridoX"],[40.47,"zoom"]]
'''
a, b = g.index('D, CORTE ='), g.index('def cartel(')
g = g[:a] + datos + '\n' + g[b:]
g = g.replace('ancho = min(880, max(300, int(len(b) * 100)))', 'ancho = min(900, max(300, int(len(b) * 92)))')
Path('generar.py').write_text(g, encoding='utf-8')

t = Path('plantilla.tpl').read_text(encoding='utf-8')
def cambia(a, b):
    global t
    assert a in t, a
    t = t.replace(a, b, 1)
t = t.replace('#1a213f', '#092a60')
cambia('src="assets/marca/geomina-horizontal-blanco-cian.png" alt="GEOMINA LATAM">\n  <img id="logoC"', 'src="assets/marca/ciip-horizontal-color.png" alt="CIIP LATAM">\n  <img id="logoC"')
a, b = t.index('  <img id="logo" '), t.index('  <div id="marcoluz"></div>')
t = t[:a] + '  <img id="logoC" src="assets/marca/ciip-horizontal-color.png" alt="CIIP LATAM">\n' + t[b:]
a, b = t.index('#logo{position'), t.index('#flash{')
t = t[:a] + '#logoC{position:absolute;left:650px;top:96px;width:390px;z-index:6;filter:drop-shadow(0 0 8px rgba(255,255,255,.95)) drop-shadow(0 0 22px rgba(255,255,255,.8))}\n' + t[b:]
a, b = t.index('  <div id="fin">'), t.index('  <audio id="mezcla"')
t = t[:a] + '''  <div id="fin">
    <img id="f1" src="assets/marca/ciip-vertical-cian-blanco.png" alt="CIIP LATAM">
    <p>Gasta también en<br><b>aprender algo nuevo</b></p>
    <p id="web">Conoce más en <b>cgbacademy.com</b></p>
    <img id="f2" src="assets/marca/cgb-horizontal-blanco.png" alt="CGB Academy">
  </div>
''' + t[b:]
cambia('#f1{left:130px;top:620px;width:820px} #f2{left:350px;top:1500px;width:380px}', '#f1{left:220px;top:360px;width:640px} #f2{left:330px;top:1540px;width:420px}')
cambia('color:#fff;top:1120px}', 'color:#fff;top:1110px}')
# planos y efectos de este video
a, b = t.index('var PL=['), t.index('function dibuja(t){')
t = t[:a] + '''var PL=[[0,1.0,1.07,0,0],[2.56,1.1,1.13,0,0],[4.6,1.02,1.06,0,0],[6.32,1.09,1.12,0,0],[7.84,1.0,1.08,0,0],[10.14,1.1,1.18,0,0],
 [12.7,1.0,1.06,0,0],[15.26,1.1,1.13,0,0],[17.02,1.02,1.06,0,0],[18.63,1.0,1.08,0,0],[22.05,1.12,1.18,0,0],[23.34,1.02,1.07,0,0],
 [26.63,1.0,1.05,0,0],[29.34,1.08,1.11,0,0],[30.3,1.0,1.04,0,0],[32.14,1.1,1.14,0,0],[36.14,1.14,1.2,0,0],[37.34,1.0,1.05,0,0],[38.93,1.0,1.03,0,0]];
''' + t[b:]
cambia('if(t>=18.46&&t<19.3){var a=Math.exp(-(t-18.46)*6)', 'if(t>=36.14&&t<37){var a=Math.exp(-(t-36.14)*6)')
cambia('var gris=t>=32.4&&t<35.32?paso(t,32.4,0.12):0;', 'var gris=t>=10.16&&t<12.7?paso(t,10.16,0.12):0;')
cambia('var claro=t<5.47||t>=17.4, vis=1-paso(t,X.CORTE,0.1); $("logo").style.opacity=claro?0:vis; $("logoC").style.opacity=claro?vis:0;', '$("logoC").style.opacity=1-paso(t,X.CORTE,0.1);')
Path('plantilla.tpl').write_text(t, encoding='utf-8')

s = Path('audio.py').read_text(encoding='utf-8')
def cambia2(a, b):
    global s
    assert a in s, a
    s = s.replace(a, b, 1)
cambia2("'-i', 'assets/presentador.mp4', '-vn', '-t', '38.6', '-af', 'highpass", "'-i', sys.argv[1], '-vn', '-t', '40.47', '-af', 'adeclip,highpass")
cambia2('afade=t=out:st=38.3:d=0.3', 'afade=t=out:st=40.1:d=0.3')
cambia2("'pista', 'tech-2'", "'pista', 'corporate-2'")
a, b = s.index('pon(17.4, riser'), s.index("v = leer('assets/tmp/voz.wav')")
s = s[:a] + "pon(.02, boom(), .2); pon(10.12, scratch(), .2); pon(35.1, riser(1.05), .18); pon(36.14, boom(), .45); pon(37.34, pop(), .2); pon(40.47, boom(), .3)\n" + s[b:]
cambia2('g = np.interp(T, [0, 32.3, 32.45, 35.2, 35.5, 38.4, 38.8, 40.5, 41.3], [.11, .11, 0, 0, .1, .1, .3, .3, 0])',
        'g = np.interp(T, [0, 40.3, 40.7, 42.3, 43.07], [.09, .09, .28, .28, 0])')
Path('audio.py').write_text(s, encoding='utf-8')
