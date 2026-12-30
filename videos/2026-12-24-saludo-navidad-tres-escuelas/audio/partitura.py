"""Banda sonora del saludo: «Noche de paz» (F. X. Gruber, 1818, dominio público) en arreglo propio
para piano, celesta y cuerdas suaves, más brillos sincronizados con los textos. Todo sintetizado aquí.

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


# 8 compases de 3/4 a 1,72 s; el acorde final cae a los 12,29 s y queda sonando.
B = 1.72; q = B / 3; A0 = .25
#          compás, tiempo, nota, duración (en negras), intensidad
mel = [(0,0,67,1.5,.8),(0,1.5,69,.5,.6),(0,2,67,1,.66),(1,0,64,3,.76),
       (2,0,67,1.5,.8),(2,1.5,69,.5,.6),(2,2,67,1,.66),(3,0,64,3,.76),
       (4,0,74,2,.9),(4,2,74,1,.72),(5,0,71,3,.82),
       (6,0,72,2,.92),(6,2,74,1,.8),(7,0,76,3,.98)]      # sube al Mi final: cierre luminoso
aco = [(48,[60,64,67]),(48,[60,64,67]),(48,[60,64,67]),(45,[57,60,64]),(43,[59,62,67]),(43,[59,62,65]),(41,[57,60,65]),(48,[60,64,67])]
for c, p, m, d, v in mel:
    at = A0 + c*B + p*q
    piano(at, m + 5, d*q*1.1, v, .08); piano(at + .006, m + 5 - 12, d*q, v*.34, -.1)
    if c >= 4 or p == 0: campana(mus, at + .01, m + 17, .55 + .3*(c >= 4), .3)
for c, (b, tr) in enumerate(aco):
    at = A0 + c*B; k = .8 + .05*c
    piano(at, b + 5, B*.95, .62*k, -.3)
    if c < 7:
        for i, m in enumerate([tr[1], tr[2], tr[0]+12, tr[2], tr[1]]):
            piano(at + (i+1)*q/2, m + 5 - 12*(i != 2) + 0, q, .27*k, -.2 + .1*i)
    else:
        for i, m in enumerate(tr + [tr[0]+12, tr[1]+12]): piano(at + .05*i, m + 5, B*1.4, .42, -.3 + .15*i)
    cuerdas(at, [m + 5 for m in tr] + [b + 17], B if c < 7 else 1.5, .75 + .09*c)
    if c >= 4:
        for i in range(3): cascabel(at + i*q, .9 if i == 0 else .55, .35 - .35*i)


def brillo(at, notas, v, paso=.055):
    for i, m in enumerate(notas): campana(sfx, at + i*paso, m, v*(1 - .07*i), -.6 + 1.2*i/len(notas), .6)
    t = T(.7); x = rng.normal(size=t.size)
    x = signal.sosfilt(signal.butter(2, (7000, 14000), 'bandpass', fs=S, output='sos'), x) * np.sin(np.pi*np.minimum(1, t/.7))**2
    mix(sfx, at, x, .012*v)

# Notas en Fa mayor, el tono de la pieza.
brillo(.12, [89,93,96,101], .75)
brillo(2.05, [84,89,93,96,101], .8)
brillo(5.06, [89,93,98,101], .8); brillo(6.1, [91,96,100,103], .8)
brillo(7.95, [81,86,89,93,98], .75)
brillo(11.0, [84,89,93,96,101,105], 1.05, .06)
brillo(12.5, [93,96,101,105,108], .7, .13)    # destello que recorre el título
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
