"""Banda sonora del saludo: «Jingle Bells» (J. Pierpont, 1857, dominio público) en arreglo propio y alegre
para piano, celesta, bajo, palmas y cascabeles, más brillos sincronizados con los textos. Todo sintetizado aquí.

    python audio/partitura.py [assets/voz.mp3]   -> assets/musica.wav (atenuada bajo la voz si existe)
"""
import subprocess, sys
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile

S, DUR = 48000, 14.5
N = round(S * DUR)
P = Path(__file__).resolve().parent.parent
rng = np.random.default_rng(1818)
mus, sfx = np.zeros((N, 2)), np.zeros((N, 2))
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
T = lambda d: np.arange(round(d * S)) / S


def mix(bus, at, x, amp, pan=0.):
    a = round(at * S); b = min(N, a + len(x))
    if b > a >= 0:
        q = np.pi * (1 + pan) / 4
        bus[a:b] += (x[:b - a] * amp)[:, None] * [np.cos(q), np.sin(q)]


def piano(at, m, dur, v, pan=0.):
    t = T(dur + 1.1); f = hz(m); x = np.zeros_like(t)
    for n in range(1, 13):
        fn = n * f * np.sqrt(1 + 3.2e-4 * n * n)
        if fn > 9000: break
        a = n ** -1.35 * np.exp(-(n - 1) * (.42 - .22 * v))
        d = (.75 + .28 * n) * (f / 262) ** .45
        for c in (-.35, .35):   # dos cuerdas apenas desafinadas
            x += .5 * a * np.sin(2 * np.pi * (fn + c * .5) * t + rng.uniform(0, .6)) * (.75 * np.exp(-d * 1.9 * t) + .25 * np.exp(-d * .5 * t))
    x += .02 * rng.normal(size=t.size) * np.exp(-170 * t)
    x *= np.minimum(1, t / .004) * np.exp(-6 * np.maximum(0, t - dur))
    mix(mus, at, x, .20 * v, pan)


def campana(bus, at, m, v, pan=0., largo=1.):
    t = T(1.9 * largo); f = hz(m)
    x = np.sin(2*np.pi*f*t) * np.exp(-3.2*t/largo) + .35*np.sin(2*np.pi*2.004*f*t)*np.exp(-5*t/largo) + .16*np.sin(2*np.pi*3.99*f*t)*np.exp(-11*t)
    x *= np.minimum(1, t / .003) * np.minimum(1, (t[-1] - t) / .05)
    mix(bus, at, x, .07 * v, pan)


def cuerdas(at, notas, dur, v):
    t = T(dur + .9)
    env = np.minimum(1, t / .7) ** 1.4 * np.exp(-3.5 * np.maximum(0, t - dur))
    for j, m in enumerate(notas):
        for c, pan in ((-.07, -.7), (.07, .7)):
            ph = 2*np.pi*hz(m + c)*t + .03*np.sin(2*np.pi*4.6*t + j) + rng.uniform(0, 6)
            x = sum(np.sin(k*ph) / k**1.9 for k in range(1, 6))
            mix(mus, at, x * env, .020 * v, pan)


def cascabel(at, v, pan):
    for _ in range(5):
        t = T(.2); f = rng.uniform(4200, 7600)
        x = (np.sin(2*np.pi*f*t) + .6*np.sin(2*np.pi*1.51*f*t)) * np.exp(-rng.uniform(24, 40)*t) * np.minimum(1, t/.001)
        mix(mus, at + rng.uniform(0, .025), x, .006*v, pan)


# 4/4 a 153 ppm: el acorde final del estribillo cae en 11,0 s, con «¡Feliz Navidad!».
B = 1.5657; q = B / 4; A0 = .04
E, Fa, G, C, D_ = 76, 77, 79, 72, 74
mel = [(0,0,E,1),(0,1,E,1),(0,2,E,2),(1,0,E,1),(1,1,E,1),(1,2,E,2),(2,0,E,1),(2,1,G,1),(2,2,C,1.5),(2,3.5,D_,.5),(3,0,E,3.5),
       (4,0,Fa,1),(4,1,Fa,1),(4,2,Fa,1.5),(4,3.5,Fa,.5),(5,0,Fa,1),(5,1,E,1),(5,2,E,1.5),(5,3.5,E,.5),(6,0,G,1),(6,1,G,1),(6,2,Fa,1),(6,3,D_,1),
       (7,0,C,2),(7,2,E,1),(7,3,G,1),(8,0,84,3)]
aco = [(48,[64,67,72]),(48,[64,67,72]),(48,[64,67,72]),(48,[64,67,70]),(53,[65,69,72]),(48,[64,67,72]),(43,[65,67,71]),(48,[64,67,72]),(48,[64,67,72])]
def pop_(at, lo, hi, dec, v, pan=0):
    t = T(.22); x = signal.sosfilt(signal.butter(2, (lo, hi), 'bandpass', fs=S, output='sos'), rng.normal(size=t.size)) * np.exp(-dec*t) * np.minimum(1, t/.001); mix(mus, at, x, v, pan)
def bombo(at, v):
    t = T(.3); mix(mus, at, np.sin(2*np.pi*(52*t + 1.5*(1-np.exp(-45*t)))) * np.exp(-13*t) * np.minimum(1, t/.002), v)
for c, p, m, d in mel:
    at = A0 + c*B + p*q
    piano(at, m, d*q*.8, .85, .08); piano(at, m - 12, d*q*.7, .4, -.1); campana(mus, at + .005, m + 12, .95, .3)
for c, (b, tr) in enumerate(aco):
    at = A0 + c*B
    if c == 8:
        for i, m in enumerate(tr + [76, 79, 84]): piano(at + .02*i, m, 1.2, .5)
        piano(at, 36, 1.2, .7); bombo(at, .3); pop_(at, 900, 6000, 20, .12); cuerdas(at, tr, .9, .9)
        for i in range(6): cascabel(at + i*.05, 1.6, (-1)**i*.4)
        break
    cuerdas(at, tr, B*.9, .6)
    for i in range(4):
        x = at + i*q
        if i % 2 == 0: piano(x, b - 12 + (7 if i else 0), q*.8, .7, -.2); bombo(x, .26 if i == 0 else .2)
        else: pop_(x, 900, 6000, 30, .085)                       # palmas
        for m in tr: piano(x + q/2, m, q*.28, .24, -.25)          # contratiempo
        for z, v in ((0, 1.7), (.5, 1.0)): cascabel(x + z*q, v, .35 if z else -.35)

def brillo(at, notas, v, paso=.055):
    for i, m in enumerate(notas): campana(sfx, at + i*paso, m, v*(1 - .07*i), -.6 + 1.2*i/len(notas), .6)
    t = T(.7); x = rng.normal(size=t.size)
    x = signal.sosfilt(signal.butter(2, (7000, 14000), 'bandpass', fs=S, output='sos'), x) * np.sin(np.pi*np.minimum(1, t/.7))**2
    mix(sfx, at, x, .012*v)

# Notas de Do mayor, el tono de la pieza.
brillo(.14, [84,88,91,96], .8); brillo(2.46, [84,88,91,96,100], .85); brillo(5.0, [86,89,93,96], .8); brillo(6.0, [84,88,91,96], .8)
brillo(7.94, [84,88,91,96,100], .85); brillo(11.0, [84,88,91,96,100,103], 1.1, .05); brillo(13.0, [88,91,96,100,103], .7, .08)
def usar(n, at, v):
    fs, w = wavfile.read(P.parent.parent/'kits/explicativos/musica/sfx'/n); w = w.astype(float)/np.iinfo(w.dtype).max if w.dtype.kind == 'i' else w.astype(float)
    if w.ndim > 1: w = w.mean(1)
    if fs != S: w = signal.resample_poly(w, S, fs)
    mix(sfx, at, w/np.abs(w).max(), v)
for at in (1.9, 4.8, 7.8, 10.66): usar('whoosh/whoosh-corto-2.wav', at, .13)
for at, n in ((.5,'pop/pop-1.wav'),(2.5,'pop/pop-doble.wav'),(5.04,'pop/pop-1.wav'),(6.04,'pop/pop-2.wav'),(8.7,'pop/pop-1.wav'),(8.86,'pop/pop-2.wav'),(11.5,'pop/pop-1.wav'),(12.17,'pop/pop-1.wav'),(12.3,'pop/pop-2.wav'),(12.43,'pop/pop-3.wav')): usar(n, at, .15)
t = T(.35)                                      # confeti: estallido suave cuando sale en la imagen
pop = signal.sosfilt(signal.butter(2, (350, 4200), 'bandpass', fs=S, output='sos'), rng.normal(size=t.size)) * np.exp(-26*t) * np.minimum(1, t/.002)
for at, pan, v in ((1.46, -.6, .16), (1.5, .6, .15), (11.58, 0, .10)): mix(sfx, at, pop, v, pan)

# Sala
def sala(x, g):
    t = T(1.8); out = np.zeros_like(x)
    for c in range(2):
        ir = rng.normal(size=t.size) * np.exp(-3.4*t) * np.minimum(1, t/.02); ir /= np.sqrt((ir**2).sum())
        w = signal.fftconvolve(.7*x[:, c] + .3*x[:, 1-c], ir)[:N]
        out[:, c] = signal.sosfilt(signal.butter(2, (250, 6500), 'bandpass', fs=S, output='sos'), w)
    return x + g*out
mus, sfx = sala(mus, .32), sala(sfx, .4)
rms = lambda x: np.sqrt((x**2).mean())
mus *= .085 / rms(mus)
sfx *= .30 / np.abs(sfx).max()

voz = Path(sys.argv[1]) if len(sys.argv) > 1 else None
if voz and voz.exists():
    raw = subprocess.run(['ffmpeg','-v','error','-i',str(voz),'-ac','1','-ar',str(S),'-f','f32le','-'], capture_output=True, check=True).stdout
    v = np.zeros(N); a = np.frombuffer(raw, '<f4')[:N]; v[:len(a)] = a
    e = np.sqrt(signal.fftconvolve(v**2, np.ones(4800)/4800, 'same').clip(0))
    activa = (e > .012).astype(float)
    h = signal.windows.hann(round(.5*S)); activa = signal.fftconvolve(np.minimum(1, signal.fftconvolve(activa, np.ones(round(.2*S)), 'same')), h/h.sum(), 'same').clip(0, 1)
    mus *= (1 - .58*activa)[:, None]; sfx *= (1 - .35*activa)[:, None]
    print(f"voz activa {activa.mean()*100:.0f} % · voz {20*np.log10(rms(v[activa>.9])):.1f} dB · música bajo la voz {20*np.log10(rms((mus+sfx)[activa>.9])):.1f} dB")
out = mus + sfx
tt = np.arange(N)/S
out *= np.minimum(1, tt/.02)[:, None] * np.minimum(1, (DUR - tt)/.7)[:, None]
pico = np.abs(out).max(); out *= min(1, .89/pico)
wavfile.write(P/'assets/musica.wav', S, (out*32767).astype('<i2'))
print(f"musica.wav {DUR} s · pico {np.abs(out).max():.2f}")
