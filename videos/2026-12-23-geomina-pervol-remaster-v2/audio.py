"""Mezcla: voz original limpia + música épica baja + efectos sintetizados en cada evento -> assets/mezcla.wav."""
import json
import subprocess
import wave
import numpy as np
from scipy.ndimage import uniform_filter1d

SR = 48000
ev = json.load(open('eventos.json'))
N = int(ev['dur'] * SR)
rng = np.random.default_rng(3)


def ff(*a):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)


def leer(ruta):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', ruta, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()


def lufs(ruta):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', ruta, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True, errors='ignore').stderr
    return float(r.rsplit('I:', 1)[1].split('LUFS')[0])


def guardar(ruta, x):
    with wave.open(ruta, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


# voz: la toma original, sin ruido, ecualizada y comprimida
ff('-i', 'assets/natural.mp4', '-vn', '-af',
   'adeclip,highpass=f=80,afftdn=nr=10:nf=-40,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=420:t=q:w=1.2:g=-2,'
   'equalizer=f=3200:t=q:w=1:g=2.5,treble=g=1:f=8000,acompressor=threshold=-18dB:ratio=2.5:attack=8:release=120,'
   'loudnorm=I=-16:TP=-2:LRA=7', '-ar', str(SR), '-ac', '2', 'assets/tmp/voz.wav')
v = leer('assets/tmp/voz.wav')
voz = np.zeros((N, 2), np.float32)
for a, b, d in ev['tramos']:
    i, j, k = int(a * SR), min(int(b * SR), N), int((a - d) * SR)
    t = v[k:k + j - i].copy()
    r = int(.012 * SR)
    t[:r] *= np.linspace(0, 1, r)[:, None]; t[-r:] *= np.linspace(1, 0, r)[:, None]
    voz[i:i + len(t)] += t


def env(n, ataque, caida):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(ataque, 1e-4)) * np.exp(-t / caida)


def banda(n, lo, hi):
    f = np.fft.rfftfreq(n, 1 / SR)
    s = np.fft.rfft(rng.standard_normal(n)) * ((f > lo) & (f < hi))
    y = np.fft.irfft(s, n)
    return y / (np.abs(y).max() + 1e-9)


def boom():
    n = int(1.6 * SR); t = np.arange(n) / SR
    fase = 2 * np.pi * np.cumsum(38 + 70 * np.exp(-t / .09)) / SR
    return .9 * np.sin(fase) * env(n, .004, .45) + .45 * banda(n, 30, 900) * env(n, .002, .22) + .12 * banda(n, 1500, 7000) * env(n, .001, .09)


def whoosh():
    n = int(.55 * SR); p = np.linspace(0, 1, n)
    y = banda(n, 250, 1400) * (1 - p) + banda(n, 1200, 6000) * p
    return y * np.sin(np.pi * p) ** 2.2


def riser(d=1.1):
    n = int(d * SR); p = np.linspace(0, 1, n)
    tono = np.sin(2 * np.pi * np.cumsum(180 + 900 * p ** 2) / SR)
    return (.55 * banda(n, 800, 9000) + .25 * tono) * p ** 2.5 * np.minimum(1, (1 - p) * 40)


def pop():
    n = int(.35 * SR); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * np.cumsum(420 + 900 * np.minimum(1, t / .05)) / SR) * env(n, .002, .05)
    return y + .5 * banda(n, 3500, 12000) * env(n, .001, .07) * (rng.random(n) > .55)


def chime():
    n = int(1.8 * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for k, f in enumerate([1046.5, 1318.5, 1568, 2093]):
        d = int(k * .085 * SR)
        y[d:] += (np.sin(2 * np.pi * f * t[:n - d]) + .3 * np.sin(2 * np.pi * f * 2.01 * t[:n - d])) * env(n - d, .003, .5)
    return y / np.abs(y).max()


sfx = np.zeros((N, 2), np.float32)
def pon(t, x, g, pan=0.0):
    i = max(0, int(t * SR)); x = x[:N - i]
    sfx[i:i + len(x), 0] += x * g * min(1, 1 - pan); sfx[i:i + len(x), 1] += x * g * min(1, 1 + pan)


for t in (.22, 2.2, 48.28):                pon(t, boom(), .55)
pon(1.1, riser(), .14); pon(47.2, riser(), .2)
for i, c in enumerate(ev['cortes']):       pon(c - .27, whoosh(), .17, .5 if i % 2 else -.5)
for t in (27.6, 34.3, 45.4):               pon(t - 1.0, riser(1.0), .09)
for t in ev['titulos']:                    pon(t + .05, pop(), .07)
for t in ev['iconos']:                     pon(t, whoosh(), .09)
for k, t in enumerate(ev['caps'] + [33.1]): pon(t, pop(), .26, (-.5, 0, .5)[k % 3])
for t in (35.4, 37.95):                    pon(t, chime(), .2)
pon(16.95, boom(), .22); pon(37.95, boom(), .25)

# música épica propia del kit, a unos -24 LUFS y agachada bajo la voz
subprocess.run(['../../.venv/Scripts/python', '../../kits/explicativos/musica/biblioteca.py', 'pista', 'cinematic-1', str(ev['dur']), 'assets/tmp/musica.wav'], check=True)
m = leer('assets/tmp/musica.wav')[:N]
m = np.pad(m, ((0, N - len(m)), (0, 0)))
g = 10 ** ((-25 - lufs('assets/tmp/musica.wav')) / 20)
nivel = np.sqrt(uniform_filter1d((voz ** 2).mean(1).astype(np.float64), 4800).clip(0))
duck = 1 - .3 * uniform_filter1d((nivel > .02).astype(np.float64), 12000)
t = np.arange(N) / SR
duck *= np.where(t < 2.2, 1.7, 1) * np.minimum(1, (ev['dur'] - t) / 1.2)
mus = m * (g * duck)[:, None]
mezcla = voz + mus.astype(np.float32) + sfx
pico = np.abs(mezcla).max()
mezcla = np.tanh(mezcla * 1.05) / 1.05
guardar('assets/mezcla.wav', mezcla * .95)
guardar('assets/tmp/solo_mus.wav', mus)
print('pico previo', round(float(pico), 2), 'mezcla LUFS', lufs('assets/mezcla.wav'), 'música LUFS', lufs('assets/tmp/solo_mus.wav'))
