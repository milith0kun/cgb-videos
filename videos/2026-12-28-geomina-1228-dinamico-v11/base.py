"""Imagen de base: presentadora y tomas reales con cámara virtual. Uso: base.py [parte total] | base.py unir total."""
import json, os, subprocess, sys
import cv2
import numpy as np

os.chdir(os.path.dirname(os.path.abspath(__file__)))
cv2.setNumThreads(2)
W, H, FPS, CORTE = 1080, 1920, 30, 36.6
V9 = 'assets/presentador.mp4'
MINA = '../2026-12-22-geomina-pervol-dinamico/assets/mina.mp4'
TAJO = 'C:/Users/User/Downloads/Planning_open_pit_copper_mine_d70ca7d1.mp4'
S = 'assets/stock/'

# desde, fuente, segundo de origen, zoom, centro inicial, centro final, giro, entrada
P = [
 (0.00, 'chat', 0.0, (1.12, 2.05), (.56, .50), (.585, .50), (0, 0), ''),
 (1.68, 'p', None, (1.34, 1.14), (.48, .33), (.48, .40), (0, 0), ''),
 (2.24, 'p', None, (1.00, 1.16), (.50, .50), (.50, .40), (0, 0), ''),
 (3.55, 'p', None, (1.04, 1.26), (.50, .48), (.57, .38), (0, 0), ''),
 (5.60, 'p', None, (1.42, 1.04), (.50, .30), (.50, .48), (0, 0), ''),
 (6.90, 'p', None, (1.20, 1.30), (.43, .34), (.57, .33), (0, 0), ''),
 (7.84, 'rack', 2.0, (1.10, 1.28), (.30, .50), (.52, .48), (0, 0), ''),
 (9.50, 'srv', 0.3, (1.00, 1.10), (.52, .46), (.58, .48), (0, 0), ''),
 (10.72, 'luz', 1.0, (1.45, 1.10), (.27, .40), (.36, .50), (0, 0), ''),
 (11.68, 'fans', 0.0, (1.05, 1.34), (.62, .62), (.70, .68), (0, 0), ''),
 (13.30, 'p', None, (1.00, 1.16), (.52, .50), (.50, .38), (0, 0), ''),
 (14.80, 'p', None, (1.46, 1.54), (.50, .28), (.50, .27), (0, 0), ''),
 (16.00, 'p', None, (1.22, 1.06), (.46, .38), (.52, .46), (0, 0), ''),
 (17.40, 'p', None, (1.05, 1.34), (.52, .48), (.52, .30), (0, 0), ''),
 (18.45, 'cobre', 0.0, (1.85, 1.04), (.62, .66), (.50, .52), (0, 0), ''),
 (19.45, 'p', None, (1.34, 1.08), (.57, .34), (.47, .44), (0, 0), ''),
 (21.00, 'p', None, (1.28, 1.34), (.52, .32), (.52, .31), (0, 0), ''),
 (21.77, 'tajo', 5.3, (1.04, 1.24), (.50, .48), (.46, .56), (0, 0), ''),
 (24.48, 'p', None, (1.00, 1.14), (.50, .50), (.52, .40), (0, 0), ''),
 (25.45, 'p', None, (1.40, 1.46), (.52, .29), (.52, .28), (0, 0), ''),
 (26.64, 'p', None, (1.06, 1.16), (.50, .46), (.52, .38), (0, 0), ''),
 (28.45, 'p', None, (1.28, 1.20), (.50, .34), (.52, .36), (0, 0), ''),
 (30.52, 'p', None, (1.02, 1.22), (.50, .46), (.52, .34), (0, 0), ''),
 (32.44, 'p', None, (1.08, 1.56), (.50, .44), (.45, .28), (0, 0), ''),
 (35.32, 'p', None, (1.20, 1.00), (.50, .38), (.50, .50), (0, 0), ''),
]
FINES = [p[0] for p in P[1:]] + [CORTE]
ARCH = {'p': V9, 'chat': S + '30718267.mp4', 'rack': S + '5028622.mp4', 'srv': S + '7140928.mp4', 'luz': S + '30281238.mp4',
        'tajo': TAJO, 'ing': MINA, 'perf': MINA, 'fans': S + 'ventiladores.jpg', 'cobre': S + 'catodos.jpg'}


def sale(k):
    return k * k * (3 - 2 * k) * .35 + k * .65


def pantalla_chat():
    cap = cv2.imread(S + 'chatgpt.jpg')
    lienzo = np.zeros((1140, 500, 3), np.uint8)
    lienzo[50:1130] = cap
    cv2.putText(lienzo, '17:41', (38, 34), cv2.FONT_HERSHEY_SIMPLEX, .6, (235, 235, 235), 2, cv2.LINE_AA)
    cv2.rectangle(lienzo, (185, 14), (315, 46), (8, 8, 8), -1)
    m = np.zeros(lienzo.shape[:2], np.uint8)
    r = 62
    cv2.rectangle(m, (r, 0), (500 - r, 1140), 255, -1)
    cv2.rectangle(m, (0, r), (500, 1140 - r), 255, -1)
    for c in ((r, r), (500 - r, r), (r, 1140 - r), (500 - r, 1140 - r)):
        cv2.circle(m, c, r, 255, -1, cv2.LINE_AA)
    return lienzo, m


class Toma:
    def __init__(self, i):
        self.i = i
        (self.t0, self.n, self.ss, self.z, self.c0, self.c1, self.rot, self.ent) = P[i]
        self.t1 = FINES[i]
        ruta = ARCH[self.n]
        self.foto = cv2.imread(ruta) if ruta.endswith('.jpg') else None
        self.cap = None if self.foto is not None else cv2.VideoCapture(ruta)
        if self.cap is not None:
            self.fps = self.cap.get(cv2.CAP_PROP_FPS)
            self.ini = self.t0 if self.ss is None else self.ss
            self.pos = int(round(self.ini * self.fps))
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, self.pos)
            self.ult = None
        if self.n == 'chat':
            self.lienzo, self.mask = pantalla_chat()
            self.quad = np.float32([[318, 585], [590, 453], [958, 993], [687, 1163]]) * (4 / 3)
            self.ref = None
            self.orb = cv2.ORB_create(3000)

    def cuadro(self, t):
        if self.foto is not None:
            return self.foto
        quiero = int(round((self.ini + t - self.t0) * self.fps))
        while self.pos <= quiero:
            ok, f = self.cap.read()
            self.pos += 1
            if not ok:
                break
            self.ult = f
        f = self.ult
        return self.compone(cv2.resize(f, (1440, 2160), interpolation=cv2.INTER_AREA)) if self.n == 'chat' else f

    def compone(self, f):
        """Pone la interfaz real de ChatGPT sobre la pantalla del celular, siguiendo el movimiento de la cámara."""
        g = cv2.cvtColor(cv2.resize(f, None, fx=.5, fy=.5), cv2.COLOR_BGR2GRAY)
        kp, des = self.orb.detectAndCompute(g, None)
        if self.ref is None:
            self.ref = (kp, des)
        m = sorted(cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(self.ref[1], des), key=lambda x: x.distance)[:400]
        a = np.float32([self.ref[0][x.queryIdx].pt for x in m]) * 2
        b = np.float32([kp[x.trainIdx].pt for x in m]) * 2
        M, _ = cv2.findHomography(a, b, cv2.RANSAC, 3)
        q = cv2.perspectiveTransform(self.quad[None], M)[0]
        h, w = self.lienzo.shape[:2]
        T = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), q)
        tam = (f.shape[1], f.shape[0])
        ui = cv2.warpPerspective(self.lienzo, T, tam, flags=cv2.INTER_CUBIC)
        al = cv2.GaussianBlur(cv2.warpPerspective(self.mask, T, tam), (5, 5), 0)[..., None].astype(np.float32) / 255
        return (f * (1 - al) + (ui.astype(np.float32) * .93 + 9) * al).astype(np.uint8)


def camara(src, z, cx, cy, rot, dx, dy):
    h, w = src.shape[:2]
    th = np.radians(abs(rot))
    z = max(z, np.cos(th) + (16 / 9) * np.sin(th) + .004)
    e = max(W / w, H / h) * z
    mx = (W * np.cos(th) + H * np.sin(th)) / (2 * e)
    my = (H * np.cos(th) + W * np.sin(th)) / (2 * e)
    px = np.clip(cx * w, mx, w - mx)
    py = np.clip(cy * h, my, h - my)
    if e < .6:
        f = max(.5, e * 1.25)
        src = cv2.resize(src, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)
        px, py, e = px * f, py * f, e / f
    M = cv2.getRotationMatrix2D((float(px), float(py)), rot, e)
    M[0, 2] += W / 2 - px + dx
    M[1, 2] += H / 2 - py + dy
    return cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)


def pinta(toma, t):
    k = sale(min(1, max(0, (t - toma.t0) / (toma.t1 - toma.t0))))
    z = toma.z[0] + (toma.z[1] - toma.z[0]) * k
    cx = toma.c0[0] + (toma.c1[0] - toma.c0[0]) * k
    cy = toma.c0[1] + (toma.c1[1] - toma.c0[1]) * k
    rot = toma.rot[0] + (toma.rot[1] - toma.rot[0]) * k
    im = camara(toma.cuadro(t), z, cx, cy, rot, 0, 0)
    if toma.n == 'srv':   # el clip viene teñido de azul por sus luces
        g = cv2.cvtColor(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
        im = cv2.addWeighted(im, .15, cv2.convertScaleAbs(g, alpha=1.15, beta=6), .85, 0)
        im = cv2.LUT(im, (255 * (np.arange(256) / 255) ** .68).astype(np.uint8))
    if 32.44 <= t < 35.32:   # la broma de "mi jefe me dijo" va en blanco y negro
        a = min(1, (t - 32.44) / .12)
        g = cv2.cvtColor(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
        im = cv2.addWeighted(im, 1 - a, cv2.convertScaleAbs(g, alpha=1.12, beta=-12), a, 0)
    return im


FUNDIDO = 8


def main(parte, total):
    n = int(round(CORTE * FPS))
    ini, fin = n * parte // total, n * (parte + 1) // total
    os.makedirs('assets/tmp', exist_ok=True)
    sal = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'fast', '-crf', '15', '-g', '30',
                            '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', f'assets/tmp/base{parte}.mp4'], stdin=subprocess.PIPE)
    toma, previa, claros = None, None, []
    for f in range(ini, fin):
        t = f / FPS
        i = max(j for j, p in enumerate(P) if p[0] <= t + 1e-6)
        if toma is None or toma.i != i:
            toma, previa = Toma(i), None
        im = pinta(toma, t)
        d = f - int(round(toma.t0 * FPS))
        if i and d < FUNDIDO and (P[i][1] != 'p' or P[i - 1][1] != 'p'):
            previa = previa or Toma(i - 1)
            a = (d + 1) / (FUNDIDO + 1)
            im = cv2.addWeighted(im, a, pinta(previa, t), 1 - a, 0)
        claros.append(int(im[120:260, 720:1040].mean() > 150))
        sal.stdin.write(im.tobytes())
    sal.stdin.close()
    sal.wait()
    json.dump(claros, open(f'assets/tmp/claros{parte}.json', 'w'))
    print('parte', parte, 'lista')


def unir(total):
    open('assets/tmp/lista.txt', 'w').write(''.join(f"file 'base{i}.mp4'\n" for i in range(total)))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'assets/tmp/lista.txt', '-c', 'copy', 'assets/base.mp4'], check=True)
    c = sum((json.load(open(f'assets/tmp/claros{i}.json')) for i in range(total)), [])
    json.dump(c, open('assets/tmp/claros.json', 'w'))
    json.dump([p[0] for p in P], open('assets/tmp/cortes.json', 'w'))
    print('base.mp4', len(c), 'cuadros')


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'unir':
        unir(int(sys.argv[2]))
    else:
        main(int(sys.argv[1]), int(sys.argv[2]))
