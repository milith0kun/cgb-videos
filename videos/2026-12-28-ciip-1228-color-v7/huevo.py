"""Huevo frito sobre plato azul, renderizado localmente (mapa de alturas + luz) -> assets/huevo.png."""
import numpy as np, cv2
N = 1600; rng = np.random.default_rng(7)
y, x = (np.mgrid[0:N, 0:N].astype(np.float32) - N/2) / (N/2)
def ruido(s):
    n = rng.standard_normal((N, N)).astype(np.float32); n = cv2.GaussianBlur(n, (0, 0), s); return n / n.std()
def suave(a, b, v):
    t = np.clip((v-a)/(b-a), 0, 1); return t*t*(3-2*t)
def luz(h, k, brillo, fuerza):
    gy, gx = np.gradient(h)
    n = np.dstack([-gx*k, -gy*k, np.ones_like(h)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
    l = np.array([-.45, -.6, .66], np.float32); l /= np.linalg.norm(l)
    d = np.clip(n @ l, 0, 1); hv = l + [0, 0, 1]; hv /= np.linalg.norm(hv)
    return d[..., None], (np.clip(n @ hv.astype(np.float32), 0, 1)**brillo * fuerza)[..., None]
def mezcla(base, col, a): return base*(1-a[..., None]) + col*a[..., None]
r = np.hypot(x, y)
# plato (RGB)
hp = .10*suave(.68, .90, r) - .07*suave(.91, .965, r)
d, s = luz(hp, N*.28, 60, .55)
img = np.array([18, 52, 112], np.float32)*(.45+.75*d) + s*255*np.array([.75, .88, 1.])
alfa = 1 - suave(.962, .968, r)
# clara: contorno irregular
ang = np.arctan2(y+.02, x)
borde = .60 + .045*np.sin(3*ang+1) + .03*np.sin(5*ang+4) + .018*np.sin(11*ang) + .012*ruido(9)
rr = np.hypot(x, y+.02); m = suave(-.006, .006, borde-rr)
sombra = cv2.GaussianBlur(np.roll(m, (22, 14), (0, 1)), (0, 0), 18)
img *= (1 - .45*sombra*(1-m))[..., None]
ry = np.hypot(x-.04, y-.0)
burb = np.clip(ruido(7), 0, None)*suave(.25, .55, rr)
hc = .09*suave(0, .11, borde-rr) + .05*(1-suave(.2, .42, ry)) + .007*burb + .004*ruido(16) + .0012*ruido(3)
d, s = luz(hc*m, N*.30, 45, .35)
col = np.array([250, 249, 244], np.float32)*(.66+.42*d) + s*255
dorado = np.clip((1-suave(0, .085, borde-rr))*(.85+.35*ruido(11)), 0, 1)
col = mezcla(col, np.array([190, 122, 46], np.float32)*(.75+.35*d) + s*180, dorado*.9)
col = mezcla(col, np.array([120, 66, 24], np.float32), np.clip((1-suave(0, .022, borde-rr))*(ruido(5)*.5+.3), 0, .75))
img = mezcla(img, col, m)
# yema
R = .215; q = np.clip(ry/R, 0, 1)
my = 1 - suave(R-.004, R+.004, ry)
sy = cv2.GaussianBlur(np.roll(my, (20, 12), (0, 1)), (0, 0), 14)
img *= (1 - .28*sy*(1-my))[..., None]
hy = .17*np.sqrt(1-q**2) + .0015*ruido(14)
d, s = luz(hy*my, N*.34, 90, .75)
base = mezcla(np.full((N, N, 3), [255, 188, 18], np.float32), np.array([228, 126, 8], np.float32), suave(.35, 1.0, q))
cy = base*(.62+.5*d) + s*255 + (255*.85*np.exp(-(((x+.045)/.035)**2 + ((y+.095)/.02)**2)))[..., None]
img = mezcla(img, cy, my)
rgba = np.dstack([np.clip(img, 0, 255), alfa*255]).astype(np.uint8)
cv2.imwrite('assets/huevo.png', cv2.resize(cv2.cvtColor(rgba, cv2.COLOR_RGBA2BGRA), (900, 900), interpolation=cv2.INTER_AREA))
