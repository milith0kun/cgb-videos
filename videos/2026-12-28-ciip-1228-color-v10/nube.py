"""Máscara de nube con borde difuminado (assets/nube.png), halo blanco y ajuste de la plantilla."""
from pathlib import Path
import re, cv2, numpy as np
W, H = 1080, 900
def forma(crece, blur):
    m = np.zeros((H, W), np.uint8)
    for x, y, r in [(230,330,170),(430,260,190),(660,270,185),(850,380,165),(190,520,150),(890,540,145),
                    (340,610,185),(560,640,190),(760,610,170)]:
        cv2.circle(m, (x, y), r + crece, 255, -1, cv2.LINE_AA)
    cv2.rectangle(m, (230, 300), (850, 600), 255, -1)
    return cv2.GaussianBlur(m, (0, 0), blur)
def png(ruta, alfa):
    cv2.imwrite(ruta, np.dstack([np.full((H, W, 3), 255, np.uint8), alfa]))
png('assets/nube.png', forma(-24, 22))
png('assets/halo.png', (forma(6, 26) * .92).astype(np.uint8))
t = Path('plantilla.tpl').read_text(encoding='utf-8')
a = t.index('.foto{position'); b = t.index('.foto::after') if '.foto::after' in t else t.index('.foto img')
t = t[:a] + '''.foto,#halo{position:absolute;left:0;top:150px;width:1080px;height:900px;opacity:0}
.foto{overflow:hidden;-webkit-mask-image:url(assets/nube.png);mask-image:url(assets/nube.png);-webkit-mask-size:100% 100%;mask-size:100% 100%}
''' + t[b:]
t = re.sub(r'\.foto::after\{[^}]*\}\n', '', t)
assert '<div id="fotos">' in t
t = t.replace('<div id="fotos">', '<img id="halo" src="assets/halo.png" alt=""><div id="fotos">', 1)
x = '  X.F.forEach'; assert x in t
t = t.replace(x, '''  var hal=paso(t,0,0.3)*(1-paso(t,11.3,0.15));
  if(t>=12.29&&real<X.PE+X.PA) hal=paso(t,12.29,0.28)*(1-paso(real,X.PE+X.PA-0.18,0.18));
  $("halo").style.opacity=hal; $("halo").style.transform="translateY("+(Math.sin(real*1.5)*7)+"px)";
  $("fotos").style.transform=$("halo").style.transform;
''' + x, 1)
Path('plantilla.tpl').write_text(t, encoding='utf-8')
